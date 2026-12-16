"""Weekly winners by the ADA rating group, and where each part's points come from.

Groups use the player's ADA rating in effect that week: 13 or less, 14-15, 16 or more.
This is the grouping that reproduces the ADA's own 0 / 0 / 17 (first 17 weeks), and it produces the corrected
Scoring v2 split of 3 / 1 / 14 over all 18 weeks (see DECISIONS.md, Background, "Why the scoring changed")."""
import sys, io, contextlib
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
with contextlib.redirect_stdout(io.StringIO()):          # the imported modules print their own checks; keep this output short
    from motw_fit import *
P=lambda *a: print('##',*a)
def g(r): return 'lower' if r<=13 else 'middle' if r<=15 else 'higher'
sc_v2={(r['date'],r['player']):r['score'] for r in rows}
sc_pc={(r['date'],r['player']):r['raw'][0]/r['turns']*100 for r in rows}      # the personal part alone
def wins(score_of,upto):
    out=[]
    for d in weeks[:upto]:
        cand=[(v,p) for (dd,p),v in score_of.items() if dd==d]; out.append((d,max(cand)[1]))
    return out
share=Counter(g(rating(r['player'],wk_no[r['date']])) for r in rows if rating(r['player'],wk_no[r['date']]))
tot=sum(share.values()); P('share of player-nights by rating group:',{k:f'{100*v/tot:.0f}%' for k,v in share.items()},tot,'player-nights')
for up in (17,18):
    for name,wl in (('ADA MOTW',[(weeks[w-1],ada_win[w]) for w in range(1,up+1)]),('personal part only',wins(sc_pc,up)),('Scoring v2',wins(sc_v2,up))):
        c=Counter(g(rating(p,wk_no[d])) for d,p in wl); who={p for d,p in wl}
        P(f'weeks 1-{up} {name:20s} lower/middle/higher = {c["lower"]}/{c["middle"]}/{c["higher"]}  ({len(who)} different winners)')
parts=defaultdict(lambda:[[] for _ in range(6)])
for r in rows:
    rt=rating(r['player'],wk_no[r['date']])
    if rt is None: continue
    k=g(rt)
    for i in range(5): parts[k][i].append(r['parts'][i])
    parts[k][5].append(r['score'])
P('average points per 100 turns by rating group: personal, skill, big shots, finishing, winning, night score')
for k in ('lower','middle','higher'): P(' ',k,len(parts[k][0]),'nights',[round(st.mean(v)) for v in parts[k]])
P('the 18 Scoring v2 winners and their rating that week:')
for d,p in wins(sc_v2,18): P(' ',wk_no[d],p,rating(p,wk_no[d]),g(rating(p,wk_no[d])) if rating(p,wk_no[d]) else 'no rating printed')
