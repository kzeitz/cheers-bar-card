import sys,re,math; import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from motw_fit import *
from hcp import SR
P=lambda *a: print('@@',*a)
# darts-based season averages (the exact 3DA: points per dart x 3), and marks per round
tp=defaultdict(lambda:[0,0]); mk=defaultdict(lambda:[0,0])
cum={}   # through each week
for d in weeks:
    for (dd,p),x in night.items():
        if dd==d: tp[p][0]+=x['pts']; tp[p][1]+=x['darts']; mk[p][0]+=x['cm']; mk[p][1]+=x['ct']
    cum[wk_no[d]]={p:(3*tp[p][0]/tp[p][1] if tp[p][1] else None, mk[p][0]/mk[p][1] if mk[p][1] else None, tp[p][1]) for p in tp}
fin=cum[18]
P('season 3DA (exact, darts-based) for a few players:',{p:round(fin[p][0],1) for p in ('Bleu Patino','Nathan Markham','Larry Shattuck','Ryan Quist','Karlton Zeitz','Beth Davis')})
def rating_after(p,w):
    if p in SR and w in SR[p]: return SR[p][w], 'standings'
    if (w+1) in weekly and p in weekly[w+1]: return weekly[w+1][p][0], 'next week list'
    return None,None
data=[]
for w in range(5,19):
    for p in REG:
        r,src=rating_after(p,w); c=cum[w].get(p)
        if r is None or not c or c[0] is None or c[1] is None or c[2]<200: continue
        data.append((w,p,r,c[0],c[1]))
def stats(rows,label):
    ex=w1=w2=0
    for w,p,r,t,m in rows:
        a=round(t/4+1.75*m+1.25); d=abs(a-r); ex+=d==0; w1+=d<=1; w2+=d<=2
    n=len(rows); P(f'{label}: {n} player-weeks, {len({p for _,p,*_ in rows})} players | ALPR exactly the ADA rating {100*ex/n:.0f}%, within 1 {100*w1/n:.0f}%, within 2 {100*w2/n:.0f}%')
stats([x for x in data if x[0]<=17],'weeks 5-17'); stats(data,'weeks 5-18')
A=np.array([[t,m,1.0] for _,_,_,t,m in data]); y=np.array([r for _,_,r,_,_ in data]); b=np.linalg.lstsq(A,y,rcond=None)[0]
P('least squares on weeks 5-18: rating = %.3f x 3DA + %.2f x MPR + %.2f'%tuple(b))
ex=sum(1 for _,_,r,t,m in data if round(b[0]*t+b[1]*m+b[2])==r); w1=sum(1 for _,_,r,t,m in data if abs(round(b[0]*t+b[1]*m+b[2])-r)<=1)
P(f'   the fitted version: exactly {100*ex/len(data):.0f}%, within 1 {100*w1/len(data):.0f}%')
# bias at the top and bottom
hi=[(round(t/4+1.75*m+1.25),r) for _,_,r,t,m in data if r>=20]; lo=[(round(t/4+1.75*m+1.25),r) for _,_,r,t,m in data if r<=12]
P(f'   ADA rating 20+: ALPR averages {st.mean(a for a,_ in hi):.1f} where the ADA says {st.mean(r for _,r in hi):.1f} ({len(hi)} weeks); ADA 12 or less: ALPR {st.mean(a for a,_ in lo):.1f} v {st.mean(r for _,r in lo):.1f} ({len(lo)} weeks)')
# stickiness of the ADA ratings: consecutive standings
same=within=n=0
for p,d in SR.items():
    for w,v in d.items():
        if (w-1) in d and p in REG: n+=1; same+= v==d[w-1]; within+= abs(v-d[w-1])<=1
P(f'ADA rating v the week before (consecutive printed standings): unchanged {100*same/n:.0f}%, within 1 {100*within/n:.0f}% ({n} player-weeks)')
