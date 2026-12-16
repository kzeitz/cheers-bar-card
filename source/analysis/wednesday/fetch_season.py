import json, os, re, sys, time, urllib.request
HERE=os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(HERE,'matches'),exist_ok=True)
UA={'User-Agent':'CheersBarCard season analysis (github.com/kzeitz/cheers-bar-card)'}
def get(url):
    last=None
    for i in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=45).read().decode('utf-8')
        except Exception as e: last=e; time.sleep(3*(i+1))
    raise RuntimeError(f'{url}: {last}')
def props(url):
    s=get(url); m=re.search(r'<script data-page="app" type="application/json">(.*?)</script>',s,re.S)
    if not m: raise RuntimeError('format '+url)
    return json.loads(m.group(1))['props']
def is_ph(x): return x.get('turn_score') is None and x.get('color') is None and x.get('current_score') is None
def compact(mid,date,hs,as_):
    M=props(f'https://recap.dartconnect.com/matches/{mid}'); time.sleep(0.4)
    G=props(f'https://recap.dartconnect.com/games/{mid}'); time.sleep(0.4)
    meta=[x for st in M['segments'][''] for x in st]; legs=[x for st in G['segments'][''] for x in st]
    if len(meta)!=len(legs): raise RuntimeError('leg mismatch '+mid)
    out=[]
    for lm,lg in zip(meta,legs):
        T=[]
        for t in lg['turns']:
            order=('away','home') if (t.get('away') or {}).get('is_starting_opponent') else ('home','away')
            for k in order:
                x=t.get(k)
                if x and x.get('name') and not is_ph(x): T.append([k[0],x['name'].strip(),x['turn_score'],x['current_score']])
        side=lambda s:{'players':[p['player_label'].strip() for p in s['players']],'start':s.get('starting_points'),'hcp':bool(s.get('is_handicap')),'win':bool(s.get('win'))}
        out.append({'n':lm.get('set_number'),'game':lm['game_name'],'st':lg['score_type'],'forfeit':bool(lm.get('is_forfeit')),'darts':lm.get('darts_thrown'),'home':side(lm['home']),'away':side(lm['away']),'turns':T})
    mi=M['matchInfo']
    return {'mid':mid,'date':date,'home':mi['home_label'].strip(),'away':mi['away_label'].strip(),'home_legs':hs,'away_legs':as_,'notes':(mi.get('notes') or {}).get('games',[]),'legs':out}
pr=props('https://tv.dartconnect.com/league/ada/matches/24394')
todo=[]
for div in pr['scheduledMatches']['reg'].values():
    for date,ms in div.items():
        for s in ms:
            mid=(s.get('dw_match') or {}).get('match_id')
            if mid: todo.append((date,mid,s.get('home_score'),s.get('away_score')))
todo.sort()
print('matches listed on DartConnect:',len(todo),'| nights:',len({d for d,_,_,_ in todo}))
t0=time.time(); done=0
for date,mid,hs,as_ in todo:
    fn=os.path.join(HERE,'matches',f'{date}_{mid}.json')
    if os.path.exists(fn): continue
    if time.time()-t0>255: print('time budget reached; run again'); break
    json.dump(compact(mid,date,hs,as_),open(fn,'w'),ensure_ascii=False,separators=(',',':')); done+=1
have=len(os.listdir(os.path.join(HERE,'matches'))); print(f'fetched {done} this run; {have} of {len(todo)} saved')
