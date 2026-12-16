import sys,re,math; import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from hcp import *
from collections import defaultdict
# ---------- A. how many misses vanish if one player's rating were a point different?
def exp501(th,ta,single):
    if not single: th,ta=even_up(th),even_up(ta)
    lo,hi=min(th,ta),max(th,ta); return 501 if lo==hi else max(201,hu(501*Fraction(int(lo),int(hi))))
def expcr(th,ta):
    th,ta=even_up(th),even_up(ta); lo,hi=min(th,ta),max(th,ta); return 0 if lo==hi else hu(21*(1-Fraction(int(lo),int(hi))))
res,miss=check(18)
fix=Counter(); tot=Counter()
for w,kind,hp,ap,exp,act in miss:
    base={p:rating(p,w) for p in hp+ap}
    ok=False
    for p in base:
        for d in (-1,1):
            r=dict(base); r[p]+=d; th=sum(r[x] for x in hp); ta=sum(r[x] for x in ap)
            if kind.startswith('501'):
                e=exp501(th,ta,len(hp)==1); ok|= (e==act)
            else:
                # cricket: compare marks only (the side check is skipped for this what-if)
                ok|= (expcr(th,ta)==act)
    tot[kind]+=1; fix[kind]+=ok
n501=tot['501 singles']+tot['501 doubles']; f501=fix['501 singles']+fix['501 doubles']
print('A) misses that disappear if one player\'s rating were a point different:')
print(f'   501 legs: {f501} of {n501} misses ({100*f501/n501:.0f}%)   cricket: {fix["cricket"]} of {tot["cricket"]} ({100*fix["cricket"]/tot["cricket"]:.0f}%)')
# ---------- B. weaker side win rates, with skill from each side's season average of the turns thrown
dig=lambda ts: ts if isinstance(ts,int) else 0
pts=defaultdict(lambda:[0,0]); mk=defaultdict(lambda:[0,0])
def cr_marks(s):
    a=0
    for t in str(s or '').split(','):
        m=W.TOK.match(t.strip())
        if not m: continue
        if m.group(2)=='B': a+=int(m.group(3) or 1)*{'S':1,'D':2,None:1}.get(m.group(1),1); continue
        if 15<=int(m.group(2))<=20: a+={'S':1,'D':2,'T':3}.get(m.group(1),1)*int(m.group(3) or 1)
    return a
for m in M:
    for l in m['legs']:
        if l['forfeit']: continue
        for (s,n,ts,cur) in l['turns']:
            if l['st']=='M': mk[n][0]+=cr_marks(ts); mk[n][1]+=1
            else: pts[n][0]+=dig(ts); pts[n][1]+=1
tda={p:v[0]/v[1] for p,v in pts.items() if v[1]}
mpr={p:v[0]/v[1]*3 for p,v in mk.items() if v[1]}     # marks per round of 3 darts = marks per turn * 1 (a turn is one round); keep per-turn marks and also report per round
mpr={p:v[0]/v[1] for p,v in mk.items() if v[1]}
def avg(d,ps): 
    v=[d[p] for p in ps if p in d]; return sum(v)/len(v) if v else None
tally=defaultdict(lambda:[0,0]); bins=defaultdict(lambda:[0,0])
for m in M:
    for l in m['legs']:
        if l['forfeit']: continue
        hp,ap=l['home']['players'],l['away']['players']
        kind='cricket' if l['st']=='M' else ('701' if '701' in l['game'] else '501')
        d=mpr if kind=='cricket' else tda
        a,b=avg(d,hp),avg(d,ap)
        if a is None or b is None or abs(a-b)<1e-9: continue
        weaker='home' if a<b else 'away'; won=l[weaker]['win']; gap=abs(a-b)
        tally[kind][1]+=1; tally[kind][0]+=won
        if kind=='501': k='<4' if gap<4 else '4-9' if gap<9 else '9-14' if gap<14 else '14+'
        elif kind=='cricket': k='<0.2' if gap<0.2 else '0.2-0.4' if gap<0.4 else '0.4-0.7' if gap<0.7 else '0.7+'
        else: continue
        bins[(kind,k)][1]+=1; bins[(kind,k)][0]+=won
print('\nB) share of legs won by the weaker side (by the two sides\' season averages):')
for k in ('cricket','501','701'): a,b=tally[k]; print(f'   {k:8s} {a} of {b} = {100*a/b:.0f}%')
for key in sorted(bins): a,b=bins[key]; print(f'   {key[0]} gap {key[1]:8s} {a:3d} of {b:3d} = {100*a/b:.0f}%')
print('   legs counted:',sum(v[1] for v in tally.values()))
