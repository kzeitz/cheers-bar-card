import sys,re,math; import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from motw_fit import *
from hcp import cricket_marks
from skill_and_gaps import avg
P=lambda *a: print('##',*a)
# ---- team skill v ADA points per week
rowsA=max(stand[18],key=lambda x:(len(x[1]),x[0]))[1]
sk=[];pp=[]
for r in rowsA:
    ps=[norm(r['member1']),norm(r['member2'])]; v=sum(tda[p] for p in ps)/2; sk.append(v); pp.append(int(r['total_pts'])/18)
P(f'team skill v ADA points (legs won) per week: r = {np.corrcoef(sk,pp)[0,1]:.2f} over {len(sk)} teams; Duck Farts {129/18:.1f} a week')
# ---- head starts at large 501 gaps and free marks at mid cricket gaps v Monday's rule
big=[];cr=[]
for m in M:
    w=wk_no[m['date']]; cm=cricket_marks(m)
    for i,l in enumerate(m['legs']):
        if l['forfeit']: continue
        hp,ap=l['home']['players'],l['away']['players']
        if l['st']=='M':
            a,b=avg(mpr,hp),avg(mpr,ap)
            if a is None or b is None: continue
            gap=abs(a-b)
            if 0.4<=gap<0.7:
                lo,hi=min(a,b),max(a,b); side,act=cm.get(i+1,(None,0)); mon=min(7,round(21*(1-lo/hi)))
                cr.append((act,mon))
        elif '701' not in l['game']:
            a,b=avg(tda,hp),avg(tda,ap)
            if a is None or b is None: continue
            gap=abs(a-b)
            if gap>=14:
                lo,hi=min(a,b),max(a,b); act=501-min(l['home']['start'],l['away']['start']); mon=501-max(326,round(501*lo/hi)); big.append((act,mon))
P(f'501 legs with a 3DA gap of 14+: {len(big)}; average head start given {sum(a for a,_ in big)/len(big):.0f}, Monday\'s rule would give {sum(b for _,b in big)/len(big):.0f}')
P(f'cricket legs with a 0.4-0.7 MPR gap: {len(cr)}; average free marks given {sum(a for a,_ in cr)/len(cr):.1f}, Monday\'s rule would give {sum(b for _,b in cr)/len(cr):.1f}')
# ---- how the five parts split by average group (equalizer), and the six-player table
parts=defaultdict(lambda:[[],[],[],[],[],[]])
for r in rows:
    g=grp.get(r['player'])
    if not g: continue
    for i in range(5): parts[g][i].append(r['parts'][i])
    parts[g][5].append(r['score'])
P('average points per 100 turns by season-3DA group (regulars):')
for g in ('lower','middle','higher'): P(' ',g,len(parts[g][0]),'nights',[round(sum(v)/len(v)) for v in parts[g]])
six=['Bleu Patino','Nathan Markham','Larry Shattuck','April Lapthorne','Beth Davis','Kurt Schmelzel']
P('six-player table (Personal, Skill, Big shots, Finishing, Winning, Night score):')
for p in six:
    rr=[r for r in rows if r['player']==p]
    P(' ',p,round(tda[p],1),len(rr),[round(sum(r['parts'][i] for r in rr)/len(rr)) for i in range(5)],round(sum(r['score'] for r in rr)/len(rr)))
# share of the night score from Finishing + Winning
sh=[(r['parts'][3]+r['parts'][4])/r['score'] for r in rows if r['score']>0]
P(f'Finishing + Winning share of the night score: median {100*st.median(sh):.0f}%, range {100*min(sh):.0f}% to {100*max(sh):.0f}% over {len(sh)} nights')
