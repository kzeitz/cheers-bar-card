// node test_calc.js  -> checks the handicap math against known workbook results
const fs=require('fs'),path=require('path');
const t=fs.readFileSync(path.join(__dirname,'bar_card_template.html'),'utf8');
const data=JSON.parse(fs.readFileSync(path.join(__dirname,'data.json'),'utf8'));
eval(t.split('/* ---------- pure calculation')[1].split('/* ---------- end pure')[0].replace(/^[^\n]*\n/,''));
const S=data.settings, ps=playerStats(snapshotFor(data,'2026-11-30'));
const L=['Zeitz, K','Dirks, J','Cordrey, S','Rensch, S'].map(n=>resolve(n,ps,null));
const r=computeMatch(L,S), got=r.games.map(g=>g.start).join(',');
// 501 doubles: 501 x 42.28/45.00 = 470.7 -> 2 Nips 1 Tip (away) start at 471
// cricket: 21 x (1 - 1.63/1.70) = 0.86 -> 1 free mark to the home team (180 Proof)
// cap: a 30 v 60 singles would be 250.5 -> capped at 326
const cap=start01(30,60,S);
// ALPR (display only): 3DA/4 + 1.75 x MPR + 1, rounded: 50.10 & 1.85 -> 16.76; 54.80 & 2.40 -> 18.9; 52.44 & 1.89 -> 17.4 (18 with the old 1.25); missing stats -> none
const al=[alpr(50.10,1.85),alpr(54.80,2.40),alpr(null,1.9),alpr(52.44,1.89)].join();
console.log(got==='433,485,413,461'&&r.start01===471&&r.spotTo==='away'&&r.marks===1&&r.marksTo==='home'&&cap===326&&al==='17,19,,17'?'PASS':'FAIL', got, 'doubles', r.start01, r.spotTo, 'marks', r.marks, 'cap', cap, 'alpr', al);
