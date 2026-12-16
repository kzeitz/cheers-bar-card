"""Cross-checks on the typed-in ADA reports (source/data/ada_reports/slice_*.md)."""
import sys, io, contextlib
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
with contextlib.redirect_stdout(io.StringIO()):
    from ada import *
import re, csv
from collections import defaultdict
P=lambda *a: print('&&',*a)
# 1) every season summary equals the week before plus that week's points (shown for week 18, all players)
t=open(os.path.join(HERE,'..','..','data','ada_reports','slice_7.md'),encoding='utf-8').read(); bl=re.findall(r'```\n(.*?)```',t,re.S)
wk={(r['first'].lower(),r['last'].lower()):float(r['total_pts']) for r in csv.DictReader(io.StringIO(bl[1]))}
sm={(r['first'].lower(),r['last'].lower()):float(r['total_motw_pts']) for r in csv.DictReader(io.StringIO(bl[2]))}
prev={tuple(k.lower().split(' ',1)):v for k,v in summary[17].items()}
bad=[k for k,v in sm.items() if abs(prev.get(k,0)+wk.get(k,0)-v)>0.002]
P(f'week 18: players whose week 17 total plus week 18 points equals the new total: {len(sm)-len(bad)} of {len(sm)}')
# 2) each team's points per week add up to its printed total (week 18 standings)
st_=list(csv.DictReader(io.StringIO(bl[0])))
ok=all(sum(int(x.split('-')[1]) for x in r['points_per_week'].split('/'))==int(r['total_pts']) for r in st_)
P(f'week 18 standings: every team\'s points per week add up to its total -> {ok} ({len(st_)} teams)')
# 3) the printed weekly lists against differences of the running totals
pts=defaultdict(dict)
for w in range(1,19):
    for p,v in summary[w].items(): pts[w][p]=round(v-summary.get(w-1,{}).get(p,0),3)
n=bad=0
for w,d in weekly.items():
    for p,(a,v) in d.items():
        n+=1; bad+= abs(pts[w].get(p,0)-v)>0.01
P(f'weekly list points that agree with the difference of the running totals: {n-bad} of {n} (the rest come from makeups counted after a summary was printed, and a few errors in the ADA reports)')
