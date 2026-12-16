import sys; import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from load import *
import csv, io, math
from collections import defaultdict
rows=W.score_nights(M,[],{})
REG=set()
t=open(os.path.join(HERE,'..','..','data','ada_reports','slice_7.md'),encoding='utf-8').read(); blk=re.findall(r'```\n(.*?)```',t,re.S)
for r in csv.DictReader(io.StringIO(blk[0])):
    REG.add(norm(r['member1'])); REG.add(norm(r['member2']))
def mvp(upto=None):
    by=defaultdict(list)
    for r in rows:
        if upto and wk_no[r['date']]>upto: continue
        by[r['player']].append(r['score'])
    n_nights=upto or len(weeks); need=math.ceil(n_nights*0.5)
    out=[]
    for p,v in by.items():
        if p not in REG: continue
        sc=sorted(v,reverse=True)[:10]
        out.append((p,len(v),round(sum(sc)/len(sc)),len(v)>=need))
    return sorted([o for o in out if o[3]],key=lambda o:-o[2])
if __name__=='__main__':
    print('week | night | winner | score | best turn')
    for d in weeks:
        top=max([r for r in rows if r['date']==d],key=lambda r:r['score'])
        print(f'{wk_no[d]:2d} {d} {top["player"]:20s} {top["team"]:22s} {top["score"]} | {top["best"]}')
    print('\nMVP after 17 weeks (to compare with the published table):'); [print(' ',i+1,o[0],o[1],o[2]) for i,o in enumerate(mvp(17)[:10])]
    print('\nFINAL MVP after 18 weeks:'); [print(' ',i+1,o[0],o[1],o[2]) for i,o in enumerate(mvp(18)[:12])]
