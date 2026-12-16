import json, os, sys, datetime as dt, re, glob
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','weekly'))
import weekly_update as W
def wed_of(d):
    x=dt.date.fromisoformat(d); return (x-dt.timedelta(days=x.weekday())+dt.timedelta(days=2)).isoformat()   # the Wednesday of that Mon-Sun week
ALIAS={'Billy Guerrero':'William Guerrero','Joeseph Chavez':'Joseph Chavez','Larry Shattuck Jr.':'Larry Shattuck','Matt Jackson':'Matthew Jackson','Phil Casias':'Philip Casias','Tim Dalla':'Timothy Dalla'}
def norm(n):
    n=' '.join(n.strip().split()).title(); return ALIAS.get(n,n)
M=[]
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'matches','*.json'))):
    m=json.load(open(f,encoding='utf-8'))
    m['played']=m['date']; m['date']=wed_of(m['date'])        # count a makeup in the week it was played
    m['league_match_id']=m['mid']; m['round']=0
    for leg in m['legs']:
        for s in ('home','away'): leg[s]['players']=[norm(p) for p in leg[s]['players']]
        for t in leg['turns']: t[1]=norm(t[1])
    M.append(m)
weeks=sorted({m['date'] for m in M}); wk_no={d:i+1 for i,d in enumerate(weeks)}
if __name__=='__main__':
    print('matches',len(M),'| league weeks',len(weeks),'| first',weeks[0],'last',weeks[-1])
    from collections import Counter
    print('matches per week:',[sum(1 for m in M if m['date']==d) for d in weeks])
    print('makeups (played on a day other than the Wednesday):',sorted({(m['played'],wk_no[m['date']]) for m in M if m['played']!=m['date']}))
    c=Counter()
    for m in M:
        for l in m['legs']:
            if l['forfeit']: c['forfeit']+=1; continue
            c['cricket' if l['st']=='M' else ('701' if '701' in l['game'] else '501')]+=1
    print('legs:',dict(c),'| total',sum(c.values()))
    names={t[1] for m in M for l in m['legs'] for t in l['turns']}; print('players with turns:',len(names))
