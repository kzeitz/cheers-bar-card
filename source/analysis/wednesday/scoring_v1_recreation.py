import sys,re,math; import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from winners_and_agreement import *
from skill_and_gaps import cr_marks
from collections import defaultdict, Counter
# ----- Scoring v1 re-created from its written definition (per 80 turns, own average, (league/own)^0.65, closing turns doubled)
own=tda; ownm=mpr
LG3=sum(v for v in tda.values())/len(tda); 
# league averages across all turns thrown
tp=sum(v[0] for v in W.defaultdict(lambda:[0,0]).values()) if False else None
pts_tot=[0,0]; mk_tot=[0,0]
for m in M:
    for l in m['legs']:
        if l['forfeit']: continue
        for (s,n,ts,cur) in l['turns']:
            if l['st']=='M': mk_tot[0]+=cr_marks(ts); mk_tot[1]+=1
            else: pts_tot[0]+=ts if isinstance(ts,int) else 0; pts_tot[1]+=1
LG=pts_tot[0]/pts_tot[1]; LM=mk_tot[0]/mk_tot[1]
print(f'league averages from every turn: 3DA {LG:.1f}, marks per round {LM:.2f}')
def v1_rows():
    by=defaultdict(lambda:[0.0,0])
    for m in M:
        d=m['date']
        for l in m['legs']:
            if l['forfeit'] or not l['turns']: continue
            side_of={'h':l['home'],'a':l['away']}; last=len(l['turns'])-1
            for i,(s,n,ts,cur) in enumerate(l['turns']):
                if l['st']=='M':
                    mk=cr_marks(ts); a=ownm.get(n); 
                    if not a: continue
                    close=(i==last and side_of[s]['win']); above=max(0.0,mk-a)*19; wgt=(LM/a)**0.65
                else:
                    sc=ts if isinstance(ts,int) else 0; a=own.get(n)
                    if not a: continue
                    close=(cur==0 and sc>0); above=max(0.0,sc-a); wgt=(LG/a)**0.65
                p=above*wgt*(2 if (close and above>0) else 1)
                by[(d,n)][0]+=p; by[(d,n)][1]+=1
    return {k:(v[0]/v[1]*80,v[1]) for k,v in by.items()}
V1=v1_rows()
def standings(score_of, upto=18):
    per=defaultdict(list)
    for (d,p),sc in score_of.items():
        if wk_no[d]<=upto and p in REG: per[p].append(sc)
    need=math.ceil(upto*0.5); out=[]
    for p,v in per.items():
        if len(v)>=need: out.append((p,sum(sorted(v,reverse=True)[:10])/min(10,len(v))))
    return sorted(out,key=lambda x:-x[1])
sc={'v1':{k:v[0] for k,v in V1.items()},
    'percentile only':{(r['date'],r['player']):r['raw'][0]/r['turns']*100 for r in rows},
    'v2':{(r['date'],r['player']):r['score'] for r in rows}}
adarank={p:i+1 for i,(p,v) in enumerate(sorted(summary[18].items(),key=lambda kv:-kv[1]))}
top3=sorted(REG,key=lambda p:-tda[p])[:3]
print('\nthree highest averages:',[(p,round(tda[p],1)) for p in top3])
for up in (17,18):
    print(f'\n=== weeks 1-{up}')
    for name,s in sc.items():
        c=Counter(); who=[]
        for d in weeks[:up]:
            cand=[(v,p) for (dd,p),v in s.items() if dd==d]; v,p=max(cand); c[grp.get(p,'sub')]+=1; who.append(p)
        st_=standings(s,up); rk={p:i+1 for i,(p,_) in enumerate(st_)}
        sp=spearman([v for p,v in st_ if p in summary[up]],[summary[up][p] for p,v in st_ if p in summary[up]])
        print(f'{name:16s} winners lower/middle/higher {c["lower"]}/{c["middle"]}/{c["higher"]} (sub {c["sub"]}), {len(set(who))} different | top-3-average players rank {[rk.get(p) for p in top3]} | agreement with ADA {sp:.2f}')
