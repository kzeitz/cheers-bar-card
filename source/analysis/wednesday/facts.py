import sys,re,math,json; import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from alpr_fit import *     # brings night, cum, rows, REG, mvp, summary, weekly, rating, SR, tda, mpr ...
from hcp import check, hu, even_up, Fraction
def exp501(th,ta,single):
    if not single: th,ta=even_up(th),even_up(ta)
    lo,hi=min(th,ta),max(th,ta); return 501 if lo==hi else max(201,hu(501*Fraction(int(lo),int(hi))))
def expcr(th,ta):
    th,ta=even_up(th),even_up(ta); lo,hi=min(th,ta),max(th,ta); return 0 if lo==hi else hu(21*(1-Fraction(int(lo),int(hi))))
F={}
# a) misses that vanish with a one-point rating change (current rating source)
res,miss=check(18); fix=Counter(); tot=Counter()
for w,kind,hp,ap,exp,act in miss:
    base={p:rating(p,w) for p in hp+ap}; ok=False
    for p in base:
        for d in (-1,1):
            r=dict(base); r[p]+=d; th=sum(r[x] for x in hp); ta=sum(r[x] for x in ap)
            ok|= (exp501(th,ta,len(hp)==1)==act) if kind.startswith('501') else (expcr(th,ta)==act)
    tot[kind]+=1; fix[kind]+=ok
n501=tot['501 singles']+tot['501 doubles']; f501=fix['501 singles']+fix['501 doubles']
F['pm1']={'501':[f501,n501],'cricket':[fix['cricket'],tot['cricket']]}
F['repro']={k:res[k] for k in res}
# b) weaker side by gap, with the document's bins
from skill_and_gaps import tda as T1, mpr as M1, avg as A1
bins=defaultdict(lambda:[0,0]); tally=defaultdict(lambda:[0,0])
for m in M:
    for l in m['legs']:
        if l['forfeit']: continue
        hp,ap=l['home']['players'],l['away']['players']
        kind='cricket' if l['st']=='M' else ('701' if '701' in l['game'] else '501')
        d=M1 if kind=='cricket' else T1
        a,b=A1(d,hp),A1(d,ap)
        if a is None or b is None or abs(a-b)<1e-9: continue
        weaker='home' if a<b else 'away'; won=l[weaker]['win']; gap=abs(a-b)
        tally[kind][1]+=1; tally[kind][0]+=won
        if kind=='501': k='under 4' if gap<4 else '4-8' if gap<8 else '8-14' if gap<14 else '14+'
        elif kind=='cricket': k='under 0.2' if gap<0.2 else '0.2-0.4' if gap<0.4 else '0.4-0.7' if gap<0.7 else '0.7+'
        else: continue
        bins[(kind,k)][1]+=1; bins[(kind,k)][0]+=won
F['bins']={f'{k[0]}|{k[1]}':v for k,v in bins.items()}; F['tally']=dict(tally)
# c/e) weekly table
best_short=lambda s: re.sub(r' \(.*\)$','',s)
tbl=[]
for d in weeks:
    w=wk_no[d]; rr=sorted([r for r in rows if r['date']==d],key=lambda r:-r['score'])
    tbl.append(dict(w=w,date=d,player=rr[0]['player'],team=rr[0]['team'],score=rr[0]['score'],best=best_short(rr[0]['best']),ada=ada_win[w],top5=[(r['player'],r['score']) for r in rr[:5]]))
F['weekly']=tbl
# d) MVP final with unrounded values
def mvp_exact(upto):
    by=defaultdict(list)
    for r in rows:
        if wk_no[r['date']]<=upto and r['player'] in REG: by[r['player']].append(r['score'])
    need=math.ceil(upto*0.5); out=[(p,len(v),sum(sorted(v,reverse=True)[:10])/min(10,len(v))) for p,v in by.items() if len(v)>=need]
    return sorted(out,key=lambda x:-x[2])
adarank={p:i+1 for i,(p,v) in enumerate(sorted(summary[18].items(),key=lambda kv:-kv[1]))}
F['mvp']=[(i+1,p,n,round(fin[p][0],1),round(v),adarank.get(p),team_of.get(p)) for i,(p,n,v) in enumerate(mvp_exact(18)[:12])]
F['mvp_all']=[(i+1,p,n,round(v,1)) for i,(p,n,v) in enumerate(mvp_exact(18))]
F['april']=round(fin['April Lapthorne'][0],1) if 'April Lapthorne' in fin else None
F['six']={p:round(fin[p][0],1) for p in ['Bleu Patino','Nathan Markham','Larry Shattuck','April Lapthorne','Beth Davis','Kurt Schmelzel'] if p in fin}
json.dump(F,open(os.path.join(HERE,'facts.json'),'w'),indent=1,default=str)
print('@@ one-point what-if:',F['pm1'],'| reproduced:',{k:v for k,v in F['repro'].items()})
print('@@ bins:',{k:f'{v[0]}/{v[1]}' for k,v in F['bins'].items()}); print('@@ tally:',F['tally'])
for t in tbl[-3:]: print('@@',t)
print('@@ MVP:',F['mvp']); print('@@ 3DA six:',F['six'],'April',F['april'])
