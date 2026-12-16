import sys,re,math; import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from winners_and_agreement import *
from hcp import rating, SR, weekly as WK
from skill_and_gaps import cr_marks
import numpy as np
from ada import stand
P=lambda *a: print('>>',*a)
# ---------- per player-night facts from the turns
night=defaultdict(lambda: dict(pts=0,darts=0,legs=0,won=0,n180=0,n9=0,cm=0,ct=0))
for m in M:
    d=m['date']
    for l in m['legs']:
        if l['forfeit'] or not l['turns']: continue
        for s in ('home','away'):
            for p in l[s]['players']: night[(d,p)]['legs']+=1; night[(d,p)]['won']+=l[s]['win']
        T=l['turns']; wside='h' if l['home']['win'] else 'a'
        for i,(s,n,ts,cur) in enumerate(T):
            x=night[(d,n)]
            if l['st']=='M':
                k=cr_marks(ts); x['cm']+=k; x['ct']+=1; x['n9']+= 1 if k>=9 else 0
            else:
                sc=ts if isinstance(ts,int) else 0; dr=3
                if i==len(T)-1 and s==wside and l['darts']: dr=l['darts']-3*(sum(1 for t in T if t[0]==s)-1)
                x['pts']+=sc; x['darts']+=dr; x['n180']+= 1 if sc==180 else 0
# ---------- ADA MOTW points per player-week
pts_w=defaultdict(dict)
for w in range(1,19):
    if w==1: pts_w[1]={p:v for p,v in summary[1].items()}
    else: pts_w[w]={p:v[1] for p,v in weekly[w].items()}
# ---------- fit: MOTW points ~ features
X=[];Y=[];info=[]
for d in weeks:
    w=wk_no[d]
    for p,y in pts_w[w].items():
        x=night.get((d,p)); 
        if not x or x['legs']<8 or x['darts']==0: continue
        r=rating(p,w)
        if r is None: continue
        X.append([x['pts']/x['darts'], r, x['won']/x['legs'], x['n180']+x['n9'], 1.0]); Y.append(y); info.append((w,p))
X=np.array(X);Y=np.array(Y)
def fit(cols):
    A=X[:,cols]; beta,res,rk,sv=np.linalg.lstsq(A,Y,rcond=None); pred=A@beta; ss=((Y-pred)**2).sum(); r2=1-ss/((Y-Y.mean())**2).sum(); return beta,r2,math.sqrt(ss/(len(Y)-len(cols)))
for upto,lab in ((17,'weeks 1-17'),(18,'weeks 1-18')):
    msk=np.array([w<=upto for w,_ in info]); Xs,Ys=X[msk],Y[msk]
    def fitm(cols):
        A=Xs[:,cols]; b=np.linalg.lstsq(A,Ys,rcond=None)[0]; pr=A@b; ss=((Ys-pr)**2).sum(); return b,1-ss/((Ys-Ys.mean())**2).sum(),math.sqrt(ss/(len(Ys)-len(cols)))
    b1,r1,_=fitm([0,4]); b2,r2,sd=fitm([0,1,2,3,4])
    P(f'MOTW fit {lab}: {msk.sum()} player-weeks | 01 points per dart alone: R2 {r1:.2f}, {b1[0]:.1f} points per 1.00 of PPD | with rating, win share, big-shot count: R2 {r2:.2f}, PPD {b2[0]:.1f}, rating {b2[1]:.2f} per point, win share (0 to 100%) {b2[2]:.1f}, each 180 or 9-mark turn {b2[3]:.1f}, error +/-{sd:.0f}')
# ---------- MOTW average by rating group (rating in effect that week)
grpc=defaultdict(list)
for (w,p),y in zip(info,Y):
    r=rating(p,w); g='17+' if r>=17 else '14-16' if r>=14 else '13 or less'; grpc[g].append(y)
P('weekly MOTW points by rating group:',{g:(round(sum(v)/len(v)),len(v)) for g,v in grpc.items()})
# ---------- every ADA weekly winner's rating
wr=[]
for w in range(1,19):
    p=ada_win[w]; wr.append((w,p,rating(p,w)))
P('ADA weekly winners rated 16+ in every week:',all(r is not None and r>=16 for _,_,r in wr),'| lowest winner rating',min(r for _,_,r in wr if r))
# ---------- team standings vs skill
tm=defaultdict(lambda:[0,0]); appear=defaultdict(Counter)
for m in M:
    tm[m['home']][0]+=m['home_legs']; tm[m['home']][1]+=1; tm[m['away']][0]+=m['away_legs']; tm[m['away']][1]+=1
    for l in m['legs']:
        if l['forfeit']: continue
        for side,t in (('home',m['home']),('away',m['away'])):
            for p in l[side]['players']: appear[t][p]+=1
sk=[];lg=[];rowsT=[]
for t,(l,n) in tm.items():
    ps=[p for p,c in appear[t].most_common(2)]
    v=sum(tda[p] for p in ps)/2; sk.append(v); lg.append(l/n); rowsT.append((round(l/n,2),t,ps,round(v,1),l,n))
r=np.corrcoef(sk,lg)[0,1]; P(f'team skill (average of the two partners\' season 3DA) v legs won per match: r = {r:.2f} over {len(sk)} teams')
for x in sorted(rowsT,reverse=True): P('  ',x)

# ---------- does the night's cricket (marks per round) add anything once 01 scoring is known?
X2=[];Y2=[]
for d in weeks:
    w=wk_no[d]
    for p,y in pts_w[w].items():
        x=night.get((d,p))
        if not x or x['legs']<8 or x['darts']==0 or x['ct']==0: continue
        r=rating(p,w)
        if r is None: continue
        X2.append([x['pts']/x['darts'], x['cm']/x['ct'], r, x['won']/x['legs'], x['n180']+x['n9'], 1.0]); Y2.append(y)
X2=np.array(X2);Y2=np.array(Y2)
def fit2(cols):
    A=X2[:,cols]; b=np.linalg.lstsq(A,Y2,rcond=None)[0]; pr=A@b; return b,1-((Y2-pr)**2).sum()/((Y2-Y2.mean())**2).sum()
b0,r0=fit2([0,2,3,4,5]); b1,r1=fit2([0,1,2,3,4,5])
P(f'{len(Y2)} player-weeks | without cricket: R2 {r0:.3f} | with the night\'s marks per round: R2 {r1:.3f}, {b1[1]:.1f} points per 1.00 of MPR vs {b1[0]:.1f} per 1.00 of 01 PPD')
