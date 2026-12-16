"""Which rating counts on the night? Tests the ratings printed after the previous week against the same week's,
the weekly list's "Avg PPDA" against the standings, the round-up of odd doubles totals, and one fixed rating per player."""
import sys
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from hcp import *
P=lambda *a: print('%%',*a)
# A) rating printed for that week on the weekly list, B) the standings rating after the previous week (singles only)
def run(fn):
    res=defaultdict(lambda:[0,0])
    for m in M:
        w=wk_no[m['date']]
        for l in m['legs']:
            if l['forfeit'] or l['st']=='M' or '701' in l['game'] or len(l['home']['players'])!=1: continue
            hp,ap=l['home']['players'][0],l['away']['players'][0]
            a,b=fn(hp,w),fn(ap,w)
            if a is None or b is None: continue
            lo,hi=min(a,b),max(a,b); exp=501 if lo==hi else max(201,hu(501*Fraction(int(lo),int(hi))))
            res[w][1]+=1; res[w][0]+= exp==min(l['home']['start'],l['away']['start'])
    return res
RA=run(lambda p,w: weekly.get(w,{}).get(p,(None,))[0]); RB=run(lambda p,w: SR.get(p,{}).get(w-1))
common=[w for w in sorted(RB) if w in RA]
a=sum(RA[w][0] for w in common); an=sum(RA[w][1] for w in common); b=sum(RB[w][0] for w in common); bn=sum(RB[w][1] for w in common)
P(f'singles, weeks where both are available: A) weekly list {a} of {an} ({100*a/an:.0f}%)  B) standings after the previous week {b} of {bn} ({100*b/bn:.0f}%)')
def exact(shift,doubles,roundup=True,fixed=None):
    ok=n=0
    for m in M:
        w=wk_no[m['date']]
        for l in m['legs']:
            if l['forfeit'] or l['st']=='M' or '701' in l['game']: continue
            hp,ap=l['home']['players'],l['away']['players']
            if (len(hp)==1)==doubles: continue
            rs=[(SR.get(p,{}).get(fixed) if fixed else SR.get(p,{}).get(w+shift)) for p in hp+ap]
            if None in rs: continue
            th=sum(rs[:len(hp)]); ta=sum(rs[len(hp):])
            if doubles and roundup: th,ta=even_up(th),even_up(ta)
            lo,hi=min(th,ta),max(th,ta); e=501 if lo==hi else max(201,hu(501*Fraction(int(lo),int(hi))))
            n+=1; ok+= e==min(l['home']['start'],l['away']['start'])
    return ok,n
for label,shift in (('ratings printed after the previous week',-1),('ratings printed after the same week',0)):
    a,b=exact(shift,False); c,d=exact(shift,True)
    P(f'{label}: singles {a} of {b} ({100*a/b:.0f}%), doubles {c} of {d} ({100*c/d:.0f}%)')
c,d=exact(-1,True,roundup=False); P(f'doubles with the raw (not rounded up) totals: {c} of {d} ({100*c/d:.0f}%)')
a,b=exact(0,False,fixed=18); P(f'one fixed (final) rating per player: {a} of {b} singles legs ({100*a/b:.0f}%)')
