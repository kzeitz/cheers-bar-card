import sys,re,math,csv,io; import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from score import *
from skill_and_gaps import tda, mpr
from ada import summary, weekly
from collections import defaultdict, Counter
import statistics as st
def spearman(a,b):
    def rk(x):
        s=sorted(x); return [sum(i+1 for i,v in enumerate(s) if v==xi)/sum(1 for v in s if v==xi) for xi in x]
    ra,rb=rk(a),rk(b); ma,mb=st.mean(ra),st.mean(rb)
    return sum((x-ma)*(y-mb) for x,y in zip(ra,rb))/math.sqrt(sum((x-ma)**2 for x in ra)*sum((y-mb)**2 for y in rb))
# tertiles of the regulars by season 3DA
reg=sorted([p for p in REG if p in tda],key=lambda p:tda[p]); n=len(reg)
grp={p:('lower' if i<round(n/3) else 'middle' if i<round(2*n/3) else 'higher') for i,p in enumerate(reg)}
print('regulars:',n,'| group sizes',Counter(grp.values()))
def winners(upto):
    c=Counter(); who=[]
    for d in weeks[:upto]:
        top=max([r for r in rows if r['date']==d],key=lambda r:r['score']); who.append(top['player']); c[grp.get(top['player'],'sub')]+=1
    return c,who
for up in (17,18):
    c,who=winners(up); print(f'Scoring v2 weekly winners, weeks 1-{up}: lower/middle/higher = {c["lower"]}/{c["middle"]}/{c["higher"]} (sub {c["sub"]}) | different winners {len(set(who))}')
# ADA winners by group (weekly list top row; week 1 from the summary)
ada_win={}
for w in range(1,19):
    if w==1: ada_win[w]=max(summary[1],key=summary[1].get)
    else: ada_win[w]=max(weekly[w],key=lambda p:weekly[w][p][1])
for up in (17,18):
    c=Counter(grp.get(ada_win[w],'sub') for w in range(1,up+1)); print(f'ADA MOTW weekly winners, weeks 1-{up}: lower/middle/higher = {c["lower"]}/{c["middle"]}/{c["higher"]} | different winners {len({ada_win[w] for w in range(1,up+1)})}')
# agreement between our season standings and the ADA's season MOTW totals (ranked regulars only)
def agree(upto):
    ours=mvp(upto); names=[o[0] for o in ours if o[0] in summary[upto]]
    a=[o[2] for o in ours if o[0] in summary[upto]]; b=[summary[upto][p] for p in names]
    return spearman(a,b),len(names)
for up in (17,18): r,k=agree(up); print(f'rank agreement of Scoring v2 standings with the ADA season MOTW after week {up}: {r:.2f} (n={k})')
# final table: Scoring v2 MVP vs ADA MOTW rank
adarank={p:i+1 for i,(p,v) in enumerate(sorted(summary[18].items(),key=lambda kv:-kv[1]))}
team_of={}
for m in M:
    for l in m['legs']:
        for s,tm in (('home',m['home']),('away',m['away'])):
            for p in l[s]['players']: team_of[p]=tm
print('\nFINAL: rank | player | team | nights | 3DA | v2 standing | ADA MOTW rank')
for i,o in enumerate(mvp(18)[:12]): print(i+1,o[0],team_of.get(o[0]),o[1],round(tda[o[0]],1),o[2],adarank.get(o[0]))
# the same three players ranks in the doc's earlier table
print('\nBleu / Nathan / Peyton / Joshua / Ben ranks in our standings:',{p:[x[0] for x in mvp(18)].index(p)+1 for p in ('Bleu Patino','Nathan Markham','Peyton Markham','Joshua Satrom','Ben Newman')})
