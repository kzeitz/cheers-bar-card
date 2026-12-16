"""Cheers Monday weekly update.

Run from the repo root:
    python source/weekly/weekly_update.py [--offline] [--today YYYY-MM-DD] [--summary PATH]

What it does (rules: DECISIONS.md, "How Player of the Week and MVP are scored" and "For consideration", special cases):
  1. Reads the season's completed matches from DartConnect's public pages
     (tv.dartconnect.com match list, recap.dartconnect.com match + turn data).
     Each completed match is saved once under source/data/matches/ and never fetched again.
  2. Adds a stats snapshot to source/card/data.json from DartConnect's public leaderboard
     (the same numbers as the League Portal export) after each new league night.
  2b. Writes the Sheet's feeds in reports/: player_stats.csv (latest snapshot: 3DA, MPR, legs, team), sheet_teams.csv,
      sheet_schedule.csv and rule_status.csv (from source/data/rule_status.json). The Sheet reads them on its Stats Feed tab.
  3. Scores every player-night for Player of the Week (personal, skill, big shots, finishing,
     winning) and rebuilds reports/potw_nights.csv
     (the Google Sheet reads this file).
  4. Rebuilds the weekly report data (source/report/weeks.json), runs the handicap audit
     for new weeks, and writes Beth's draft message.
  5. Writes a short summary (for the pull request) to --summary.

Waiting matches: everything counts in the week the match was scheduled. A scheduled match with no
DartConnect result is simply "waiting" (no one has to log it as a makeup), and the week stays provisional
until the result appears; the next run picks it up by itself. A match still unreported after MAKEUP_DAYS
becomes "overdue" for the league director. The Sheet's Makeups tab (read from MAKEUPS_CSV if set) is optional:
it can add the new date to a waiting match or mark it Forfeit/Dropped. reports/waiting_matches.csv lists every
waiting or overdue match for the Sheet to read. If a final week's winner changes, the summary flags it for a check.
The league night itself is not counted until the day after (a match scheduled for today hasn't been played yet), so a run on
match day never lists that night's matches as waiting.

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

# ---- Player of the Week scoring (DECISIONS.md, "How Player of the Week and MVP are scored"; Sheet: Settings) ----
# Each turn is ranked against the player's own earlier turns (personal) and the league's earlier turns (skill),
# 01 and cricket separately. Night score = (all points / turns thrown) x 100.
PERSONAL_MAX = 10      # a turn at your usual level (median) earns 0, one as good as your best earns 10
SKILL_MAX = 3          # a turn can instead earn up to 3 for beating the league's usual turn (it takes the better of the two)
BIG_01 = ((180, 4), (140, 2), (100, 1))   # big-shot bonus: ton +1, 140+ +2, 180 +4
BIG_MARKS = ((9, 4), (7, 2), (5, 1))      # cricket: 5 marks +1, 7 marks +2, 9 marks +4 (single bull 2 marks, double bull 3)
FINISH = 3             # each 01 checkout or cricket close (last turn of a leg your side won)
LEG_WIN = 10           # each leg your side won
SCALE = 100            # night score = points / turns x 100 ("points per 100 turns"), a whole number
FLOOR_3DA, FLOOR_MARKS = 25, 0.80          # used only for the fair-play groups' 3DA fallback
LEAGUE_3DA = 40.67     # fallback 3DA shown for a player with no stats at all
BEST_NIGHTS = 10      # standing = average of your best 10 nights (all of them until you have 10)
RANK_MIN_SHARE = 0.5   # ranked once you've played half the league's nights so far, rounded up (regulars only; subs are never ranked)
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
    # a match can be split into several sets (e.g. when it was resumed); join them in order
    meta = [x for st in M['segments'][''] for x in st]; legs = [x for st in G['segments'][''] for x in st]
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

def r1(x): return math.floor(x * 10 + 0.5) / 10

def mdn(xs):
    """Median of a sorted list, to one decimal (None if the list is empty)."""
    n = len(xs)
    if not n: return None
    return r1(xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2)

def mid_pct(xs, x):
    """Mid-rank percentile of x in the sorted list xs (0..1): half the ties count below."""
    import bisect
    return (bisect.bisect_left(xs, x) + bisect.bisect_right(xs, x)) / 2 / len(xs)

def big_bonus(typ, v):
    for th, pts in (BIG_MARKS if typ == 'M' else BIG_01):
        if v >= th: return pts
    return 0

def score_nights(matches, snapshots, full_to_key):
    """One row per player-night with the night score and its five parts (DECISIONS.md, "How Player of the Week and MVP are scored")."""
    # turns and legs per player-night
    N = {}
    for m in matches:
        for leg in m['legs']:
            if leg['forfeit'] or not leg['turns']: continue
            side_of = {'h': leg['home'], 'a': leg['away']}
            for sd, S in side_of.items():
                for name in S['players']:
                    team = m['home'] if sd == 'h' else m['away']
                    r = N.setdefault((m['date'], name), {'team': team, 'turns': [], 'match': m['league_match_id'], 'legs': 0, 'won': 0})
                    r['legs'] += 1; r['won'] += 1 if S['win'] else 0
            last = len(leg['turns']) - 1
            for i, (side, name, ts, cur) in enumerate(leg['turns']):
                team = m['home'] if side == 'h' else m['away']
                r = N.setdefault((m['date'], name), {'team': team, 'turns': [], 'match': m['league_match_id'], 'legs': 0, 'won': 0})
                if leg['st'] == 'M':
                    mk = potw_marks(ts); fin = i == last and side_of[side]['win']
                    lab = (f'{mk}-mark game shot' if fin else f'{mk}-mark round') + (f' ({dart_list(ts)})' if has_dart_detail(ts) else '')
                    r['turns'].append(('M', mk, fin, lab))
                else:
                    sc = ts if isinstance(ts, int) else 0; fin = cur == 0 and sc > 0
                    r['turns'].append(('P', sc, fin, f'{sc} checkout' if fin else str(sc)))
    # 3DA going in (shown on the report; used for the fair-play groups)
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
    def snap_before(d):
        c = [s for s in snapshots if s['through'] < d]
        return max(c, key=lambda s: s['through']) if c else None
    rows = []
    for d in sorted({d for d, _ in N}):
        today = [(n, v) for (dd, n), v in N.items() if dd == d and v['turns']]
        earlier = [t for (dd, n), v in N.items() if dd < d for t in v['turns']]
        lref = {k: sorted(t[1] for t in (earlier or [t for _, v in today for t in v['turns']]) if t[0] == k) for k in 'PM'}
        for n, v in today:
            mine = [t for (dd, nn), vv in N.items() if nn == n and dd < d for t in vv['turns']] or v['turns']
            ref = {k: sorted(t[1] for t in mine if t[0] == k) or sorted(t[1] for t in v['turns'] if t[0] == k) for k in 'PM'}
            meds = [mdn(ref['P']), mdn(ref['M']), mdn(lref['P']), mdn(lref['M'])]   # the usual turns the scoring compares with: your 01, your cricket, league 01, league cricket
            pe = sk = bs = fi = 0.0; nb = nf = 0; scored = []; cnt = [0, 0, 0, 0, 0]   # cnt: turns that earned Personal points, turns that earned Skill points, big shots worth +1, +2, +4
            for typ, val, fin, lab in v['turns']:
                p = PERSONAL_MAX * max(0.0, mid_pct(ref[typ], val) - 0.5) * 2 if ref[typ] else 0.0
                l = SKILL_MAX * max(0.0, mid_pct(lref[typ], val) - 0.5) * 2 if lref[typ] else 0.0
                extra = max(0.0, l - p); b = big_bonus(typ, val); f = FINISH if fin else 0
                pe += p; sk += extra; bs += b; fi += f; nb += 1 if b else 0; nf += 1 if fin else 0
                cnt[0] += 1 if p > 0 else 0; cnt[1] += 1 if extra > 0 else 0
                if b: cnt[{1: 2, 2: 3, 4: 4}[b]] += 1
                tot = p + extra + b + f
                if tot > 0: scored.append((lab, tot))
            wn = LEG_WIN * v['won']; nt = len(v['turns']); k = SCALE / nt
            s = snap_before(d); key = full_to_key.get(n)
            st = s['players'].get(key) if (s and key) else None
            if st and st[0]: t3 = r2(st[1] / st[0] * 3)
            else:
                dd_, pp = own01[(d, n)]; t3 = r2(pp / dd_ * 3) if dd_ else LEAGUE_3DA
            cm = [t[1] for t in mine if t[0] == 'M']
            mu = sum(cm) / len(cm) if cm else 0.0
            top = sorted(scored, key=lambda z: -z[1])
            rows.append({'date': d, 'player': n, 'team': v['team'], 't3': t3, 'mu': mu, 'turns': nt,
                         'score': js_round((pe + sk + bs + fi + wn) * k), 'best': top[0][0] if top else '', 'match': v['match'],
                         'parts': [js_round(pe * k), js_round(sk * k), js_round(bs * k), js_round(fi * k), js_round(wn * k)],
                         'raw': [r1(pe), r1(sk), bs, fi, wn], 'nbig': nb, 'nfin': nf, 'legs': v['legs'], 'won': v['won'],
                         'top': [[l_, r1(x)] for l_, x in top[:3]], 'med': meds, 'cnt': cnt})
    return rows

def highlights(matches, rows_by_key):
    """One row per big turn: {'p': player, 't': team, 'v': value shown, 'd': detail, 'n': number for sorting}."""
    t120, m6, outs = [], [], []
    for m in matches:
        for leg in m['legs']:
            if leg['forfeit']: continue
            for (side, name, ts, cur) in leg['turns']:
                team = m['home'] if side == 'h' else m['away']
                if leg['st'] == 'M':
                    k = dc_marks(ts)
                    if k >= 6: m6.append({'p': name, 't': team, 'v': f'{k} marks', 'd': dart_list(ts) if has_dart_detail(ts) else '', 'n': k})
                elif isinstance(ts, int):
                    if ts >= 120: t120.append({'p': name, 't': team, 'v': str(ts), 'd': '', 'n': ts})
                    if cur == 0 and ts > 0:
                        avg = rows_by_key.get((m['date'], name), {}).get('t3', 99)
                        if ts >= 60: outs.append({'p': name, 't': team, 'v': str(ts), 'd': '', 'n': ts})
                        elif ts >= 2 * avg: outs.append({'p': name, 't': team, 'v': str(ts), 'd': f"twice {name.split()[0]}'s average", 'n': ts})
    srt = lambda L: sorted(L, key=lambda x: (-x['n'], x['p']))
    return {'t120': srt(t120), 'm6': srt(m6), 'outs': srt(outs)}

# ------------------------------------------------------------------ handicap audit details
def audit_misses(path):
    """The games an audit report marks as different, in plain words for the report and the pull request."""
    out, match, home, away = [], '', '', ''
    for line in open(path, encoding='utf-8'):
        h = re.match(r'^### (.+?) \(home\) v (.+?)\s*$', line)
        if h: home, away = h.group(1), h.group(2); match = f'{home} v {away}'; continue
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) < 5 or '✗' not in c[4]: continue
        gm = re.match(r'^(\d+)\s+(\S+)', c[0]); n, typ = (gm.group(1), gm.group(2)) if gm else ('', c[0])
        hp, _, ap = c[1].partition(' v ')
        singles = '&' not in hp
        kind = 'cricket' if typ == 'Cricket' else f"{typ} {'singles' if singles else 'doubles'}"
        hn, an = (hp, ap) if singles else (home, away)
        def say(v):
            v = v.strip()
            if v == 'none': return 'no handicap'
            m = re.match(r'^Starting score:\s*(\d+)-(\d+)$', v)
            if m: return f'{hn} {m.group(1)}, {an} {m.group(2)}'
            m = re.match(r'^(Home|Away) handicap:\s*(\d+)M$', v)
            if m: return f"{home if m.group(1) == 'Home' else away} {m.group(2)} free mark{'s' if m.group(2) != '1' else ''}"
            return v
        out.append({'m': match, 'g': f'Game {n}, {kind}: {c[1]}', 'e': say(c[2]), 'c': say(c[3])})
    return out

# ------------------------------------------------------------------ report data
def build_weeks(data, matches, rows, makeups, today, old_weeks):
    sched = defaultdict(list)
    for rnd, date, h, a in data['schedule']: sched[(rnd, date)].append((h, a))
    played = {(m['round'], m['home'], m['away']): m for m in matches}
    mk_by = {(x['week'], x['home'], x['away']): x for x in makeups}
    weeks, summary = [], []
    rounds = sorted(sched)
    team_nights = Counter(); team_legs = Counter(); player_nights = defaultdict(list); fair = defaultdict(list)
    rostered = {data['full'].get(k, k) for v in data['teams'].values() for k in v}
    league_nights = 0
    for rnd, date in rounds:
        if date >= today: break   # tonight's matches haven't been played yet; they count from the next day
        games = sched[(rnd, date)]
        bye = [a if h == '- BYE -' else h for h, a in games if '- BYE -' in (h, a)]
        real = [(h, a) for h, a in games if '- BYE -' not in (h, a)]
        waiting, overdue, done, feed = [], [], [], []
        for h, a in real:
            m = played.get((rnd, h, a))
            mk = mk_by.get((rnd, h, a))
            if m: done.append(m); continue
            if mk and mk['status'] in ('Forfeit', 'Dropped'): continue
            deadline = (dt.date.fromisoformat(date) + dt.timedelta(days=MAKEUP_DAYS)).isoformat()
            label = f'{h} v {a}' + (f' (set for {mk["date"]})' if mk and mk.get('date') else '')
            late = today > deadline
            (overdue if late else waiting).append(label)
            feed.append([rnd, date, h, a, 'Overdue' if late else 'Waiting', deadline])
        if not done:
            if waiting or overdue: summary.append({'w': rnd, 'date': date, 'waiting': waiting, 'overdue': overdue, 'feed': feed})
            break
        league_nights += 1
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
            team = lst[-1][1]; need = math.ceil(league_nights * RANK_MIN_SHARE)
            sc = sorted((s for s, _ in lst), reverse=True); n = min(len(sc), BEST_NIGHTS)
            row = {'p': p, 't': team, 'np': len(lst), 'n': n, 'm': need, 'v': js_round(sum(sc[:n]) / n) if len(sc) >= need and n else None}
            if p not in rostered:   # subs aren't ranked for MVP; their average is kept for the Subs list
                row.update({'sub': True, 'teams': len({t for _, t in lst}), 'v': js_round(sum(sc[:n]) / n) if n else None})
            st.append(row)
        st.sort(key=lambda s: (s.get('sub', False), s['v'] is None, -(s['v'] or 0), s['p']))
        teams = sorted([{'t': t, 'l': team_legs[t], 'n': team_nights[t]} for t in team_nights], key=lambda x: (-x['l'], x['t']))
        old = next((o for o in old_weeks if o['w'] == rnd), {})
        audit = old.get('audit') or ''
        status = 'provisional' if (waiting or overdue) else 'final'
        weeks.append({'w': rnd, 'date': date, 'status': status, 'pending': overdue + waiting,
                      'nights': [{'p': r['player'], 't': r['team'], 's': r['score'], 'b': r['best'], 'a': r['t3'], 'x': r['parts'], 'r': r['raw'], 'n': r['turns'], 'bp': r['top'][0][1] if r['top'] else None} for r in W],
                      'standings': st, 'teams': teams,
                      'fair': {k: [js_round(sum(v) / len(v)), len(v)] if v else [0, 0] for k, v in ((k, fair[k]) for k in ('weak', 'mid', 'strong'))},
                      'hl': highlights([m for m in matches if m['date'] == date], {(r['date'], r['player']): r for r in rows}),
                      'audit': audit, 'bye': ', '.join(bye)})
        summary.append({'w': rnd, 'date': date, 'waiting': waiting, 'overdue': overdue, 'feed': feed})
    return weeks, summary

# ------------------------------------------------------------------ Bar Card stats
def player_stats(data, matches, rows, weeks):
    """Small per-player summary for the Bar Card: rank, nights, week-by-week averages, highlights, head-to-head legs."""
    full = data['full']; wk_of = {W['date']: W['w'] for W in weeks}
    snaps = sorted(data['snapshots'], key=lambda s: s['through'])
    def avg(v): return (r2(v[1] / v[0] * 3) if v[0] else None, r2(v[4] / v[3] * 3) if v[3] else None)
    names = sorted({r['player'] for r in rows} | {full[k] for s in snaps for k in s['players'] if k in full})
    idx = {n: i for i, n in enumerate(names)}
    P = {}
    for n in names:
        key = next((k for k, v in full.items() if v == n), None)
        trend, prev = [], [0] * 6
        for s in snaps:
            cur = s['players'].get(key, [0] * 6)
            night = [c - p for c, p in zip(cur, prev)]
            if any(cur):
                nt, nm = avg(night); ct, cm = avg(cur)
                trend.append([s['nights'], nt, nm, ct, cm])
            prev = cur
        P[n] = {'trend': trend, 'nights': [], 'hl': {'t120': [], 'm6': [], 'outs': []}}
    # Player of the Week nights and cricket average with the bull rule
    adj = defaultdict(lambda: [0, 0])
    for m in matches:
        for leg in m['legs']:
            if leg['forfeit'] or leg['st'] != 'M': continue
            for (side, name, ts, cur) in leg['turns']:
                adj[name][0] += potw_marks(ts); adj[name][1] += 1
    for r in rows:
        if r['date'] not in wk_of: continue
        W = next(x for x in weeks if x['date'] == r['date'])
        rank = 1 + sum(1 for x in W['nights'] if x['s'] > r['score'])
        P[r['player']]['nights'].append({'w': wk_of[r['date']], 's': r['score'], 'rk': rank, 'of': len(W['nights']), 'b': r['best'],
                                         't3': r['t3'], 'mu': round(r['mu'], 2), 'turns': r['turns'], 'parts': r['parts'], 'raw': r['raw'],
                                         'nbig': r['nbig'], 'nfin': r['nfin'], 'legs': r['legs'], 'won': r['won'], 'top': r['top'], 'team': r['team'], 'med': r['med'], 'cnt': r['cnt']})
    for n, (mk, t) in adj.items():
        if n in P and t: P[n]['adj'] = round(mk / t, 2)
    # highlights and head-to-head legs
    legs = []
    for m in matches:
        if m['date'] not in wk_of: continue
        w = wk_of[m['date']]
        for leg in m['legs']:
            if leg['forfeit']: continue
            h = [idx[x] for x in leg['home']['players'] if x in idx]; a = [idx[x] for x in leg['away']['players'] if x in idx]
            if h and a: legs.append([w, 'C' if leg['st'] == 'M' else leg['game'].split()[0], h, a, 0 if leg['home']['win'] else 1])
            for (side, name, ts, cur) in leg['turns']:
                if name not in P: continue
                H = P[name]['hl']
                if leg['st'] == 'M':
                    k = dc_marks(ts)
                    if k >= 6: H['m6'].append([w, f'{k} marks', dart_list(ts) if has_dart_detail(ts) else ''])
                elif isinstance(ts, int):
                    if ts >= 120: H['t120'].append([w, str(ts), ''])
                    if cur == 0 and ts >= 60: H['outs'].append([w, str(ts), ''])
    # season standing and rank from the latest week
    if weeks:
        st = weeks[-1]['standings']; ranked = [x for x in st if x['v'] is not None and not x.get('sub')]
        for x in st:
            if x['p'] in P:
                P[x['p']].update({'team': x['t'], 'sub': x.get('sub', False), 'teams': x.get('teams', 1), 'v': x['v'], 'np': x['np'], 'N': x['n'], 'M': x['m'],
                                  'rank': (1 + sum(1 for y in ranked if y['v'] > x['v'])) if x['v'] is not None and not x.get('sub') else None, 'of': len(ranked)})
    return {'asof': weeks[-1]['w'] if weeks else 0, 'names': names, 'players': P, 'legs': legs}

# ------------------------------------------------------------------ Sheet stats
def write_player_stats_csv(snapshots, path, teams=None):
    """reports/player_stats.csv: one row per player from the latest stats snapshot, for the Sheet's Stats Feed tab.
    Same arithmetic as the Bar Card: 3DA = '01 points / darts x 3, MPR = cricket marks / darts x 3, legs = '01 + cricket legs.
    Team is the player's roster team, or 'Sub' for anyone not on a roster. (New columns go on the end so older Sheet lookups keep working.)"""
    if not snapshots: return
    s = max(snapshots, key=lambda x: x['through'])
    team_of = {k: t for t, keys in (teams or {}).items() for k in keys}
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['Player', '3DA', 'MPR', 'Legs played', 'Stats through', 'Team'])
        for key in sorted(s['players']):
            v = s['players'][key]
            w.writerow([key, f'{r2(v[1] / v[0] * 3):.2f}' if v[0] else '', f'{r2(v[4] / v[3] * 3):.2f}' if v[3] else '',
                        v[2] + v[5], s['through'], team_of.get(key, 'Sub')])

def write_sheet_feeds(data):
    """Small CSVs the Sheet's Stats Feed tab reads, so nothing on the Sheet has to be typed by hand:
    sheet_teams.csv (rosters, captains, subs from teams.json), sheet_schedule.csv (league nights),
    rule_status.csv (from source/data/rule_status.json: where each rule version stands)."""
    with open(P('reports', 'sheet_teams.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['Kind', 'Team', 'Captain', 'Other regular'])
        for team, keys in data['teams'].items():
            w.writerow(['roster', team, keys[0] if keys else '', keys[1] if len(keys) > 1 else ''])
        for s in data.get('subs', []):
            w.writerow(['sub', '', s, ''])
    nights = sorted({(d, rnd) for rnd, d, _, _ in data['schedule']})
    with open(P('reports', 'sheet_schedule.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['Week', 'Date'])
        for d, rnd in nights: w.writerow([rnd, d])
    sf = P('source', 'data', 'rule_status.json')
    if os.path.exists(sf):
        with open(P('reports', 'rule_status.csv'), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['Rule', 'Status'])
            for rule, status in json.load(open(sf, encoding='utf-8')).items(): w.writerow([rule, status])

# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--offline', action='store_true', help='use saved matches only; no snapshot added')
    ap.add_argument('--today', default=dt.date.today().isoformat())
    ap.add_argument('--summary', default='')
    a = ap.parse_args()
    data = json.load(open(P('source', 'card', 'data.json'), encoding='utf-8'))
    data['teams'] = json.load(open(P('source', 'card', 'teams.json'), encoding='utf-8'))['teams']   # rosters live in teams.json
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
    rp = P('source', 'report', 'weeks.json')
    old_weeks = json.load(open(rp, encoding='utf-8'))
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
        W['audit'] = (f'{ok} of {ok + bad} handicaps we could check matched the Bar Card rules' + (f'; {bad} differed (listed below).' if bad else '.')
                      + (f' {skip} couldn\'t be checked (no league stats yet).' if skip else ''))

    # which games differed, from each week's audit report (shown on the report and in the pull request)
    for W in weeks:
        af = P('reports', f"audit_{W['date']}.md")
        if os.path.exists(af):
            W['ax'] = audit_misses(af); W['af'] = f"reports/audit_{W['date']}.md"
            W['audit'] = W['audit'].replace('(see the audit report)', '(listed below)')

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

    open(rp, 'w', encoding='utf-8').write(json.dumps(weeks, ensure_ascii=False, separators=(',', ':')) + '\n')

    # nights CSV for the Sheet
    wk_of = {W['date']: W['w'] for W in weeks}
    with open(P('reports', 'potw_nights.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['Week', 'Date', 'Player', 'Team', '3DA going in', 'Legs won', 'Turns', 'Night score', 'Best turn'])
        for r in sorted([r for r in rows if r['date'] in wk_of], key=lambda r: (r['date'], -r['score'], r['player'])):
            w.writerow([wk_of[r['date']], r['date'], r['player'], r['team'], f"{r['t3']:.2f}", f"{r['won']} of {r['legs']}", r['turns'], r['score'], r['best']])

    # feeds for the Sheet's Stats Feed tab (stats, teams, schedule, rule status)
    try:
        write_player_stats_csv(data['snapshots'], P('reports', 'player_stats.csv'), data['teams'])
        write_sheet_feeds(data)
    except Exception as e:   # never let this stop the weekly update
        print('warning: Sheet feeds not written:', e)
    try:   # every match still waiting (or overdue); a match drops off this list by itself once DartConnect has its result
        with open(P('reports', 'waiting_matches.csv'), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['Week', 'Date', 'Home', 'Away', 'Status', 'Deadline'])
            for s_ in wsum:
                for r_ in s_['feed']: w.writerow(r_)
    except Exception as e:
        print('warning: waiting_matches.csv not written:', e)

    # per-player stats for the Bar Card (Your stats / Compare)
    data['stats'] = player_stats(data, matches, rows, weeks)

    # card data
    pend = [f"Week {s['w']}: {p}" for s in wsum for p in s['waiting'] + s['overdue']]
    data['pending'] = pend
    if any(n.startswith('Stats snapshot') for n in notes): data['updated'] = a.today
    json.dump({k: v for k, v in data.items() if k != 'teams'}, open(P('source', 'card', 'data.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    # Beth's draft + PR summary
    if weeks:
        L = weeks[-1]; prov = L['status'] == 'provisional'
        top5 = L['nights'][:5]
        msg = [f"Subject: Week {L['w']} results – Player of the Week{' (provisional)' if prov else ''}", '',
               f"Player of the Week{' (provisional)' if prov else ''}: **{top5[0]['p']}** ({top5[0]['t']}) with {top5[0]['s']:,}" + (f", best turn {top5[0]['b']}" if top5[0]['b'] else '') + '.', '',
               'Top 5: ' + ' · '.join(f"{i + 1}. {x['p']} {x['s']:,}" for i, x in enumerate(top5)), '']
        H = L['hl']
        for lab, k in (('120+', 't120'), ('6+ marks', 'm6'), ('Checkouts', 'outs')):
            if H[k]: msg.append(f'{lab}: ' + ' · '.join(x['p'] + ' ' + x['v'] + (f" ({x['d']})" if x['d'] else '') for x in H[k]))
        if prov: msg += ['', 'Still to play: ' + '; '.join(L['pending']) + '. Player of the Week is provisional until then.']
        for W in weeks[:-1]:
            if W.get('updated') and W['updated'].startswith('Updated ' + a.today): msg += ['', f"Week {W['w']} Player of the Week updated: {W['updated'].split(': ', 1)[1]}."]
        msg += ['', f"Full report: https://kzeitz.github.io/cheers-bar-card/report/?w={L['w']}", '', 'Beth']
        os.makedirs(P('reports', 'messages'), exist_ok=True)
        open(P('reports', 'messages', f"week_{L['w']:02d}.md"), 'w', encoding='utf-8').write('\n'.join(msg) + '\n')
    S = []
    for s in wsum:
        if s['waiting']: S.append(f"**Waiting for scores, week {s['w']}:** " + '; '.join(s['waiting']) + '. Player of the Week is provisional until they\'re in. Press Run workflow again once DartConnect has them.')
        if s['overdue']: S.append(f"**Overdue, week {s['w']}:** " + '; '.join(s['overdue']) + f'. Past the {MAKEUP_DAYS}-day deadline: league director decides (Forfeit or Dropped on the Makeups tab).')
    if weeks:
        L = weeks[-1]
        S.append(f"**Week {L['w']} ({L['date']}) Player of the Week{' (provisional)' if L['status'] == 'provisional' else ''}: {L['nights'][0]['p']} {L['nights'][0]['s']:,}**")
        S.append('Top 5: ' + ' · '.join(f"{x['p']} {x['s']:,}" for x in L['nights'][:5]))
        S.append('Handicap check: ' + (L['audit'] or 'n/a'))
        if L.get('ax'): S.append('\n'.join(f"- **{x['m']}**, {x['g']}. Entered: {x['e']}. Card: {x['c']}." for x in L['ax']))
        F = L['fair']; S.append(f"Fair play check (lower/middle/higher): {F['weak'][0]} / {F['mid'][0]} / {F['strong'][0]}")
    S += notes
    S.append(f"New matches read this run: {len(new)}")
    text = '\n\n'.join(S)
    print(text)
    if a.summary: open(a.summary, 'w', encoding='utf-8').write(text + '\n')

if __name__ == '__main__':
    main()
