
const $=id=>document.getElementById(id);
const S=DATA.settings, TEAMS=Object.keys(DATA.teams).sort();
const fmtShort=iso=>new Date(iso+'T12:00:00').toLocaleDateString('en-US',{month:'short',day:'numeric'});
const fmtDate=iso=>{const d=new Date(iso+'T12:00:00');return d.toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric'})};
const todayISO=()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const f2=x=>x.toFixed(2);
const nm=n=>(DATA.full&&DATA.full[n])||n;
let NEWP={}; try{NEWP=JSON.parse(localStorage.getItem('newPlayers')||'{}')||{}}catch(e){NEWP={}}
const saveNewp=()=>{try{localStorage.setItem('newPlayers',JSON.stringify(NEWP))}catch(e){}};
const PIDS=['h1','h2','a1','a2'];

const allNights=[...new Set(DATA.schedule.map(r=>r[1]))].sort();
const nextNight=allNights.find(n=>n>=todayISO())||allNights[allNights.length-1];
/* A match still waiting for its score (DATA.pending, written "Week 6: Home v Away") is a makeup. Played and settled matches are not offered. */
const pendingKeys=new Set((DATA.pending||[]).map(p=>{const m=/^Week (\d+): (.+?)(?: \(set for [^)]*\))?$/.exec(p); return m?m[1]+'|'+m[2]:'';}));
const isPending=r=>pendingKeys.has(r[0]+'|'+r[2]+' v '+r[3]);
const nights=allNights.filter(n=>n>=nextNight||DATA.schedule.some(r=>r[1]===n&&isPending(r)));

/*BOARDS-START*/
/* Board assignments. Sources, in order: a board typed on the Sheet's Boards tab (override), the board DartConnect gives
   (schedule row[4], when it ever does), then the Sheet's random draw. Nothing from any of them -> "No board assignments yet". */
const BOARDS_URL='https://docs.google.com/spreadsheets/d/e/2PACX-1vS3oosGCe73bS0EEsBcwjCZj8HCqHlb5wL1qsUXIDdnNjPlZ_U0SGcncSXerEE4irsUn9FINj9xJ87C/pub?gid=1488047281&single=true&output=csv';   // paste the published CSV link of the Sheet's "Boards Feed" tab here (File > Share > Publish to web)
let BOARDS=[]; try{BOARDS=JSON.parse(localStorage.getItem('boardsFeed')||'[]')||[]}catch(e){BOARDS=[]}
function parseCSV(t){
  const rows=[]; let row=[], f='', q=false;
  for(let i=0;i<t.length;i++){ const c=t[i];
    if(q){ if(c==='"'){ if(t[i+1]==='"'){f+='"';i++} else q=false } else f+=c; }
    else if(c==='"') q=true;
    else if(c===','){ row.push(f); f=''; }
    else if(c==='\n'||c==='\r'){ if(c==='\r'&&t[i+1]==='\n') i++; row.push(f); f=''; rows.push(row); row=[]; }
    else f+=c;
  }
  if(f!==''||row.length){ row.push(f); rows.push(row); }
  return rows;
}
function boardRows(csv){ return parseCSV(csv).slice(1).filter(x=>x[0]&&x[1]&&x[2]).map(x=>({d:x[0].trim(),h:x[1].trim(),a:x[2].trim(),o:(x[3]||'').trim(),r:(x[4]||'').trim()})); }
function boardFor(night,home,away,dc,feed){
  const b=(feed||BOARDS).find(x=>x.d===night&&x.h===home&&x.a===away);
  if(b&&b.o) return b.o;
  if(dc) return String(dc);
  if(b&&b.r) return b.r;
  return '';
}
let lastBoards=0;
async function loadBoards(force){
  if(!BOARDS_URL||(!force&&Date.now()-lastBoards<30000)) return; lastBoards=Date.now();
  try{
    const r=await fetch(BOARDS_URL+(BOARDS_URL.includes('?')?'&':'?')+'t='+Date.now(),{cache:'no-store'}); if(!r.ok) return;
    const rows=boardRows(await r.text()); if(JSON.stringify(rows)===JSON.stringify(BOARDS)) return;
    BOARDS=rows; try{localStorage.setItem('boardsFeed',JSON.stringify(rows))}catch(e){}
    render();
  }catch(e){}   // offline or blocked: keep the last boards this phone saw
}
/*BOARDS-END*/

function fillNights(){
  $('night').innerHTML=nights.map(n=>{
    const r=DATA.schedule.find(x=>x[1]===n)[0];
    const tag=n<nextNight?' (makeup)':n===nextNight?' (next)':'';
    return `<option value="${n}">Week ${r} · ${fmtDate(n)}${tag}</option>`}).join('');
  $('night').value=nextNight;
}
function fillMatchups(){
  const n=$('night').value, past=n<nextNight;
  const ms=DATA.schedule.filter(r=>r[1]===n&&r[2]!=='- BYE -'&&r[3]!=='- BYE -'&&(!past||isPending(r)));
  let mine=null; try{mine=localStorage.getItem('myTeam')}catch(e){}
  $('matchup').innerHTML=ms.map(r=>`<option value="${esc(r[2])}|${esc(r[3])}">${esc(r[2])} v ${esc(r[3])}</option>`).join('')+'<option value="custom">Other matchup…</option>';
  const pick=ms.find(r=>r[2]===mine||r[3]===mine);
  if(pick) $('matchup').value=pick[2]+'|'+pick[3];
}
function teamOptions(team, current){
  const [cap,oth]=DATA.teams[team]||[];
  let h=`<optgroup label="${esc(team)}"><option value="${esc(cap)}">${esc(nm(cap))} (C)</option><option value="${esc(oth)}">${esc(nm(oth))}</option></optgroup>`;
  h+=`<optgroup label="Subs">`+DATA.subs.map(s=>`<option value="${esc(s)}">${esc(nm(s))}</option>`).join('')
    +Object.keys(NEWP).sort().map(n=>`<option value="new:${esc(n)}">${esc(n)} (new)</option>`).join('')
    +`<option value="__new">New player…</option></optgroup>`;
  return h;
}
function currentTeams(){
  const v=$('matchup').value;
  if(v==='custom') return [$('homeTeam').value,$('awayTeam').value];
  return v.split('|');
}
function setupLineup(){
  const [home,away]=currentTeams();
  $('homeName').textContent=home; $('awayName').textContent=away;
  for(const [id,team,idx] of [['h1',home,0],['h2',home,1],['a1',away,0],['a2',away,1]]){
    $(id).innerHTML=teamOptions(team); $(id).value=DATA.teams[team][idx]; $(id).dataset.prev=$(id).value; $(id+'edit').hidden=true;
  }
}
function picked(id){
  const v=$(id).value;
  if(v.startsWith('new:')){ const n=v.slice(4); return {name:n,entered:NEWP[n]||null}; }
  return {name:v,entered:null};
}
function refreshOptions(){
  const [home,away]=currentTeams();
  for(const [id,team] of [['h1',home],['h2',home],['a1',away],['a2',away]]){
    const keep=(!$(id+'edit').hidden&&$(id).value==='__new')?'__new':($(id).dataset.prev||$(id).value); $(id).innerHTML=teamOptions(team); $(id).value=keep; if(!$(id).value) $(id).value=DATA.teams[team][0];
  }
}
function swapSide(s){
  for(const id of [s+'1',s+'2']) if(!$(id+'edit').hidden){ $(id+'edit').hidden=true; if($(id).value==='__new') $(id).value=$(id).dataset.prev||$(id).options[0].value; }
  const a=$(s+'1'), b=$(s+'2'), va=a.value, vb=b.value;
  a.value=vb; b.value=va; a.dataset.prev=vb; b.dataset.prev=va; render();
}
function openEditor(id, name){
  const e=NEWP[name];
  $(id+'name').value=name||''; $(id+'tda').value=e?e.tda:''; $(id+'mpr').value=e?e.mpr:'';
  $(id+'err').hidden=true; $(id+'edit').hidden=false; $(id+'name').focus();
}
function saveEditor(id){
  const name=$(id+'name').value.trim().replace(/\s+/g,' ');
  const tda=parseFloat($(id+'tda').value), mpr=parseFloat($(id+'mpr').value);
  const err=[];
  if(!name) err.push('Enter the player\'s name.');
  else if(Object.keys(DATA.full||{}).some(k=>nm(k).toLowerCase()===name.toLowerCase())) err.push('That player already has league stats. Pick them from the list.');
  if(!(tda>=10&&tda<=100)) err.push('3DA must be between 10 and 100 (for example 38.5).');
  if(!(mpr>=0.1&&mpr<=6)) err.push('MPR must be between 0.10 and 6.00 (for example 1.40).');
  if(err.length){ $(id+'err').textContent=err.join(' '); $(id+'err').hidden=false; return; }
  const old=$(id).dataset.editing; if(old&&old!==name) delete NEWP[old];
  NEWP[name]={tda:+tda.toFixed(2),mpr:+mpr.toFixed(2)}; saveNewp();
  $(id).dataset.prev='new:'+name; $(id).dataset.editing='';
  $(id+'edit').hidden=true; refreshOptions(); render();
}

const matchLine=(h,a)=>`<div class="ml"><span class="ell home-c">${esc(h)}</span><span>v</span><span class="ell away-c">${esc(a)}</span></div>`;
const startRow=(who,verb,n)=>`<div class="st"><span class="ell">${esc(who)}</span><span class="vb">${verb}</span></div><span class="n">${n}</span>`;
const evenRow=txt=>`<div class="ev">${txt}</div>`;
const OPEN={spots:false,marks:false};
function chartHTML(key, diff){
  const rows=S[key], isSpot=key==='spots';
  const fmt=x=>isSpot?x.toFixed(1):x.toFixed(2), step=isSpot?0.1:0.01;
  const body=rows.map(([from,val],i)=>{
    const next=rows[i+1], range=next?`${fmt(from)} – ${fmt(next[0]-step)}`:`${fmt(from)} or more`;
    const hit=diff>=from-1e-9&&(!next||diff<next[0]-1e-9);
    return `<tr${hit?' class="hit"':''}><td>${range}</td><td>${isSpot?val+' pts':val+(val===1?' mark':' marks')}</td></tr>`;}).join('');
  const label=isSpot?'Spot chart':'Marks chart';
  return `<button type="button" class="chartbtn" data-chart="${key}" aria-expanded="${OPEN[key]}">${OPEN[key]?'Hide':'Show'} ${label.toLowerCase()}</button>`+
    `<div class="lkwrap"${OPEN[key]?'':' hidden'}><table class="lk"><thead><tr><th>${isSpot?'Team 3DA difference':'Combined MPR difference'}</th><th>${isSpot?'Spot':'Free marks'}</th></tr></thead><tbody>${body}</tbody></table>`+
    `<div class="note" style="margin-top:4px">From the league's Pre-Match Handicap Worksheet. Highlighted row = tonight's difference of ${isSpot?diff.toFixed(2):diff.toFixed(2)}.</div></div>`;
}
function render(){
  const night=$('night').value, snap=snapshotFor(DATA,night);
  const ps=playerStats(snap);
  // banner
  const newest=[...DATA.snapshots].sort((a,b)=>a.through<b.through?1:-1)[0];
  const ageDays=(new Date(nextNight)-new Date(newest.through))/864e5;
  const stale=ageDays>8||DATA.pending.length>0;
  $('banner').className='banner'+(stale?' stale':'');
  $('banner').innerHTML=`<span><b>Stats through ${fmtShort(newest.through)}</b> · ${newest.nights} night${newest.nights>1?'s':''}</span><span>Updated ${fmtShort(DATA.updated)}</span>`+
    (ageDays>8?`<span>These stats may be out of date. Check with a captain before relying on them.</span>`:'')+
    DATA.pending.map(p=>`<span>Not yet played: ${esc(p)}</span>`).join('');
  $('banner').classList.toggle('tall',$('banner').children.length>2&&!$('meBtn').hidden);
  // makeup note
  const mk=$('makeup');
  if(night<nextNight){ mk.hidden=false; mk.textContent=snap?`Makeup for ${fmtDate(night)}: using that night's handicaps (stats through ${fmtDate(snap.through)}).`:`Makeup for ${fmtDate(night)}: no league stats existed yet, so enter each player's 3DA and MPR.`; }
  else mk.hidden=true;

  const [home,away]=currentTeams();
  const row=DATA.schedule.find(x=>x[1]===night&&x[2]===home&&x[3]===away);
  $('r701').innerHTML=matchLine(home,away)+startRow('Scratch ·','both start at',701);
  const bd=boardFor(night,home,away,row&&row[4]);
  $('board').innerHTML=bd?`Match assigned <b>${esc(bd)}</b>`:'No board assignments yet. Pick any open board.';
  const byes=DATA.schedule.filter(x=>x[1]===night&&(x[2]==='- BYE -'||x[3]==='- BYE -')).map(x=>x[2]==='- BYE -'?x[3]:x[2]);   // the team with no match this week
  $('bye').hidden=!byes.length; $('bye').innerHTML=byes.length?`Bye${byes.length>1?'s':''} this week: <b>${byes.map(esc).join(', ')}</b>`:'';
  const P=PIDS.map(picked), names=P.map((p,i)=>$(PIDS[i]).value==='__new'?'__new'+i:p.name);
  const L=P.map(p=>resolve(p.name,ps,p.entered));
  const warn=[];
  if(names[0]===names[1]) warn.push(`${home}: Player 1 and Player 2 are the same person.`);
  if(names[2]===names[3]) warn.push(`${away}: Player 1 and Player 2 are the same person.`);
  if(new Set(names).size<4 && !warn.length) warn.push('The same player is listed for both teams.');
  $('lineupWarn').hidden=!warn.length; $('lineupWarn').textContent=warn.join(' ');

  PIDS.forEach((id,i)=>{const p=L[i],el=$(id+'stat');
    el.className='pstat '+p.basis; el.hidden=$(id).value==='__new';
    el.textContent=p.basis==='own'?`${f2(p.tda)} 3DA · ${f2(p.mpr)} MPR · ALPR ${alpr(p.tda,p.mpr)}`
      :p.basis==='entered'?`Entered · ${f2(p.tda)} 3DA · ${f2(p.mpr)} MPR · ALPR ${alpr(p.tda,p.mpr)} · edit`
      :'No league stats · tap to enter 3DA & MPR';
    el.title=p.basis==='own'?`${p.legs} legs of league stats. Tap for this player's stats.`:p.basis==='entered'?'Typed in for a new player. Tap to change.':'';});
  const need=L.filter((p,i)=>p.basis==='missing'||$(PIDS[i]).value==='__new');
  if(need.length){
    const msg=`<div class="needstats">Enter 3DA and MPR for every new player to see handicaps.</div>`;
    $('r501').className='';$('rcr').className='';$('rsg').className='';
    $('r501').innerHTML=msg;$('rcr').innerHTML=msg;$('rsg').innerHTML=msg;
    $('m501').innerHTML=$('mcr').innerHTML=$('msg').innerHTML='';
    $('srcNote').textContent='';
    return;
  }

  const r=computeMatch(L,S);
  const tn=w=>w==='home'?home:away;
  // 501
  $('r501').className='hgrid dbl';
  $('r501').innerHTML=matchLine(home,away)+(r.spot?startRow(tn(r.spotTo),'start at',r.start01)+`<div class="sub">${esc(tn(r.spotTo==="home"?"away":"home"))} start at 501</div>`:startRow('Straight up ·','both start at',S.start));
  $('m501').innerHTML=`<span>${esc(home)}: (${f2(L[0].tda)} + ${f2(L[1].tda)}) ÷ 2 = ${f2(r.hAvg)}</span><span>${esc(away)}: (${f2(L[2].tda)} + ${f2(L[3].tda)}) ÷ 2 = ${f2(r.aAvg)}</span><span>501 × (${f2(Math.min(r.hAvg,r.aAvg))} ÷ ${f2(Math.max(r.hAvg,r.aAvg))}) = ${(S.start*Math.min(r.hAvg,r.aAvg)/Math.max(r.hAvg,r.aAvg)).toFixed(1)} → ${r.start01}${Math.round(S.start*Math.min(r.hAvg,r.aAvg)/Math.max(r.hAvg,r.aAvg))<r.start01?' (head start capped at 175)':''}</span>`;
  // cricket
  $('rcr').className='hgrid dbl';
  $('rcr').innerHTML=matchLine(home,away)+(r.marks?startRow(tn(r.marksTo),`get free mark${r.marks>1?'s':''}`,r.marks):startRow('Straight up ·','free marks',0));
  $('mcr').innerHTML=`<span>${esc(home)}: (${f2(L[0].mpr)} + ${f2(L[1].mpr)}) ÷ 2 = ${f2(r.hM)}</span><span>${esc(away)}: (${f2(L[2].mpr)} + ${f2(L[3].mpr)}) ÷ 2 = ${f2(r.aM)}</span>${S.marksRule==='chart'?`<span>Difference ${f2(r.dcr)} → ${r.marks} mark${r.marks===1?'':'s'}</span>`+chartHTML('marks',r.dcr):`<span>21 × (1 − ${f2(Math.min(r.hM,r.aM))} ÷ ${f2(Math.max(r.hM,r.aM))}) = ${(21*(1-Math.min(r.hM,r.aM)/Math.max(r.hM,r.aM))).toFixed(1)} → ${r.marks} mark${r.marks===1?'':'s'}${Math.round(21*(1-Math.min(r.hM,r.aM)/Math.max(r.hM,r.aM)))>r.marks?' (cap of 7)':''}</span>`}`;
  // singles
  $('rsg').className='hgrid sgl';
  $('rsg').innerHTML=r.games.map(g=>`<div class="g">G${g.g}</div>`+matchLine(nm(g.h.name),nm(g.a.name))+
    (g.lower?startRow(nm(g.lower.name),'starts at',g.start):startRow('Even ·','both start at',S.start))).join('');
  $('msg').innerHTML=r.games.map(g=>`<span>G${g.g} (${g.g===4?'Home P1 v Away P2':g.g===6?'Home P2 v Away P1':g.g===8?'Home P1 v Away P1':'Home P2 v Away P2'}): `+
    (`${f2(Math.min(g.h.tda,g.a.tda))} ÷ ${f2(Math.max(g.h.tda,g.a.tda))} = ${(g.ratio*100).toFixed(1)}% → 501 × ${(g.ratio*100).toFixed(1)}% = ${g.start}${Math.round(S.start*g.ratio)<g.start?' (head start capped at 175)':''}`)+`</span>`).join('');
  $('srcNote').textContent=`Handicaps for ${fmtDate(night)} use DartConnect stats ${snap?'through '+fmtDate(snap.through):'from before any match was played'}.`;
}

function drawBoard(){
  const order=[20,1,18,4,13,6,10,15,2,17,3,19,7,16,8,11,14,9,12,5];
  const C={black:'#1b1b1b',cream:'#efe4c6',red:'#d2232a',green:'#169a4b',wire:'#b9bcc0'};
  const pt=(r,a)=>[(r*Math.sin(a)).toFixed(2),(-r*Math.cos(a)).toFixed(2)];
  const wedge=(r1,r2,a1,a2,fill)=>{const [x1,y1]=pt(r2,a1),[x2,y2]=pt(r2,a2),[x3,y3]=pt(r1,a2),[x4,y4]=pt(r1,a1);
    return `<path d="M${x1} ${y1}A${r2} ${r2} 0 0 1 ${x2} ${y2}L${x3} ${y3}A${r1} ${r1} 0 0 0 ${x4} ${y4}Z" fill="${fill}" stroke="${C.wire}" stroke-width="1.2"/>`};
  let s=`<circle r="228" fill="${C.black}"/><circle r="228" fill="none" stroke="#333" stroke-width="4"/>`;
  const step=Math.PI/10;
  order.forEach((n,i)=>{
    const a1=i*step-step/2, a2=a1+step, dark=i%2===0;
    const single=dark?C.black:C.cream, ring=dark?C.red:C.green;
    s+=wedge(15.9,99,a1,a2,single)+wedge(99,107,a1,a2,ring)+wedge(107,162,a1,a2,single)+wedge(162,170,a1,a2,ring);
    const [x,y]=pt(196,i*step);
    s+=`<text x="${x}" y="${y}" fill="#f2f2f2" font-family="Arial,sans-serif" font-weight="700" font-size="26" text-anchor="middle" dominant-baseline="central">${n}</text>`;
  });
  s+=`<circle r="15.9" fill="${C.green}" stroke="${C.wire}" stroke-width="1.2"/><circle r="6.35" fill="${C.red}" stroke="${C.wire}" stroke-width="1"/>`;
  $('dboard').innerHTML=s;
}
/* ---------- Your stats / Compare ---------- */
const ST=DATA.stats||{players:{},names:[],legs:[],asof:0};
let ME=null; try{ME=localStorage.getItem('me')}catch(e){}
const ord=n=>{const s=['th','st','nd','rd'],v=n%100;return n+(s[(v-20)%10]||s[v]||s[0]);};
const keyOf=full=>Object.keys(DATA.full).find(k=>DATA.full[k]===full);
const latestSnap=()=>[...DATA.snapshots].sort((a,b)=>a.through<b.through?1:-1)[0];
function nowStats(full){ const s=latestSnap(), k=keyOf(full), v=s&&k&&s.players[k];
  return v&&v[0]&&v[3]?{tda:+(v[1]/v[0]*3).toFixed(2),mpr:+(v[4]/v[3]*3).toFixed(2),legs:v[2]+v[5],name:k}:null; }
function arrow(cur,prev,step){ if(cur==null||prev==null) return ''; const d=cur-prev;
  if(Math.abs(d)<step) return `<span class="arr fl" title="about the same as last week">▶ 0</span>`;
  return `<span class="arr ${d>0?'up':'dn'}" title="change since last week">${d>0?'▲':'▼'}${Math.abs(d).toFixed(step<0.05?2:1)}</span>`; }
function trendArrows(P){ const t=P.trend||[]; const a=t[t.length-1], b=t[t.length-2];
  return {tda:a&&b?arrow(a[3],b[3],0.1):'', mpr:a&&b?arrow(a[4],b[4],0.01):''}; }
function rankTxt(P){ if(P.sub) return 'not ranked (subs aren\'t ranked for MVP)'; return P.rank?`${ord(P.rank)} of ${P.of}`:(P.M?`not ranked yet (needs ${P.M} night${P.M===1?'':'s'})`:'not ranked yet'); }
function hlCount(P,k){ return (P.hl&&P.hl[k]||[]).length; }
function bestNight(P){ return (P.nights||[]).reduce((m,x)=>!m||x.s>m.s?x:m,null); }
function lastNight(P){ const n=P.nights||[]; return n[n.length-1]||null; }
function cmpOptions(cur){ const opts=ST.names.filter(n=>n!==cur&&ST.players[n]);
  let h='<option value="">Compare with…</option>';
  if(ME&&ME!==cur&&ST.players[ME]) h+=`<option value="${esc(ME)}">Me (${esc(ME)})</option>`;
  return h+opts.map(n=>`<option value="${esc(n)}">${esc(n)}</option>`).join(''); }
function openStats(full,cmp,wk,jump){
  const P=ST.players[full]; if(!P) return;
  $('sheet').hidden=false; document.body.style.overflow='hidden';
  $('sheet').dataset.who=full;
  const first=full.split(' ')[0];
  $('spMe').textContent=`This is me (${first})`; $('spMe').hidden=ME===full;
  $('spMe').title=ME?`Switch "me" from ${ME} to ${full} on this phone`:'Remember this player as you on this phone (adds a My stats button)';
  $('spCmp').innerHTML=cmpOptions(full); $('spCmp').value=cmp||'';
  if(cmp&&ST.players[cmp]){ const A=cmp===ME?cmp:full, B=cmp===ME?full:cmp; renderCompare(A,B); }
  else renderSingle(full,wk);
  $('sheetbox').scrollTop=0;
  if(jump&&!(cmp&&ST.players[cmp])){ const sc=[...document.querySelectorAll('#spBody .sp')].find(e=>/how week/i.test(e.textContent)); if(sc) sc.scrollIntoView({block:'start'}); }   // go straight to the breakdown
}
function closeStats(){ $('sheet').hidden=true; document.body.style.overflow=''; if((location.hash||'').startsWith('#stats=')) history.replaceState(null,'',location.pathname+location.search); }
function openFromHash(){   // a link like .../#stats=Karlton%20Zeitz (from the weekly report) opens that player's stats panel
  const m=/^#stats=([^&]+)(?:&w=(\d+))?$/.exec(location.hash||''); if(!m) return; let n; try{ n=decodeURIComponent(m[1]); }catch(e){ return; }
  if(ST.players[n]) openStats(n,'',m[2]?+m[2]:0,!!m[2]);
}
function rowT(main,sub,val,cls){ return `<tr><td>${main}${sub?`<span class="sub">${sub}</span>`:''}</td><td class="r sc ${cls||''}">${val}</td></tr>`; }
function renderSingle(full,wk){
  const P=ST.players[full], now=nowStats(full), ar=trendArrows(P), snap=latestSnap();
  $('spName').textContent=full; const tl=P.sub?(P.teams>1?`Sub for ${P.teams} teams`:`Sub · ${P.team}`):(P.team||''); $('spSub').textContent=`${tl}${tl?' · ':''}MVP rank: ${rankTxt(P)}`;
  const L=(wk&&(P.nights||[]).find(x=>x.w===wk))||lastNight(P), B=bestNight(P), first=full.split(' ')[0];
  const you=ME===full, ys=you?'your':`${first}'s`, Ys=you?'Your':`${first}'s`;   // "your" only on your own stats; otherwise the player's first name
  let h='';
  h+=`<div class="sp"><h3>Handicap numbers</h3>`+(now?`<table class="rt"><tbody>`+
      rowT('3DA',`Season average, all 01`,`${now.tda.toFixed(2)}${ar.tda}`)+
      rowT('MPR',`Season average, doubles cricket`,`${now.mpr.toFixed(2)}${ar.mpr}`)+
      rowT('ALPR',`ADA-like rating, estimated (usually within 1)`,alpr(now.tda,now.mpr))+
      rowT('Legs played','01 and cricket',now.legs)+`</tbody></table>`:`<p class="spnote">No league stats yet.</p>`)+
    `<p class="spnote">From DartConnect, stats through ${fmtShort(snap.through)}. These set tonight's handicaps (ALPR is for information only). ▲▼ = change since the week before.</p></div>`;
  if((P.trend||[]).length){
    h+=`<div class="sp"><h3>Week by week</h3><table class="rt"><thead><tr><th>Wk</th><th class="r">Night 3DA</th><th class="r">Night MPR</th><th class="r">Season 3DA</th><th class="r">Season MPR</th></tr></thead><tbody>`+
      P.trend.map((t,i)=>{const p=P.trend[i-1];const f=v=>v!=null?v.toFixed(2):'–';return `<tr><td class="rk">${t[0]}</td><td class="r">${f(t[1])}</td><td class="r">${f(t[2])}</td><td class="r">${f(t[3])}${p?arrow(t[3],p[3],0.1):''}</td><td class="r">${f(t[4])}${p?arrow(t[4],p[4],0.01):''}</td></tr>`}).join('')+`</tbody></table></div>`;
  }
  if(L){
    const N=P.N||1, np=(P.nights||[]).length, M=P.M||1;
    const counted=[...P.nights].sort((a,b)=>b.s-a.s).slice(0,N).map(x=>x.w);
    let why;
    if(P.sub) why=`Subs can win Player of the Week but aren't ranked in the Most Valuable Player standings, however many nights they play. This is the average of ${np<=10?(np===1?ys+' 1 night':ys+' '+np+' nights'):ys+' best 10 of '+np+' nights'}.`;
    else if(P.v==null) why=`${you?'You need':first+' needs'} ${M} night${M===1?'':'s'} to be ranked (half the league's nights so far, rounded up) and ${you?'have':'has'} ${np}.`;
    else if(np<=10) why=`${Ys} standing is the average of ${np===1?ys+' 1 night':np===2?'both '+ys+' nights':'all '+np+' of '+ys+' nights'} so far. Once ${you?'you have':first+' has'} played more than 10, only ${ys} best 10 count${np>1?' (marked ✓)':''}.`;
    else why=`Average of ${ys} best 10 of ${np} nights, marked ✓ below.`;
    h+=`<div class="sp"><h3>Player of the Week</h3>`+
      `<div class="heroline"><span class="score">${P.v!=null?P.v.toLocaleString():'–'}</span><div class="what">${P.sub?'Sub average':'MVP standing'}${P.rank?` · ${ord(P.rank)} of ${P.of}`:''}<span class="sub">Best night ${B.s.toLocaleString()} (week ${B.w}) · week ${L.w} ${L.s.toLocaleString()}</span></div></div>`+
      `<p class="spnote">${why}</p>`+
      `<table class="rt"><thead><tr><th></th><th>Night</th><th class="r">Score</th></tr></thead><tbody>`+
      [...P.nights].reverse().map(x=>`<tr data-wk="${x.w}"${x.w===L.w?' class="sel"':''}><td class="rk">${x.w}</td><td>Week ${x.w}<span class="sub">${ord(x.rk)} of ${x.of} · best: ${esc(x.b)}</span></td><td class="r sc">${x.s.toLocaleString()}${counted.includes(x.w)&&P.v!=null?'<span class="counts">✓</span>':''}</td></tr>`).join('')+
      `</tbody></table><p class="spnote">Tap a week to see how it was scored. Cricket average with the bull rule: ${P.adj!=null?P.adj.toFixed(2):'–'} marks a turn${now?` (DartConnect MPR ${now.mpr.toFixed(2)}). Single bull counts 2, double bull 3`:''}.</p></div>`;
    const R=L.raw||[0,0,0,0,0], f1=v=>Number(v).toFixed(1), tot=R[0]+R[1]+R[2]+R[3]+R[4], s1=n=>n===1?'':'s';
    const md=L.med||[], fm=v=>Number.isInteger(v)?String(v):Number(v).toFixed(1), mk=v=>`${fm(v)} mark${v===1?'':'s'}`;
    const cn=L.cnt||null, each=(n,pts)=>n?`, ${(pts/n).toFixed(2)} each on average`:'';
    const tiers=cn?[[cn[2],1],[cn[3],2],[cn[4],4]].filter(x=>x[0]>0).map(x=>`${x[0]} worth ${x[1]} point${x[1]===1?'':'s'}${x[0]>1?' each':''}`).join(' + '):'';
    const mp=md[0]!=null?` (${fm(md[0])} points in 01, ${mk(md[1])} in cricket)`:'', ml=md[2]!=null?` The league's median turn is ${fm(md[2])} points in 01, ${mk(md[3])} in cricket.`:'';
    h+=`<div class="sp"><h3>How week ${L.w} was scored</h3>`+
      `<p class="spnote">Every turn ${you?'you':first} threw earns points. Add them up, divide by ${ys} ${L.turns} turns, then multiply by 100.</p>`+
      `<table class="rt"><thead><tr><th>Part</th><th class="r">Points</th></tr></thead><tbody>`+
      rowT('Personal achievement',cn?`${cn[0]} of ${L.turns} turns beat ${ys} median${each(cn[0],R[0])}`:'',f1(R[0]))+
      rowT('Skill',cn?`${cn[1]} turn${s1(cn[1])} where the league-median credit was more than ${ys} personal credit${each(cn[1],R[1])}`:'',f1(R[1]))+
      rowT('Big shots',`${L.nbig} big turn${s1(L.nbig)}${tiers?`: ${tiers}`:''}`,R[2])+
      rowT('Finishing',`${L.nfin} leg-winning turn${s1(L.nfin)} × 3`,R[3])+
      rowT('Winning',`${L.won} of ${L.legs} legs won × 10`,R[4])+
      rowT('Total points',`The five parts added up`,f1(tot))+
      rowT('Night score',`${f1(tot)} ÷ ${L.turns} turns × 100`,L.s.toLocaleString())+
      `<tr class="grp"><td colspan="2">${Ys} best turns · points each</td></tr>`+
      (L.top||[]).map(t=>rowT(esc(t[0].replace(/ \(.*\)$/,'')),(/\((.*)\)$/.exec(t[0])||[,''])[1],f1(t[1]))).join('')+
      `</tbody></table>`+
      `<details class="how"><summary>How a turn earns points</summary>`+
      `<p class="spnote"><b>Personal achievement:</b> each turn is ranked against ${ys} own earlier turns and earns 10 × 2 × (the share of them it beat − 0.5). That is 0 at ${ys} median turn${mp}, 5 if it beat 75% of ${ys} turns, and 10 for ${ys} best.</p>`+
      `<p class="spnote"><b>Skill:</b> the same ranking against the league's earlier turns, worth up to 3 (1.8 if a turn beat 80% of them).${ml} Only what is more than the turn already earned in Personal counts, so a turn that beat ${ys} own median usually adds nothing here: Skill mostly helps turns below ${ys} median that still beat the league's.</p>`+
      `<p class="spnote"><b>Big shots:</b> a ton or 5 marks earns 1, 140 or 7 marks earns 2, 180 or 9 marks earns 4.</p>`+
      `<p class="spnote"><b>Finishing:</b> 3 for the turn that wins a leg: the checkout in 01, or the turn that closes out cricket.</p>`+
      `<p class="spnote"><b>Winning:</b> 10 for each leg ${ys} side won.</p>`+
      `<p class="spnote">A median turn is the middle one: half ${ys} turns are better, half are worse.${(P.nights||[]).length===1?` This is ${ys} first night, so ${ys} median comes from tonight's own turns.`:''}</p></details>`+
      `<p class="spnote">Dividing by turns means more turns thrown don't add up to a higher score: players throw between about 55 and 110 turns a night, depending on how long their legs run. Points are shown to one decimal and averages to two, so the night score can differ by 1 from the arithmetic. ${Ys} 3DA going in: ${L.t3.toFixed(2)}.</p></div>`;
  }
  const H=P.hl||{}; const groups=[['120+ turns',H.t120],['6+ mark rounds',H.m6],['Checkouts 60+',H.outs]].filter(x=>x[1]&&x[1].length);
  // one row per week, with every highlight from that week (best first); the darts of a mark round show beside its value when a week has several
  const hlRows=v=>{ const byW=[]; for(const x of v){ let g=byW.find(y=>y.w===x[0]); if(!g) byW.push(g={w:x[0],e:[]}); g.e.push(x); }
    return byW.map(g=>{ const e=[...g.e].sort((a,b)=>(parseInt(b[1])||0)-(parseInt(a[1])||0));
      const sub=e.length>1?e.map(x=>x[2]?`${esc(x[1])}: ${esc(x[2])}`:'').filter(Boolean).join(' \u00b7 '):esc(e[0][2]||'');
      return rowT(`Week ${g.w}`,sub,e.map(x=>esc(x[1])).join(', ')); }).join(''); };
  if(groups.length) h+=`<div class="sp"><h3>Highlights</h3><table class="rt"><tbody>`+groups.map(([l,v])=>`<tr class="grp"><td colspan="2">${l}</td></tr>`+hlRows(v)).join('')+`</tbody></table></div>`;
  h+=`<a class="btnlink ghost" href="report/?w=${ST.asof}"><svg class="gsvg" viewBox="0 0 64 64" aria-hidden="true"><path d="M18 8h28v14c0 9-6 16-14 16s-14-7-14-16z" fill="#d4a72c"/><path d="M18 12H10v4c0 7 5 12 11 12M46 12h8v4c0 7-5 12-11 12" fill="none" stroke="#d4a72c" stroke-width="3.5"/><rect x="28" y="37" width="8" height="10" fill="#b8901f"/><rect x="19" y="47" width="26" height="8" rx="2" fill="#8a6d17"/><path d="M32 13l2.5 5.1 5.6.8-4 3.9 1 5.6-5.1-2.7-5 2.7 1-5.6-4.1-3.9 5.6-.8z" fill="#fff4c8"/></svg><span class="gt">Weekly report</span><span class="gs">Player of the Week, MVP standings, highlights</span></a>`;
  $('spBody').innerHTML=h;
}
function h2h(A,B){ const ia=ST.names.indexOf(A), ib=ST.names.indexOf(B); const r={s:[0,0],d:[0,0]};
  for(const [w,t,h,a,win] of ST.legs){ let sa; if(h.includes(ia)&&a.includes(ib)){sa=0}else if(a.includes(ia)&&h.includes(ib)){sa=1}else continue;
    const k=h.length===1&&a.length===1?'s':'d'; if(win===sa) r[k][0]++; else r[k][1]++; }
  return r; }
function hcapNow(A,B){
  const a=nowStats(A), b=nowStats(B), out=[], S0=DATA.settings.start;
  if(a&&b){ const lo=a.tda<=b.tda?[A,a]:[B,b], hi=a.tda<=b.tda?[B,b]:[A,a], st=start01(lo[1].tda,hi[1].tda,DATA.settings);
    out.push(lo[1].tda===hi[1].tda?['Singles','Even, both start at '+S0,S0]:['Singles',`${esc(lo[0])} starts at ${st}, ${esc(hi[0])} at ${S0}`,st]); }
  const ta=ST.players[A].team, tb=ST.players[B].team;
  if(ta&&tb&&ta!==tb&&DATA.teams[ta]&&DATA.teams[tb]){
    const ps=[...DATA.teams[ta],...DATA.teams[tb]], L=ps.map(k=>resolve(k,playerStats(latestSnap()),null));
    if(L.every(p=>p.basis==='own')){ const r=computeMatch(L,DATA.settings), sub=`If ${esc(ta)} met ${esc(tb)}, regular lineups`;
      out.push(['501 doubles',sub+(r.spot?` · ${esc(r.spotTo==='home'?ta:tb)} start at ${r.start01}`:' · straight up'),r.spot?r.start01:S0]);
      out.push(['Cricket',sub+(r.marks?` · ${esc(r.marksTo==='home'?ta:tb)} get ${r.marks} free mark${r.marks>1?'s':''}`:' · straight up'),`${r.marks} mark${r.marks===1?'':'s'}`]); }
  } else if(ta&&ta===tb) out.push(['Doubles','Same team, so no doubles handicap between you','–']);
  return out; }
function renderCompare(A,B){
  const PA=ST.players[A], PB=ST.players[B], na=nowStats(A), nb=nowStats(B), aa=trendArrows(PA), ab=trendArrows(PB);
  const fa=A.split(' ')[0], fb=B.split(' ')[0];
  $('spName').textContent=`${A} v ${B}`; $('spSub').textContent='Compare';
  const LA=lastNight(PA), LB=lastNight(PB), BA=bestNight(PA), BB=bestNight(PB);
  const row=(label,va,vb,x,y,hiBetter)=>{ const ok=x!=null&&y!=null&&x!==y; const aw=ok&&(hiBetter?x>y:x<y), bw=ok&&!aw;
    return `<tr><td>${label}</td><td class="r sc ${ok&&!aw?'dim':''}">${va}</td><td class="r sc ${ok&&!bw?'dim':''}">${vb}</td></tr>`; };
  const n0=v=>v!=null?v.toLocaleString():'–';
  let h=`<div class="sp"><table class="rt"><thead><tr><th></th><th class="r">${esc(fa)}</th><th class="r">${esc(fb)}</th></tr></thead><tbody>`+
    row('MVP rank',PA.rank?ord(PA.rank):'–',PB.rank?ord(PB.rank):'–',PA.rank,PB.rank,false)+
    row('Standing',n0(PA.v),n0(PB.v),PA.v,PB.v,true)+
    row(`Last night`,LA?n0(LA.s):'–',LB?n0(LB.s):'–',LA&&LA.s,LB&&LB.s,true)+
    row('Best night',BA?n0(BA.s):'–',BB?n0(BB.s):'–',BA&&BA.s,BB&&BB.s,true)+
    row('3DA',na?na.tda.toFixed(2)+aa.tda:'–',nb?nb.tda.toFixed(2)+ab.tda:'–',na&&na.tda,nb&&nb.tda,true)+
    row('MPR',na?na.mpr.toFixed(2)+aa.mpr:'–',nb?nb.mpr.toFixed(2)+ab.mpr:'–',na&&na.mpr,nb&&nb.mpr,true)+
    row('ALPR',na?alpr(na.tda,na.mpr):'–',nb?alpr(nb.tda,nb.mpr):'–',na&&alpr(na.tda,na.mpr),nb&&alpr(nb.tda,nb.mpr),true)+
    row('Cricket, bull rule',PA.adj!=null?PA.adj.toFixed(2):'–',PB.adj!=null?PB.adj.toFixed(2):'–',PA.adj,PB.adj,true)+
    row('120+ turns',hlCount(PA,'t120'),hlCount(PB,'t120'),hlCount(PA,'t120'),hlCount(PB,'t120'),true)+
    row('6+ mark rounds',hlCount(PA,'m6'),hlCount(PB,'m6'),hlCount(PA,'m6'),hlCount(PB,'m6'),true)+
    row('Checkouts 60+',hlCount(PA,'outs'),hlCount(PB,'outs'),hlCount(PA,'outs'),hlCount(PB,'outs'),true)+
    `</tbody></table><p class="spnote">Greyed = behind. ▲▼ = change in the season average since the week before.</p></div>`;
  const wks=[...new Set([...(PA.trend||[]).map(t=>t[0]),...(PB.trend||[]).map(t=>t[0])])].sort((x,y)=>x-y);
  if(wks.length){ const f=(P,w,i)=>{const t=(P.trend||[]).find(t=>t[0]===w);return t&&t[i]!=null?t[i].toFixed(2):'–'};
    h+=`<div class="sp"><h3>Season averages by week</h3><table class="rt"><thead><tr><th>Wk</th><th class="r">3DA<br>${esc(fa)}</th><th class="r">3DA<br>${esc(fb)}</th><th class="r">MPR<br>${esc(fa)}</th><th class="r">MPR<br>${esc(fb)}</th></tr></thead><tbody>`+
      wks.map(w=>`<tr><td class="rk">${w}</td><td class="r">${f(PA,w,3)}</td><td class="r">${f(PB,w,3)}</td><td class="r">${f(PA,w,4)}</td><td class="r">${f(PB,w,4)}</td></tr>`).join('')+`</tbody></table></div>`; }
  const r=h2h(A,B), tot=r.s[0]+r.s[1]+r.d[0]+r.d[1];
  h+=`<div class="sp"><h3>Head to head</h3>`+(tot?`<table class="rt"><tbody>`+
      rowT('All legs',`${tot} against each other this season · ${esc(fa)}–${esc(fb)}`,`${r.s[0]+r.d[0]}–${r.s[1]+r.d[1]}`)+
      rowT('Singles','',`${r.s[0]}–${r.s[1]}`)+rowT('Doubles','with partners',`${r.d[0]}–${r.d[1]}`)+`</tbody></table>`
    :`<p class="spnote">${(ME===A||ME===B)?"You haven't":`${fa} and ${fb} haven't`} played each other yet this season.</p>`)+`</div>`;
  const hc=hcapNow(A,B);
  if(hc.length) h+=`<div class="sp"><h3>${(ME===A||ME===B)?'If you played now':`If ${fa} and ${fb} played now`}</h3><table class="rt"><tbody>`+hc.map(x=>rowT(x[0],x[1],x[2])).join('')+`</tbody></table><p class="spnote">Using the newest stats (through ${fmtShort(latestSnap().through)}) and the same rules as the card.</p></div>`;
  $('spBody').innerHTML=h;
}
/* ---------- update check: a banner when a newer card or newer stats are published ---------- */
const cardSig=(v,d)=>JSON.stringify([v,d.updated,(d.snapshots||[]).map(s=>s.through),d.pending,d.teams]);
const MYSIG=cardSig(VERSION.number,DATA); let lastCheck=0;
async function checkUpdate(){
  if(Date.now()-lastCheck<60000||!$('updBar').hidden) return; lastCheck=Date.now();
  try{
    const t=await (await fetch(location.pathname+'?u='+Date.now(),{cache:'no-store'})).text();
    const m=/const DATA = (\{.*?\});\nconst VERSION = \{number:'([^']+)'/s.exec(t); if(!m) return;
    const sig=cardSig(m[2],JSON.parse(m[1])); if(sig===MYSIG) return;
    $('updMsg').textContent=m[2]!==VERSION.number?'A new version of the Bar Card is available.':'Updated stats are available.';
    $('updBar').hidden=false;
  }catch(e){}
}
function saveState(){ try{ sessionStorage.setItem('cardState',JSON.stringify({night:$('night').value,matchup:$('matchup').value,home:$('homeTeam').value,away:$('awayTeam').value,p:PIDS.map(id=>$(id).value)})); }catch(e){} }
function restoreState(){
  let s=null; try{ s=JSON.parse(sessionStorage.getItem('cardState')||'null'); sessionStorage.removeItem('cardState'); }catch(e){} if(!s) return;
  const has=(el,v)=>[...el.options].some(o=>o.value===v);
  if(has($('night'),s.night)){ $('night').value=s.night; fillMatchups(); }
  if(has($('matchup'),s.matchup)) $('matchup').value=s.matchup;
  toggleCustom();
  if(has($('homeTeam'),s.home)) $('homeTeam').value=s.home; if(has($('awayTeam'),s.away)) $('awayTeam').value=s.away;
  setupLineup();
  PIDS.forEach((id,i)=>{ const v=(s.p||[])[i]; if(v&&v!=='__new'&&has($(id),v)){ $(id).value=v; $(id).dataset.prev=v; } });
}
function setMe(full){ ME=full; try{ full?localStorage.setItem('me',full):localStorage.removeItem('me') }catch(e){} $('meBtn').hidden=!(ME&&ST.players[ME]); const b=$('banner'); if(b) b.classList.toggle('tall',b.children.length>2&&!$('meBtn').hidden); }
function init(){
  drawBoard();
  const lg=DATA.league||{}; $('league').textContent=[lg.name,lg.season].filter(Boolean).join(' · ')+' ↗'; if(lg.url) $('league').href=lg.url; else $('league').removeAttribute('href');
  const fm=lg.format||{}; document.querySelectorAll('.fmt').forEach(e=>{e.textContent=fm.code||'';e.title=fm.name||'';e.hidden=!fm.code;});
  if(fm.code) $('fmtRule').textContent=`All 01 games are ${fm.code}: ${fm.name}.`;
  if(DATA.beta&&DATA.beta.on){ $('betaTag').hidden=false; $('betaNote').hidden=false;
    $('betaNote').textContent=`This is a beta. Please double-check anything that looks off and tell ${DATA.beta.contact}. Suggestions welcome too.`; }
  $('version').textContent=`Bar Card v${VERSION.number}${DATA.beta&&DATA.beta.on?' beta':''} · released ${fmtShort(VERSION.released)}, ${VERSION.released.slice(0,4)} · Handicap ${RULES.handicap} · Scoring ${RULES.scoring}`;
  fillNights(); fillMatchups();
  $('homeTeam').innerHTML=$('awayTeam').innerHTML=TEAMS.map(t=>`<option>${esc(t)}</option>`).join('');
  $('awayTeam').selectedIndex=1;
  setupLineup(); restoreState(); render(); loadBoards(true);
  setMe(ME&&ST.players[ME]?ME:null);
  $('meBtn').addEventListener('click',()=>{ if(ME) openStats(ME); });
  $('updBtn').addEventListener('click',()=>{ saveState(); location.replace(location.pathname+'?u='+Date.now()); });
  document.addEventListener('visibilitychange',()=>{ if(document.visibilityState==='visible'){ checkUpdate(); loadBoards(); } });
  window.addEventListener('pageshow',e=>{ if(e.persisted){ checkUpdate(); loadBoards(); } });
  setInterval(()=>{ if(document.visibilityState==='visible'){ checkUpdate(); loadBoards(); } },300000);
  $('spClose').addEventListener('click',closeStats);
  $('spBody').addEventListener('click',e=>{ const tr=e.target.closest('tr[data-wk]'); if(tr) openStats($('sheet').dataset.who,$('spCmp').value,+tr.dataset.wk,true); });
  $('sheet').addEventListener('click',e=>{ if(e.target===$('sheet')) closeStats(); });
  document.addEventListener('keydown',e=>{ if(e.key==='Escape'&&!$('sheet').hidden) closeStats(); });
  $('spMe').addEventListener('click',()=>{ const w=$('sheet').dataset.who; setMe(w); openStats(w,$('spCmp').value); });
  $('spCmp').addEventListener('change',()=>{ openStats($('sheet').dataset.who,$('spCmp').value); });
  document.addEventListener('click',e=>{const h=e.target.closest('a.hint'); if(!h) return; e.preventDefault(); $('rules').open=true; const r=$('optRule'); r.scrollIntoView({behavior:'smooth',block:'center'}); r.classList.add('flash'); setTimeout(()=>r.classList.remove('flash'),1600);});
  document.addEventListener('click',e=>{const b=e.target.closest('button.chartbtn'); if(!b) return; const k=b.dataset.chart; OPEN[k]=!OPEN[k];
    const wrap=b.nextElementSibling; wrap.hidden=!OPEN[k]; b.setAttribute('aria-expanded',OPEN[k]); b.textContent=(OPEN[k]?'Hide ':'Show ')+(k==='spots'?'spot chart':'marks chart');});
  $('night').addEventListener('change',()=>{fillMatchups();toggleCustom();setupLineup();render()});
  $('matchup').addEventListener('change',()=>{toggleCustom();setupLineup();render();
    const [h,a]=currentTeams(); try{const mine=localStorage.getItem('myTeam'); if(!mine||(mine!==h&&mine!==a)) localStorage.setItem('myTeam',h)}catch(e){}});
  for(const id of ['homeTeam','awayTeam']) $(id).addEventListener('change',()=>{setupLineup();render()});
  $('hswap').addEventListener('click',()=>swapSide('h')); $('aswap').addEventListener('click',()=>swapSide('a'));
  for(const id of PIDS){
    $(id).addEventListener('change',()=>{ if($(id).value==='__new'){ $(id).dataset.editing=''; openEditor(id,''); } else { $(id).dataset.prev=$(id).value; $(id+'edit').hidden=true; } render(); });
    $(id+'save').addEventListener('click',()=>saveEditor(id));
    $(id+'cancel').addEventListener('click',()=>{ $(id+'edit').hidden=true; if($(id).value==='__new'){ $(id).value=$(id).dataset.prev||$(id).options[0].value; } render(); });
    for(const f of ['name','tda','mpr']) $(id+f).addEventListener('keydown',e=>{ if(e.key==='Enter'){ e.preventDefault(); saveEditor(id); } });
    $(id+'stat').addEventListener('click',()=>{ const p=picked(id); if($(id+'stat').classList.contains('own')&&ST.players[nm(p.name)]){ openStats(nm(p.name)); return; } if($(id).value.startsWith('new:')){ $(id).dataset.editing=p.name; openEditor(id,p.name); } else if($(id+'stat').classList.contains('missing')){ $(id).value='__new'; $(id).dataset.editing=''; openEditor(id,nm(p.name)); render(); } });
  }
}
function applyTheme(t){ if(t) document.documentElement.setAttribute('data-theme',t); else document.documentElement.removeAttribute('data-theme');
  const dark=t?t==='dark':matchMedia('(prefers-color-scheme: dark)').matches; $('themeBtn').textContent=dark?'Light':'Dark'; }
let theme=null; try{theme=localStorage.getItem('theme')}catch(e){}
applyTheme(theme);
$('themeBtn').addEventListener('click',()=>{const dark=document.documentElement.getAttribute('data-theme')==='dark'||(!document.documentElement.getAttribute('data-theme')&&matchMedia('(prefers-color-scheme: dark)').matches);
  const t=dark?'light':'dark'; applyTheme(t); try{localStorage.setItem('theme',t)}catch(e){} });
function toggleCustom(){ $('customTeams').hidden=$('matchup').value!=='custom'; }
init(); openFromHash(); window.addEventListener('hashchange',openFromHash);
