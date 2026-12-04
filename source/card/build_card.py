"""Builds the Bar Card and the weekly report.
  python build_card.py   -> ../../index.html            (the Bar Card page GitHub Pages serves)
                         -> ../report/index.html         (the weekly report page)
The card is put together from small files so each change only touches a small file:
  bar_card_template.html  page layout, rules text, VERSION and the handicap math (tested by test_calc.js)
  card.css                styles               -> replaces /*CSS*/
  card.js                 everything the page does (stats panel, swap, update banner...) -> /*APP*/
  data.json               stats snapshots, schedule, subs, settings (rewritten by the weekly update)
  teams.json              team rosters and captains (edit by hand when a captain or roster changes)
The report is report_template.html with ../report/weeks.json (written by the weekly update) in place of /*WEEKS*/.
Run by .github/workflows/build-card.yml on every push to source/card or source/report.
"""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
R=lambda *p: open(os.path.join(HERE,*p),encoding='utf-8').read()

def load_data():
    """data.json with the rosters from teams.json added (the card, the audit and the weekly update all use this)."""
    d=json.loads(R('data.json')); d['teams']=json.loads(R('teams.json'))['teams']; return d

def build():
    t=R('bar_card_template.html').replace('/*CSS*/',R('card.css'),1).replace('/*APP*/',R('card.js'),1)
    body=t.replace('/*DATA*/',json.dumps(load_data(),separators=(',',':'),ensure_ascii=False),1).replace('<meta charset="utf-8">\n','',1)
    body=body.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
    i=body.index('<main>')
    head=('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
     '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
     '<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}</style>\n')
    out=os.path.join(HERE,'..','..','index.html')
    open(out,'w',encoding='utf-8').write(head+body[:i]+'</head>\n<body>\n'+body[i:]+'\n</body>\n</html>\n')
    print('wrote',os.path.normpath(out))
    rep=R('..','report','report_template.html').replace('/*WEEKS*/',R('..','report','weeks.json').strip(),1)
    out=os.path.join(HERE,'..','report','index.html')
    open(out,'w',encoding='utf-8').write(rep)
    print('wrote',os.path.normpath(out))

if __name__=='__main__':
    build()
