import sys,json; import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
F=json.load(open(os.path.join(HERE,'facts.json')))
HEAD='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif" font-size="12" role="img" aria-label="{aria}">\n  <rect width="{w}" height="{h}" fill="#ffffff"/>\n'
# ---------------- 1. weaker side win rate
def weaker():
    b=F['bins']; g=lambda k,v: b[f'{k}|{v}']
    o=HEAD.format(w=760,h=414,aria='The bigger the skill gap, the less often the weaker side wins')
    o+='  <text x="40" y="30" font-size="16" fill="#1f2328">The bigger the skill gap, the less often the weaker side wins</text>\n'
    o+='  <text x="40" y="52" fill="#59636e">Share of legs won by the weaker side, Wednesday Summer/Fall 2026 (all 18 weeks), handicaps included</text>\n\n'
    def panel(x0,x1,title,items,xs,xlabel,kind):
        s=f'  <text x="{x0}" y="80" font-size="13" fill="#1f2328">{title}</text>\n'
        s+=f'  <line x1="{x0}" x2="{x1}" y1="129.3" y2="129.3" stroke="#8c959f" stroke-dasharray="4 3"/>\n'
        for (lab,key),x in zip(items,xs):
            won,n=g(kind,key); pct=100*won/n; h=max(1,round(pct*3.3333,1)); y=round(296-h,1)
            col='#cf222e' if pct<=35 else '#afb8c1'
            s+=f'  <rect x="{x}" y="{y}" width="49.5" height="{h}" fill="{col}"><title>{title.split(" ·")[0]}, gap {lab}: weaker side won {won} of {n} legs ({round(pct)}%)</title></rect>\n'
        s+='  <g text-anchor="middle" fill="#1f2328">\n'
        for (lab,key),x in zip(items,xs):
            won,n=g(kind,key); pct=100*won/n; h=max(1,round(pct*3.3333,1)); ty=round(296-h-(15.5 if pct>5 else 6),1)
            s+=f'    <text x="{x+24.75}" y="{ty}">{round(pct)}%</text>\n'
        s+='  </g>\n  <g text-anchor="middle" fill="#59636e">\n'
        for (lab,key),x in zip(items,xs):
            won,n=g(kind,key); s+=f'    <text x="{x+24.75}" y="314">{lab}</text><text x="{x+24.75}" y="330" font-size="11">{n} legs</text>\n'
        s+=f'  </g>\n  <line x1="{x0}" x2="{x1}" y1="296" y2="296" stroke="#59636e"/>\n  <text x="{(x0+x1)/2}" y="354" text-anchor="middle" fill="#1f2328">{xlabel}</text>\n\n'
        return s
    o+=panel(40,370,'501 · by 3DA gap',[('under 4','under 4'),('4–8','4-8'),('8–14','8-14'),('14+','14+')],[56.5,139,221.5,304],"Gap between the two sides' season 3DA (points)",'501')
    o+=panel(420,750,'Cricket · by MPR gap',[('under 0.2','under 0.2'),('0.2–0.4','0.2-0.4'),('0.4–0.7','0.4-0.7'),('0.7+','0.7+')],[436.5,519,601.5,684],"Gap between the two teams' season MPR (marks per round)",'cricket')
    o+='  <text x="750" y="123" text-anchor="end" fill="#59636e">fair = 50%</text>\n  <rect x="40" y="372" width="10" height="10" fill="#cf222e"/>\n  <text x="56" y="381" font-size="11" fill="#59636e">Red: the weaker side won about a third of the legs or fewer.</text>\n  <text x="40" y="402" font-size="11" fill="#59636e">A side is a player in singles and a team in doubles; the gap is between the two sides\' season averages.</text>\n</svg>\n'
    return o
# ---------------- 2. winners by group
def winners():
    groups=[('ADA MOTW (actual)',[0,0,18]),('Personal part only',[4,7,7]),('Scoring v2',[3,1,14])]
    o=HEAD.format(w=720,h=384,aria="Wednesday weekly winners by rating group: the ADA's actual Member of the Week results for all 18 weeks, the personal part alone, and Scoring v2")
    o+='  <text x="20" y="28" font-size="16" fill="#1f2328">Who wins Player of the Week, by rating group</text>\n'
    o+='  <text x="20" y="48" fill="#59636e">Wednesday Summer/Fall 2026, weeks 1–18. The ADA\'s actual winners, then the same weeks rescored.</text>\n\n'
    o+='  <g font-size="11" fill="#1f2328">\n    <text x="20" y="72" fill="#59636e">Rating that week:</text>\n    <rect x="130" y="62" width="11" height="11" fill="#e0a030"/><text x="145" y="72">13 or less (30% of player-nights)</text>\n    <rect x="345" y="62" width="11" height="11" fill="#5b8def"/><text x="360" y="72">14–15 (19%)</text>\n    <rect x="450" y="62" width="11" height="11" fill="#3ba55c"/><text x="465" y="72">16 or more (51%)</text>\n  </g>\n\n'
    PX=10; base=290
    o+='  <g stroke="#d0d7de">\n'+''.join(f'    <line x1="50" x2="690" y1="{base-PX*v}" y2="{base-PX*v}"/>\n' for v in (5,10,15))+'  </g>\n'
    o+='  <g font-size="10" fill="#59636e" text-anchor="end">\n'+''.join(f'    <text x="44" y="{base-PX*v+4}">{v}</text>\n' for v in (0,5,10,15))+'  </g>\n\n'
    cols=['#e0a030','#5b8def','#3ba55c']; x0s=[110,310,510]
    for (name,vals),x0 in zip(groups,x0s):
        for i,v in enumerate(vals):
            x=x0+42*i; h=PX*v
            if name.startswith('ADA'):
                extra=' fill-opacity="0.6" stroke="#3ba55c" stroke-dasharray="3 2"' if v>0 else ''
                if v>0: o+=f'  <rect x="{x}" y="{base-h}" width="34" height="{h}" fill="{cols[i]}"{extra}><title>ADA MOTW, weeks 1–18: {["lower","middle","higher"][i]} group {v} of 18 weeks</title></rect>\n'
            elif v>0: o+=f'  <rect x="{x}" y="{base-h}" width="34" height="{h}" fill="{cols[i]}"><title>{name}: {["lower","middle","higher"][i]} group {v} of 18 weeks</title></rect>\n'
            o+=f'  <text x="{x+17}" y="{base-h-6}" text-anchor="middle" fill="#1f2328">{v}</text>\n'
        o+=f'  <text x="{x0+59}" y="{base+22}" text-anchor="middle" fill="#1f2328">{name}</text>\n  <text x="{x0+59}" y="{base+37}" text-anchor="middle" font-size="11" fill="#59636e">18 weeks</text>\n\n'
    o+=f'  <line x1="50" x2="690" y1="{base}" y2="{base}" stroke="#59636e"/>\n'
    o+='  <text x="20" y="356" font-size="11" fill="#59636e">ADA MOTW: the weekly winner was rated 16 or higher in all 18 weeks (7 different winners; Bleu Patino six times).</text>\n  <text x="20" y="372" font-size="11" fill="#59636e">Scoring v2: 12 different winners. The personal part alone: 14 different winners.</text>\n</svg>\n'
    return o
# ---------------- 3. parts for six players
def parts():
    six=[('Bleu Patino','57.0',[234,11,17,22,98]),('Nathan Markham','58.7',[242,11,16,22,85]),('Larry Shattuck Jr.','50.6',[254,5,8,17,87]),('April Lapthorne','37.4',[278,0,1,11,72]),('Beth Davis','39.0',[255,0,3,6,57]),('Kurt Schmelzel','36.5',[257,0,1,6,50])]
    totals=[382,376,372,361,320,315]
    o=HEAD.format(w=720,h=330,aria='Average Wednesday night score by part for six players')
    o+='  <text x="20" y="28" font-size="16" fill="#1f2328">Where an average night\'s points come from (Scoring v2)</text>\n  <text x="20" y="48" fill="#59636e">Wednesday Summer/Fall 2026, all 18 weeks, points per 100 turns. Personal achievement is about the same for everyone.</text>\n\n'
    o+='  <g font-size="11" fill="#1f2328">\n    <rect x="180" y="62" width="11" height="11" fill="#4c72b0"/><text x="195" y="72">Personal achievement</text>\n    <rect x="325" y="62" width="11" height="11" fill="#8172b3"/><text x="340" y="72">Skill</text>\n    <rect x="385" y="62" width="11" height="11" fill="#dd8452"/><text x="400" y="72">Big shots</text>\n    <rect x="470" y="62" width="11" height="11" fill="#55a868"/><text x="485" y="72">Finishing</text>\n    <rect x="555" y="62" width="11" height="11" fill="#c44e52"/><text x="570" y="72">Winning</text>\n  </g>\n\n  <g font-size="12" fill="#1f2328">\n'
    colors=['#4c72b0','#8172b3','#dd8452','#55a868','#c44e52']
    for i,((name,tda,p),tot) in enumerate(zip(six,totals)):
        y=90+36*i; o+=f'    <text x="20" y="{y+16}">{name}</text><text x="126" y="{y+16}" fill="#59636e" font-size="11" text-anchor="start">{tda} 3DA</text>\n    '
        x=180.0
        for c,v in zip(colors,p):
            w=round(v*1.2,1)
            if w>0: o+=f'<rect x="{round(x,1)}" y="{y}" width="{w}" height="22" fill="{c}"/>'
            x+=v*1.2
        o+=f'\n    <text x="{round(x+6)}" y="{y+16}">{tot}</text>\n\n'
    o+='  </g>\n  <line x1="180" x2="180" y1="84" y2="300" stroke="#59636e"/>\n  <g font-size="10" fill="#59636e" text-anchor="middle">\n    <text x="180" y="316">0</text><text x="300" y="316">100</text><text x="420" y="316">200</text><text x="540" y="316">300</text><text x="660" y="316">400</text>\n  </g>\n</svg>\n'
    return o
OUT=os.path.join(HERE,'out','docs','img'); os.makedirs(OUT,exist_ok=True)
for fn,fnc in (('weaker_side_win_rate.svg',weaker),('potw_winners_by_group.svg',winners),('potw_parts_wednesday.svg',parts)):
    open(os.path.join(OUT,fn),'w',encoding='utf-8').write(fnc())
print('written')
