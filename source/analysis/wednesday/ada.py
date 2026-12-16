import re,csv,io,glob,sys,datetime as dt
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from load import norm, wed_of, weeks, wk_no
FILES=sorted(glob.glob(os.path.join(HERE,'..','..','data','ada_reports','slice_*.md')))
def fl(x): return float(str(x).replace(',','').strip())
def key(first,last): return norm(first+' '+last)
def pdate(s):
    m=re.search(r'printed (\d+)/(\d+)/(\d+) (\d+):(\d+)',s)
    return dt.datetime(int(m.group(3)),int(m.group(1)),int(m.group(2)),int(m.group(4))%12+(12 if 'PM' in s.split('printed')[1][:30] else 0),int(m.group(5))) if m else dt.datetime(2026,1,1)
weekly={}; summary={}; stand={}; cand_w={}; cand_s={}
for f in FILES:
    lines=open(f,encoding='utf-8').read().split('\n'); i=0; head=''
    while i<len(lines):
        L=lines[i]
        if L.startswith('## '): head=lines[i+1] if i+1<len(lines) else ''; i+=1; continue
        if L.startswith('```') and head:
            j=i+1; body=[]
            while j<len(lines) and not lines[j].startswith('```'): body.append(lines[j]); j+=1
            raw=list(csv.reader(io.StringIO('\n'.join(body))))
            norm_h=[re.sub(r'[^a-z0-9]','',h.lower()) for h in (raw[0] if raw else [])]
            alias={'firstname':'first','lastname':'last','avgppda':'avg_ppda','totalpts':'total_pts','totalmotwpts':'total_motw_pts','rank':'rank'}
            hdr=[alias.get(h,h) for h in norm_h]; cols=','.join(hdr)
            rows=[dict(zip(hdr,r)) for r in raw[1:] if r and len(r)>=len(hdr)-1]
            cw=re.search(r'current week (\d+)',head); cw=int(cw.group(1)) if cw else None
            asof=re.search(r'as of (\d+)/(\d+)/(\d+)',head); pr=pdate(head)
            if 'avg_ppda' in cols:
                if asof: d=dt.date(int(asof.group(3)),int(asof.group(1)),int(asof.group(2))).isoformat(); wn=wk_no.get(wed_of(d),cw)
                else: wn=cw
                if wn: cand_w.setdefault(wn,[]).append((pr,{key(r['first'],r['last']):(fl(r['avg_ppda']),fl(r['total_pts'])) for r in rows}))
            elif 'total_motw_pts' in cols and cw:
                cand_s.setdefault(cw,[]).append((pr,{key(r['first'],r['last']):fl(r['total_motw_pts']) for r in rows}))
            elif 'ppda1' in cols and cw is not None:
                stand.setdefault(cw,[]).append((pr,rows))
            i=j
        i+=1
for w,l in cand_w.items(): weekly[w]=max(l,key=lambda x:(len(x[1]),x[0]))[1]      # the fullest, latest print for that week
for w,l in cand_s.items(): summary[w]=max(l,key=lambda x:(len(x[1]),x[0]))[1]
if __name__=='__main__':
    print('weekly lists for weeks :',sorted(weekly)); print('season summaries, weeks:',sorted(summary)); print('standings, weeks       :',sorted(stand))
    tot={}
    for w,d in weekly.items():
        for p,(a,pts) in d.items(): tot[p]=tot.get(p,0)+pts
    fin=summary[18]; bad=[(p,round(tot.get(p,0),1),v) for p,v in fin.items() if abs(tot.get(p,0)-v)>0.5]
    print('players whose weekly lists add up to the final total:',len(fin)-len(bad),'of',len(fin))
    missing=[w for w in range(1,19) if w not in weekly]; print('weeks with no weekly list:',missing)
