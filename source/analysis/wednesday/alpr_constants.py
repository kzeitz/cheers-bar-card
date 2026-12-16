"""ALPR: how the constant (1.25, 1 or 0.75) changes the match with the ADA's ratings, what the head starts built
from ALPR look like, how 3DA and MPR relate, and which Monday players' displayed ALPR changed when the card's
constant went from 1.25 to 1 (v0.12.5)."""
import sys, io, contextlib, json
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
with contextlib.redirect_stdout(io.StringIO()):
    from alpr_fit import *
P=lambda *a: print('@@',*a)
from fractions import Fraction
hu=lambda x: math.floor(Fraction(x)+Fraction(1,2))
for c in (1.25,1.0):
    f=lambda t,m: round(t/4+1.75*m+c)
    n=len(data); d=[abs(f(t,m)-r) for w,p,r,t,m in data]
    hi=[(f(t,m),r) for w,p,r,t,m in data if r>=20]; lo=[(f(t,m),r) for w,p,r,t,m in data if r<=12]
    P(f'constant {c}: n={n} exact {100*sum(1 for x in d if x==0)/n:.0f}% within1 {100*sum(1 for x in d if x<=1)/n:.0f}% within2 {100*sum(1 for x in d if x<=2)/n:.0f}% | mean error (ALPR-ADA) {st.mean(f(t,m)-r for w,p,r,t,m in data):+.2f} | rating 20+: ALPR {st.mean(a for a,_ in hi):.1f} v ADA {st.mean(r for _,r in hi):.1f} ({len(hi)}) | rating <=12: ALPR {st.mean(a for a,_ in lo):.1f} v ADA {st.mean(r for _,r in lo):.1f} ({len(lo)})')
    d17=[abs(f(t,m)-r) for w,p,r,t,m in data if w<=17]; P(f'   weeks 5-17 only: exact {100*sum(1 for x in d17 if x==0)/len(d17):.0f}% within1 {100*sum(1 for x in d17 if x<=1)/len(d17):.0f}% ({len(d17)})')
for c in (0.5,0.75,1.0,1.25,1.5):
    f=lambda t,m,c=c: round(t/4+1.75*m+c); n=len(data)
    P(f'constant {c}: exact {100*sum(1 for w,p,r,t,m in data if f(t,m)==r)/n:.0f}% within1 {100*sum(1 for w,p,r,t,m in data if abs(f(t,m)-r)<=1)/n:.0f}%')
def alpr_of(p,w,c):
    cc=cum[w-1].get(p) if (w-1) in cum else None
    if not cc or cc[0] is None or cc[1] is None or cc[2]<150: return None
    return round(cc[0]/4+1.75*cc[1]+c)
def start(a,b):
    lo,hi=min(a,b),max(a,b); return 501 if lo==hi else hu(501*Fraction(int(lo),int(hi)))
for c in (1.25,1.0):
    res=[]
    for m in M:
        w=wk_no[m['date']]
        if w<6: continue
        for l in m['legs']:
            if l['forfeit'] or l['st']=='M' or '701' in l['game'] or len(l['home']['players'])!=1: continue
            a,b=alpr_of(l['home']['players'][0],w,c),alpr_of(l['away']['players'][0],w,c)
            if a and b: res.append(abs(start(a,b)-min(l['home']['start'],l['away']['start'])))
    n=len(res); P(f'constant {c}: head starts built from ALPR, {n} singles legs from week 6: exact {100*sum(1 for d in res if d==0)/n:.0f}%, median miss {st.median(res):.0f}, within 25 points {100*sum(1 for d in res if d<=25)/n:.0f}%')
res=[]
for m in M:
    w=wk_no[m['date']]
    if w<6: continue
    for l in m['legs']:
        if l['forfeit'] or l['st']=='M' or '701' in l['game'] or len(l['home']['players'])!=1: continue
        h,a=l['home']['players'][0],l['away']['players'][0]
        x,y=alpr_of(h,w,1.0),alpr_of(a,w,1.0); rh,ra=SR.get(h,{}).get(w-1),SR.get(a,{}).get(w-1)
        if x and y and rh and ra: res.append((abs(start(x,y)-min(l['home']['start'],l['away']['start'])),abs(start(rh,ra)-min(l['home']['start'],l['away']['start']))))
n2=len(res); P(f'legs where the ADA\'s printed ratings are also available: {n2} | ALPR exact {100*sum(1 for d,_ in res if d==0)/n2:.0f}% | the ADA\'s printed ratings exact {100*sum(1 for _,d in res if d==0)/n2:.0f}%')
def ls(rows_,cols,label):
    A=np.array([[*(r[c] for c in cols),1.0] for r in rows_]); y=np.array([r[2] for r in rows_]); b=np.linalg.lstsq(A,y,rcond=None)[0]; res_=y-A@b
    P(f'{label:38s} coefficients {np.round(b,3)}  rms error {math.sqrt((res_**2).mean()):.2f}')
ls(data,[3],'3DA alone (all weeks)'); ls(data,[3,4],'3DA and MPR (all weeks)')
fr=[x for x in data if x[0]==18]; ls(fr,[3],'3DA alone (final week)'); ls(fr,[3,4],'3DA and MPR (final week)')
t=np.array([x[3] for x in data]); m_=np.array([x[4] for x in data]); r_=np.array([x[2] for x in data])
P('correlations: rating-3DA %.2f, rating-MPR %.2f, 3DA-MPR %.2f'%(np.corrcoef(r_,t)[0,1],np.corrcoef(r_,m_)[0,1],np.corrcoef(t,m_)[0,1]))
for p in ('Bleu Patino','Karlton Zeitz'):
    tt,mm,_=cum[18][p]; P(p,round(tt,1),round(mm,2),'old constant',round(tt/4+1.75*mm+1.25,2),'new constant',round(tt/4+1.75*mm+1.0,2))
# Monday: whose displayed ALPR changed (needs the card data in the repo)
D=json.load(open(os.path.join(HERE,'..','..','card','data.json'),encoding='utf-8'))
s=max(D['snapshots'],key=lambda x:x['through']); ch=[]; n=0
for k,v in s['players'].items():
    if v[0] and v[3]:
        t3=v[1]/v[0]*3; mp=v[4]/v[3]*3; a=round(t3/4+1.75*mp+1.25); b=round(t3/4+1.75*mp+1.0); n+=1
        if a!=b: ch.append((D['full'].get(k,k),round(t3,2),round(mp,2),a,b))
P(f'Monday players (stats through {s["through"]}) whose displayed ALPR changes with the constant at 1 instead of 1.25:',len(ch),'of',n)
for x in sorted(ch): P('  ',x)
