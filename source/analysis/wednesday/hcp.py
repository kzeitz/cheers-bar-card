import sys,re,math; import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from ada import *
from load import *
from fractions import Fraction
from collections import defaultdict, Counter
hu=lambda x: math.floor(Fraction(x)+Fraction(1,2))
# --- rating in effect for each league week
def stand_by_week():
    out={}
    for w,lst in stand.items():
        pr,rows=max(lst,key=lambda x:(len(x[1]),x[0]))
        for r in rows:
            for k in ('1','2'):
                n=r.get('member'+k,'').strip()
                if n and r.get('ppda'+k,'').strip(): out.setdefault(norm(n),{})[w]=float(r['ppda'+k])
    return out
SR=stand_by_week()
def rating(p,w):
    # best source first: the rating on the standings printed after the previous week
    if p in SR and (w-1) in SR[p]: return SR[p][w-1]
    if w in weekly and p in weekly[w]: return weekly[w][p][0]          # else the rating printed for that week on the weekly list
    for v in range(w-2,-1,-1):                                            # else the latest earlier standings rating
        if p in SR and v in SR[p]: return SR[p][v]
    for v in range(w-1,0,-1):
        if v in weekly and p in weekly[v]: return weekly[v][p][0]
    return None
def source(p,w):
    if p in SR and (w-1) in SR[p]: return 'standings'
    if w in weekly and p in weekly[w]: return 'weekly'
    return 'earlier'
def cricket_marks(m):
    out={}
    for n in m['notes']:
        k=re.match(r'Leg (\d+)\.(\d+): (Home|Away) handicap: (\d+)M',n)
        if k: out[int(k.group(2))]=(k.group(3).lower(),int(k.group(4)))
    return out
def team(ps,w):
    r=[rating(p,w) for p in ps]
    return None if None in r else sum(r)
def even_up(t): return t+(t%2)
def check(weeks_upto=18, first_week=1, verbose=False):
    res=defaultdict(lambda:[0,0]); miss=[]
    for m in M:
        w=wk_no[m['date']]
        if not(first_week<=w<=weeks_upto): continue
        cm=cricket_marks(m)
        for i,l in enumerate(m['legs']):
            if l['forfeit'] or '701' in l['game']: continue
            hp,ap=l['home']['players'],l['away']['players']
            if l['st']=='M':
                kind='cricket'
                th,ta=team(hp,w),team(ap,w)
                if th is None or ta is None: continue
                th,ta=even_up(th),even_up(ta); lo,hi=min(th,ta),max(th,ta)
                exp=0 if lo==hi else hu(21*(1-Fraction(int(lo),int(hi))))
                side,act=cm.get(i+1,(None,0))
                lowside='home' if th<ta else 'away' if ta<th else None
                ok=(exp==act) and (exp==0 or lowside==side)
            else:
                single=len(hp)==1
                kind='501 singles' if single else '501 doubles'
                th,ta=team(hp,w),team(ap,w)
                if th is None or ta is None: continue
                if not single: th,ta=even_up(th),even_up(ta)
                lo,hi=min(th,ta),max(th,ta)
                exp=501 if lo==hi else max(201,hu(501*Fraction(int(lo),int(hi))))
                act=min(l['home']['start'],l['away']['start'])
                ok=(exp==act)
            res[kind][1]+=1; res[kind][0]+=ok
            if not ok: miss.append((w,kind,hp,ap,exp,act))
    return res,miss
if __name__=='__main__':
    for label,upto in (('weeks 1-17',17),('weeks 1-18 (the full season)',18)):
        res,miss=check(upto)
        print(label); 
        for k in ('501 singles','501 doubles','cricket'):
            a,b=res[k]; print(f'   {k:12s} {a:3d} of {b:3d} legs reproduced exactly ({100*a/b:.0f}%)')
        a=sum(v[0] for v in res.values()); b=sum(v[1] for v in res.values()); print(f'   all three    {a} of {b} ({100*a/b:.0f}%)')
