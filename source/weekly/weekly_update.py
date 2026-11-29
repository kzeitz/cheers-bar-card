"""Cheers Monday weekly update.

Run from the repo root:
    python source/weekly/weekly_update.py [--offline] [--today YYYY-MM-DD] [--summary PATH]

What it does (rules: DECISIONS.md items 3 and 4):
  1. Reads the season's completed matches from DartConnect's public pages
     (tv.dartconnect.com match list, recap.dartconnect.com match + turn data).
     Each completed match is saved once under source/data/matches/ and never fetched again.
  2. Adds a stats snapshot to source/card/data.json from DartConnect's public leaderboard
     (the same numbers as the League Portal export) after each new league night.
  3. Scores every player-night for Player of the Week and rebuilds reports/potw_nights.csv
     (the Google Sheet reads this file).
  4. Rebuilds the weekly report data (source/report/index.html), runs the handicap audit
     for new weeks, and writes Beth's draft message.
  5. Writes a short summary (for the pull request) to --summary.

Makeups: everything counts in the week the match was scheduled. A week stays provisional
while a scheduled match has no result and isn't marked Forfeit/Dropped on the Sheet's
Makeups tab (read from MAKEUPS_CSV if set). Final weeks are never rescored.

Only Python's standard library is used. No contact details are read or stored.
"""
import argparse, csv, datetime as dt, io, json, math, os, re, subprocess, sys, time, urllib.request
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
P = lambda *a: os.path.join(ROOT, *a)
LEAGUE_TV = 'https://tv.dartconnect.com/league/CheersMonDDL/matches/26422'
RECAP = 'https://recap.dartconnect.com/{kind}/{mid}'
LEADERBOARD = 'https://leaderboard.dartconnect.com/getLeaderboard'
LB_ID = 'i20c_26422_all'
MAKEUPS_CSV = os.environ.get('MAKEUPS_CSV', '')     # published CSV link of the Sheet's Makeups tab (optional)
UA = {'User-Agent': 'CheersBarCard weekly update (github.com/kzeitz/cheers-bar-card)'}

# ---- Player of the Week settings (DECISIONS.md item 3; Sheet: Settings) ----
WEIGHT = 0.65          # weighting strength
PTS_PER_MARK = 19      # cricket marks -> points
CLOSING = 2.0          # closing turn multiplier (01 checkout or last turn of a cricket leg)
TURNS_SCALE = 80       # night score = points / turns * 80
FLOOR_3DA, FLOOR_MARKS = 25, 0.80
LEAGUE_3DA = 40.67     # league average 3DA (week 1), fixed for the season
LEAGUE_MARKS = 1.5458  # league average marks per turn with bull rule (week 1), fixed for the season
STANDINGS_SHARE = 0.5  # best N nights, N = ceil(team nights x 0.5)
MAKEUP_DAYS = 10

TOK = re.compile(r'^([SDT])?(\d+|B)(?:x(\d+))?$')

def js_round(x): return math.floor(x + 0.5)
def r2(x): return math.floor(x * 100 + 0.5) / 100

# ------------------------------------------------------------------ fetching
def get(url, data=None):
    last = None
    for i in range(4):
        try:
            req = urllib.request.Request(url, data=data, headers=dict(UA, **({'Content-Type': 'application/json'} if data else {})))
            return urllib.request.urlopen(req, timeout=45).read().decode('utf-8')
        except Exception as e:
            last = e; time.sleep(5 * (i + 1))
    raise RuntimeError(f'Could not reach {url}: {last}')

def props(url):
    s = get(url)
    m = re.search(r'<script data-page="app" type="application/json">(.*?)</script>', s, re.S)
    if not m: raise RuntimeError(f'Unexpected page format: {url}')
    return json.loads(m.group(1))['props']

def is_placeholder(x):
    return x.get('turn_score') is None and x.get('color') is None and x.get('current_score') is None

def compact_match(mid, sched):
    """Fetch one completed match and keep only what we need (names, turns, handicaps)."""
    M = props(RECAP.format(kind='matches', mid=mid)); time.sleep(1)
    G = props(RECAP.format(kind='games', mid=mid)); time.sleep(1)
    meta, legs = M['segments'][''][0], G['segments'][''][0]
    if len(meta) != len(legs): raise RuntimeError(f'Leg count mismatch in {mid}')
    out = []
    for lm, lg in zip(meta, legs):
        T = []
        for t in lg['turns']:
            order = ('away', 'home') if (t.get('away') or {}).get('is_starting_opponent') else ('home', 'away')
            for k in order:
                x = t.get(k)
                if x and x.get('name') and not is_placeholder(x):
                    T.append([k[0], x['name'].strip(), x['turn_score'], x['current_score']])
        side = lambda s: {'players': [p['player_label'].strip() for p in s['players']], 'start': s.get('starting_points'),
                          'hcp': bool(s.get('is_handicap')), 'win': bool(s.get('win'))}
        out.append({'n': lm.get('set_number'), 'game': lm['game_name'], 'st': lg['score_type'],
                    'forfeit': bool(lm.get('is_forfeit')), 'darts': lm.get('darts_thrown'),
                    'home': side(lm['home']), 'away': side(lm['away']), 'turns': T})
    mi = M['matchInfo']
    return {'mid': mid, 'league_match_id': sched['league_match_id'], 'date': sched['sched_date'], 'round': sched['round_seq'],
            'home': mi['home_label'].strip(), 'away': mi['away_label'].strip(),
            'home_legs': sched['home_score'], 'away_legs': sched['away_score'],
            'notes': (mi.get('notes') or {}).get('games', []), 'legs': out}

def sync_matches(offline):
    os.makedirs(P('source', 'data', 'matches'), exist_ok=True)
    have = {}
    for f in os.listdir(P('source', 'data', 'matches')):
        if f.endswith('.json'):
            m = json.load(open(P('source', 'data', 'matches', f), encoding='utf-8')); have[m['league_match_id']] = m
    if offline: return have, [], []
    pr = props(LEAGUE_TV)
    new, reread = [], []
    for div in pr['scheduledMatches']['reg'].values():
        for date, ms in div.items():
            for s in ms:
                if s.get('is_bye') or s.get('status') != 'C': continue
                mid = (s.get('dw_match') or {}).get('match_id')
                if not mid: continue
                old = have.get(s['league_match_id'])
                # a saved match is read again only if DartConnect now shows different legs won
                if old and (old['home_legs'], old['away_legs']) == (s['home_score'], s['away_score']): continue
                m = compact_match(mid, s)
                json.dump(m, open(P('source', 'data', 'matches', f"{m['date']}_{m['league_match_id']}.json"), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
                have[m['league_match_id']] = m
                if old: reread.append((old, m))
                else: new.append(m)
    return have, new, reread

def leaderboard():
    out = {}
    for gt in ('01', 'cricket'):
        body = json.dumps({'mode': 'L', 'id': LB_ID, 'gameTypeFilter': {'game_type': gt, 'game_name': None, 'player_format': 'all', 'in_format': None,
                           'out_format': None, 'finish': 'all', 'legs': 'all', 'category': 'all', 'matchCount': 'all', 'range': 'all'},
                           'logged_in': False, 'getEvent': False}).encode()
        d = json.loads(get(LEADERBOARD, body))
        if d.get('status') != 'OK': raise RuntimeError('Leaderboard: ' + str(d.get('status_text')))
        for s in d['payload']['stats']:    # only names and totals are kept
            n = s['first_name'].strip() + ' ' + s['last_name'].strip()
            out.setdefault(n, [0] * 6)
            i = 0 if gt == '01' else 3
            out[n][i:i + 3] = [s['darts_thrown'], s['points_scored'], s['legs']]
    return out

def makeups_tab():
    if not MAKEUPS_CSV: return []
    try:
        rows = list(csv.reader(io.StringIO(get(MAKEUPS_CSV))))
    except Exception as e:
        print('warning: Makeups tab not read:', e); return []
    out = []
    for r in rows:
        if len(r) >= 5 and re.match(r'^\d+$', r[0].strip() or '') and r[2].strip() and r[3].strip():
            out.append({'week': int(r[0]), 'home': r[2].strip(), 'away': r[3].strip(), 'status': (r[4].strip() or 'Pending').title(),
                        'date': r[5].strip(), 'forfeit_by': r[6].strip() if len(r) > 6 else ''})
    return out

# ------------------------------------------------------------------ scoring
def potw_marks(s):
    """Cricket marks for Player of the Week: single bull 2, double bull 3."""
    a = 0
    for t in str(s or '').split(','):
        m = TOK.match(t.strip())
        if not m: continue
        v = {'S': 1, 'D': 2, 'T': 3}.get(m.group(1), 1)
        if m.group(2) == 'B': v = 3 if m.group(1) == 'D' else 2
        a += v * int(m.group(3) or 1)
    return a

def dc_marks(s):
    a = 0
    for t in str(s or '').split(','):
        m = TOK.match(t.strip())
        if m: a += {'S': 1, 'D': 2, 'T': 3}.get(m.group(1), 1) * int(m.group(3) or 1)
    return a

def dart_list(s):
    out = []
    for t in str(s).split(','):
        t = t.strip(); m = TOK.match(t)
        if not m or not m.group(1): out.append(t); continue
        out += [m.group(1) + m.group(2)] * int(m.group(3) or 1)
    return ', '.join(out)

def has_dart_detail(s): return bool(re.search(r'[SDT]', str(s or '')))

def night_turns(matches):
    """{(sched_date, player): {'team':..,'turns':[(type, turn_score, current_score, is_closing)]}}"""
    N = {}
    for m in matches:
        for leg in m['legs']:
            if leg['forfeit'] or not leg['turns']: continue
            last = len(leg['turns']) - 1
            for i, (side, name, ts, cur) in enumerate(leg['turns']):
                team = m['home'] if side == 'h' else m['away']
                r = N.setdefault((m['date'], name), {'team': team, 'turns': [], 'match': m['league_match_id']})
                r['turns'].append((leg['st'], ts, cur, i == last))
    return N

def score_nights(matches, snapshots, full_to_key):
    N = night_turns(matches)
    dates = sorted({d for d, _ in N})
    # own 3DA per night from turn data (points / darts); used only for a player's first night
    own01 = defaultdict(lambda: [0, 0])
    for m in matches:
        for leg in m['legs']:
            if leg['forfeit'] or leg['st'] == 'M' or not leg['turns']: continue
            T = leg['turns']; wside = 'h' if leg['home']['win'] else 'a'
            for i, (side, name, ts, cur) in enumerate(T):
                darts = 3
                if i == len(T) - 1 and side == wside and leg['darts']:
                    darts = leg['darts'] - 3 * (sum(1 for t in T if t[0] == side) - 1)
                own01[(m['date'], name)][0] += darts
                own01[(m['date'], name)][1] += ts if isinstance(ts, int) else 0
    marks = {k: (sum(potw_marks(t[1]) for t in v['turns'] if t[0] == 'M'), sum(1 for t in v['turns'] if t[0] == 'M')) for k, v in N.items()}
    def snap_before(d):
        c = [s for s in snapshots if s['through'] < d]
        return max(c, key=lambda s: s['through']) if c else None
    rows = []
    for (d, n), v in N.items():
        s = snap_before(d); key = full_to_key.get(n)
        st = s['players'].get(key) if (s and key) else None
        if st and st[0]:
            t3 = r2(st[1] / st[0] * 3)
        else:
            dd, pp = own01[(d, n)]; t3 = r2(pp / dd * 3) if dd else LEAGUE_3DA
        prior = [marks[(dd, nn)] for (dd, nn) in marks if nn == n and dd < d and marks[(dd, nn)][1]]
        if prior: mu = sum(a for a, _ in prior) / sum(b for _, b in prior)
        elif marks[(d, n)][1]: mu = marks[(d, n)][0] / marks[(d, n)][1]
        else: mu = LEAGUE_MARKS
        a3, am = max(t3, FLOOR_3DA), max(mu, FLOOR_MARKS)
        pts, best = 0.0, None
        for (typ, ts, cur, closing) in v['turns']:
            p, lab = 0.0, ''
            if typ == 'M':
                mk = potw_marks(ts); ex = mk - am
                if ex > 0:
                    p = ex * PTS_PER_MARK * (LEAGUE_MARKS / am) ** WEIGHT
                    if closing: p *= CLOSING
                    lab = f'{mk} marks' + (' to close' if closing else '') + (f' ({dart_list(ts)})' if has_dart_detail(ts) else '')
            else:
                sc = ts if isinstance(ts, int) else 0
                out = cur == 0 and sc > 0; ex = sc - a3
                if ex > 0:
                    p = ex * (LEAGUE_3DA / a3) ** WEIGHT
                    if out: p *= CLOSING
                    lab = ('out ' if out else '') + str(sc)
            pts += p
            if p > 0 and (best is None or p > best[1]): best = (lab, p)
        rows.append({'date': d, 'player': n, 'team': v['team'], 't3': t3, 'mu': mu, 'turns': len(v['turns']),
                     'score': js_round(pts / len(v['turns']) * TURNS_SCALE), 'best': best[0] if best else '', 'match': v['match']})
    return rows

def highlights(matches, rows_by_key):
    t120, m6, outs = defaultdict(list), defaultdict(list), defaultdict(list)
    for m in matches:
        for leg in m['legs']:
            if leg['forfeit']: continue
            for (side, name, ts, cur) in leg['turns']:
                if leg['st'] == 'M':
                    k = dc_marks(ts)
                    if k >= 6: m6[name].append((k, f'{k} ({dart_list(ts)})' if has_dart_detail(ts) else str(k)))
                elif isinstance(ts, int):
                    if ts >= 120: t120[name].append((ts, str(ts)))
                    if cur == 0 and ts > 0:
                        avg = rows_by_key.get((m['date'], name), {}).get('t3', 99)
                        if ts >= 60: outs[name].append((ts, str(ts)))
                        elif ts >= 2 * avg: outs[name].append((ts, f'{ts} (twice their average)'))
    def fmt(D):
        items = sorted(D.items(), key=lambda kv: [-x[0] for x in sorted(kv[1], reverse=True)] + [0])
        return [n + ' ' + ' and '.join(x[1] for x in sorted(v, key=lambda x: -x[0])) for n, v in items]
    return {'t120': fmt(t120), 'm6': fmt(m6), 'outs': fmt(outs)}

# ------------------------------------------------------------------ report data
def build_weeks(data, matches, rows, makeups, today, old_weeks):
    sched = defaultdict(list)
    for rnd, date, h, a in data['schedule']: sched[(rnd, date)].append((h, a))
    played = {(m['round'], m['home'], m['away']): m for m in matches}
    mk_by = {(x['week'], x['home'], x['away']): x for x in makeups}
    weeks, summary = [], []
    rounds = sorted(sched)
    team_nights = Counter(); team_legs = Counter(); player_nights = defaultdict(list); fair = defaultdict(list)
    for rnd, date in rounds:
        if date > today: break
        games = sched[(rnd, date)]
        bye = [a if h == '- BYE -' else h for h, a in games if '- BYE -' in (h, a)]
        real = [(h, a) for h, a in games if '- BYE -' not in (h, a)]
        pending, waiting, overdue, done = [], [], [], []
        for h, a in real:
            m = played.get((rnd, h, a))
            mk = mk_by.get((rnd, h, a))
            if m: done.append(m); continue
            if mk and mk['status'] in ('Forfeit', 'Dropped'): continue
            deadline = (dt.date.fromisoformat(date) + dt.timedelta(days=MAKEUP_DAYS)).isoformat()
            label = f'{h} v {a}'
            if mk: (overdue if today > deadline else pending).append(label + (f' (makeup {mk["date"]})' if mk.get('date') else ' (makeup)'))
            else: waiting.append(label)
        if not done:
            if waiting or pending or overdue: summary.append({'w': rnd, 'date': date, 'pending': pending, 'waiting': waiting, 'overdue': overdue})
            break
        for m in done:
            team_nights[m['home']] += 1; team_nights[m['away']] += 1
            team_legs[m['home']] += m['home_legs']; team_legs[m['away']] += m['away_legs']
        for x in makeups:
            if x['week'] == rnd and x['status'] == 'Forfeit' and x['forfeit_by']:
                other = x['away'] if x['forfeit_by'] == x['home'] else x['home']
                team_legs[other] += 11; team_nights[other] += 1
        W = sorted([r for r in rows if r['date'] == date], key=lambda r: (-r['score'], r['player']))
        for r in W:
            player_nights[r['player']].append((r['score'], r['team'])); fair['weak' if r['t3'] < 36 else 'mid' if r['t3'] < 45 else 'strong'].append(r['score'])
        st = []
        for p, lst in player_nights.items():
            team = lst[-1][1]; n = math.ceil(team_nights[team] * STANDINGS_SHARE)
            sc = sorted((s for s, _ in lst), reverse=True)
            st.append({'p': p, 't': team, 'np': len(lst), 'n': n, 'v': js_round(sum(sc[:n]) / n) if len(sc) >= n and n else None})
        st.sort(key=lambda s: (s['v'] is None, -(s['v'] or 0), s['p']))
        teams = sorted([{'t': t, 'l': team_legs[t], 'n': team_nights[t]} for t in team_nights], key=lambda x: (-x['l'], x['t']))
        old = next((o for o in old_weeks if o['w'] == rnd), {})
        audit = old.get('audit') or ''
        status = 'provisional' if (pending or waiting or overdue) else 'final'
        weeks.append({'w': rnd, 'date': date, 'status': status, 'pending': pending + overdue + waiting,
                      'nights': [{'p': r['player'], 't': r['team'], 's': r['score'], 'b': r['best'], 'a': r['t3']} for r in W],
                      'standings': st, 'teams': teams,
                      'fair': {k: [js_round(sum(v) / len(v)), len(v)] if v else [0, 0] for k, v in ((k, fair[k]) for k in ('weak', 'mid', 'strong'))},
                      'hl': highlights([m for m in matches if m['date'] == date], {(r['date'], r['player']): r for r in rows}),
                      'audit': audit, 'bye': ', '.join(bye)})
        summary.append({'w': rnd, 'date': date, 'pending': pending, 'waiting': waiting, 'overdue': overdue})
    return weeks, summary

# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--offline', action='store_true', help='use saved matches only; no snapshot added')
    ap.add_argument('--today', default=dt.date.today().isoformat())
    ap.add_argument('--summary', default='')
    a = ap.parse_args()
    data = json.load(open(P('source', 'card', 'data.json'), encoding='utf-8'))
    full_to_key = {v: k for k, v in data['full'].items()}
    have, new, reread = sync_matches(a.offline)
    matches = sorted(have.values(), key=lambda m: (m['date'], m['league_match_id']))
    makeups = makeups_tab() if not a.offline else []
    notes = [f"**Re-read {m['home']} v {m['away']} (week {m['round']}):** DartConnect now shows {m['home_legs']}-{m['away_legs']} legs (was {o['home_legs']}-{o['away_legs']})."
             for o, m in reread]

    # snapshot after the newest league night with results
    if matches and not a.offline:
        last_night = max(m['date'] for m in matches if m['date'] <= a.today)
        if last_night > max(s['through'] for s in data['snapshots']):
            lb = leaderboard()
            for n in lb:
                if n not in full_to_key:
                    first, last = n.split(' ', 1); key = f'{last}, {first[0]}'
                    data['full'][key] = n; full_to_key[n] = key
                    if not any(key in v for v in data['teams'].values()) and key not in data['subs']: data['subs'].append(key)
                    notes.append(f'New player added to the card: {n}')
            nights = len({m['date'] for m in matches if m['date'] <= last_night})
            data['snapshots'].insert(0, {'through': last_night, 'label': dt.date.fromisoformat(last_night).strftime('Mon %b %-d'),
                                         'nights': nights, 'players': {full_to_key[n]: v for n, v in sorted(lb.items(), key=lambda kv: full_to_key[kv[0]])}})
            notes.append(f'Stats snapshot added: through {last_night} ({nights} nights)')

    rows = score_nights(matches, data['snapshots'], full_to_key)

    # weekly report data (keeps hand-written audit lines for old weeks)
    rp = P('source', 'report', 'index.html'); html = open(rp, encoding='utf-8').read()
    mline = re.search(r'^const WEEKS = (.*);$', html, re.M)
    old_weeks = json.loads(mline.group(1))
    weeks, wsum = build_weeks(data, matches, rows, makeups, a.today, old_weeks)

    # handicap audit for weeks that have a stats snapshot but no audit yet
    for W in weeks:
        if W['audit']: continue
        ms = [m for m in matches if m['date'] == W['date']]
        recs = []
        for m in ms:
            games = [{'n': l['n'], 'type': l['game'].split()[0] if l['st'] != 'M' else 'Cricket', 'home': l['home']['players'], 'away': l['away']['players']} for l in m['legs']]
            recs.append({'league_match_id': m['league_match_id'], 'recap': f"https://recap.dartconnect.com/matches/{m['mid']}", 'date': m['date'],
                         'home': m['home'], 'away': m['away'], 'notes': m['notes'], 'games': games})
        rf = P('source', 'data', 'recaps', f"{W['date']}.json"); json.dump(recs, open(rf, 'w', encoding='utf-8'), ensure_ascii=False)
        tmp = P('source', 'card', '_audit_data.json'); json.dump(data, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False)
        try:
            out = subprocess.run(['node', P('source', 'audit', 'audit.js'), P('source', 'card', 'bar_card_template.html'), tmp, rf],
                                 capture_output=True, text=True, check=True).stdout
        finally:
            os.remove(tmp)
        open(P('reports', f"audit_{W['date']}.md"), 'w', encoding='utf-8').write(out)
        mt = re.search(r'\*\*(\d+) correct, (\d+) different, (\d+) not checkable\.\*\*', out)
        ok, bad, skip = map(int, mt.groups())
        W['audit'] = (f'{ok} of {ok + bad} handicaps we could check matched the Bar Card rules' + (f'; {bad} differed (see the audit report).' if bad else '.')
                      + (f' {skip} couldn\'t be checked (no league stats yet).' if skip else ''))

    # Player of the Week history: say so when a provisional week's winner changes
    stf = P('source', 'data', 'potw_state.json')
    state = json.load(open(stf)) if os.path.exists(stf) else {}
    for W in weeks:
        top = W['nights'][0]['s']; potw = [x['p'] for x in W['nights'] if x['s'] == top]
        prev = state.get(str(W['w']))
        if prev and prev['potw'] != potw and prev['status'] == 'provisional':
            W['updated'] = f"Updated {a.today}: {' & '.join(potw)} replaces {' & '.join(prev['potw'])}"
            notes.append(f"Week {W['w']} Player of the Week updated: {' & '.join(potw)} replaces {' & '.join(prev['potw'])}")
        elif prev and prev['potw'] != potw:
            notes.append(f"**Check:** week {W['w']} was final but its Player of the Week changed ({' & '.join(prev['potw'])} -> {' & '.join(potw)}). DartConnect data may have been edited.")
        if prev and prev.get('updated') and not W.get('updated'):
            W['updated'] = prev['updated']
        state[str(W['w'])] = {'potw': potw, 'score': top, 'status': W['status'], **({'updated': W['updated']} if W.get('updated') else {})}
    json.dump(state, open(stf, 'w'), indent=1)

    html = html[:mline.start(1)] + json.dumps(weeks, ensure_ascii=False, separators=(',', ':')) + html[mline.end(1):]
    open(rp, 'w', encoding='utf-8').write(html)

    # nights CSV for the Sheet
    wk_of = {W['date']: W['w'] for W in weeks}
    with open(P('reports', 'potw_nights.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['Week', 'Date', 'Player', 'Team', '3DA used', 'Marks used', 'Turns', 'Night score', 'Best turn'])
        for r in sorted([r for r in rows if r['date'] in wk_of], key=lambda r: (r['date'], -r['score'], r['player'])):
            w.writerow([wk_of[r['date']], r['date'], r['player'], r['team'], f"{r['t3']:.2f}", f"{r['mu']:.2f}", r['turns'], r['score'], r['best']])

    # card data
    pend = [f"Week {s['w']}: {p}" for s in wsum for p in s['pending'] + s['overdue']]
    data['pending'] = pend
    if any(n.startswith('Stats snapshot') for n in notes): data['updated'] = a.today
    json.dump(data, open(P('source', 'card', 'data.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    # Beth's draft + PR summary
    if weeks:
        L = weeks[-1]; prov = L['status'] == 'provisional'
        top5 = L['nights'][:5]
        msg = [f"Subject: Week {L['w']} results – Player of the Week{' (provisional)' if prov else ''}", '',
               f"Player of the Week{' (provisional)' if prov else ''}: **{top5[0]['p']}** ({top5[0]['t']}) with {top5[0]['s']:,}" + (f", best turn {top5[0]['b']}" if top5[0]['b'] else '') + '.', '',
               'Top 5: ' + ' · '.join(f"{i + 1}. {x['p']} {x['s']:,}" for i, x in enumerate(top5)), '']
        H = L['hl']
        for lab, k in (('120+', 't120'), ('6+ marks', 'm6'), ('Checkouts', 'outs')):
            if H[k]: msg.append(f'{lab}: ' + ' · '.join(H[k]))
        if prov: msg += ['', 'Still to play: ' + '; '.join(L['pending']) + '. Player of the Week is provisional until then.']
        for W in weeks[:-1]:
            if W.get('updated') and W['updated'].startswith('Updated ' + a.today): msg += ['', f"Week {W['w']} Player of the Week updated: {W['updated'].split(': ', 1)[1]}."]
        msg += ['', f"Full report: https://kzeitz.github.io/cheers-bar-card/report/?w={L['w']}", '', 'Beth']
        os.makedirs(P('reports', 'messages'), exist_ok=True)
        open(P('reports', 'messages', f"week_{L['w']:02d}.md"), 'w', encoding='utf-8').write('\n'.join(msg) + '\n')
    S = []
    for s in wsum:
        if s['waiting']: S.append(f"**Waiting for scores, week {s['w']}:** " + '; '.join(s['waiting']) + '. Don\'t merge until they\'re in; press Run workflow again.')
        if s['overdue']: S.append(f"**Makeup overdue, week {s['w']}:** " + '; '.join(s['overdue']) + '. League director decides (Forfeit or Dropped on the Makeups tab).')
        if s['pending']: S.append(f"Makeup pending, week {s['w']}: " + '; '.join(s['pending']) + ' (Player of the Week provisional).')
    if weeks:
        L = weeks[-1]
        S.append(f"**Week {L['w']} ({L['date']}) Player of the Week{' (provisional)' if L['status'] == 'provisional' else ''}: {L['nights'][0]['p']} {L['nights'][0]['s']:,}**")
        S.append('Top 5: ' + ' · '.join(f"{x['p']} {x['s']:,}" for x in L['nights'][:5]))
        S.append('Handicap check: ' + (L['audit'] or 'n/a'))
        F = L['fair']; S.append(f"Fair play check (lower/middle/higher): {F['weak'][0]} / {F['mid'][0]} / {F['strong'][0]}")
    S += notes
    S.append(f"New matches read this run: {len(new)}")
    text = '\n\n'.join(S)
    print(text)
    if a.summary: open(a.summary, 'w', encoding='utf-8').write(text + '\n')

if __name__ == '__main__':
    main()
