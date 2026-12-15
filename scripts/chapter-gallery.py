import math, random
W,H=960,540
random.seed(7)
INK='#0d2633'; ACC='#0b6e85'; AQUA='#2db4c3'; BG='#edf5f6'; SOFT='#d2eaf0'; LIGHT='#f3fbfc'; RULE='#c8dce1'

def wave_path(y0, amp, freq, phase, h=H):
    pts=[]
    for x in range(-20, W+21, 12):
        y=y0+amp*math.sin(x/W*freq*2*math.pi+phase)+amp*0.35*math.sin(x/W*freq*5.3+phase*1.7)
        pts.append(f'{x},{y:.1f}')
    return f'M-20,{h} L'+' L'.join(pts)+f' L{W+20},{h} Z'

def tide():
    bands=''
    for i in range(7):
        y=250+i*42; op=0.10+i*0.11
        col=AQUA if i%2 else ACC
        bands+=f'<path d="{wave_path(y, 26-i*2, 1.1+i*0.15, i*0.9)}" fill="{col}" opacity="{min(op,0.9):.2f}"/>'
    return f'''<svg viewBox="0 0 {W} {H}"><defs><linearGradient id="tg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{INK}"/><stop offset="1" stop-color="#0a4a5c"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#tg)"/>{bands}</svg>''', 'dark'

def strata():
    bars=''; n=8; cur=3
    for i in range(n):
        y=70+i*50; w=180+((i*73)%5)*55; x=W-60-w
        on=(i+1)==cur
        fill=ACC if on else (SOFT if i+1>cur else '#a9d3dd')
        bars+=f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="17" fill="{fill}"/>'
        if on: bars+=f'<text x="{x+22}" y="{y+23}" font-family="Manrope Variable" font-weight="800" font-size="17" fill="{LIGHT}">0{cur}</text>'
    return f'<svg viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{BG}"/>{bars}</svg>', 'light'

def orbit():
    cx,cy=820,600; rings=''
    for i,r in enumerate(range(90,760,70)):
        rings+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{AQUA}" stroke-width="{1.4 if i!=3 else 2.2}" opacity="{0.22 if i!=3 else 0.8}"/>'
    a=math.radians(212); r=90+3*70
    dot=f'<circle cx="{cx+r*math.cos(a):.1f}" cy="{cy+r*math.sin(a):.1f}" r="11" fill="{AQUA}"/><circle cx="{cx+r*math.cos(a):.1f}" cy="{cy+r*math.sin(a):.1f}" r="24" fill="{AQUA}" opacity="0.18"/>'
    return f'<svg viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{INK}"/>{rings}{dot}</svg>', 'dark'

def halftone():
    dots=''
    for gx in range(0, W+1, 22):
        for gy in range(0, H+1, 22):
            t=max(0,(gx-W*0.38)/(W*0.62))*0.55+max(0,(gy-H*0.05)/H)*0.45
            t=t*max(0,(gx-W*0.38))/(W*0.62)*1.6
            r=min(9.5, t*11)
            if r>0.7: dots+=f'<circle cx="{gx}" cy="{gy}" r="{r:.1f}" fill="{ACC if r>6 else AQUA}" opacity="{0.35+min(r,9)/16:.2f}"/>'
    return f'<svg viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{BG}"/>{dots}</svg>', 'light'

def shards():
    polys=[ ((520,0),(960,0),(960,300),(700,180)), ((600,540),(960,160),(960,540)), ((480,540),(760,120),(860,540)),
            ((700,0),(900,0),(780,260)), ((620,250),(960,330),(800,540)) ]
    cols=[(ACC,0.9),(INK,0.85),(AQUA,0.55),(AQUA,0.35),(ACC,0.45)]
    s=''.join(f'<polygon points="{" ".join(f"{x},{y}" for x,y in p)}" fill="{c}" opacity="{o}"/>' for p,(c,o) in zip(polys,cols))
    return f'<svg viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{BG}"/>{s}</svg>', 'light'

def contour():
    cx,cy=740,290; s=''
    base=[random.uniform(0.82,1.18) for _ in range(9)]
    for k in range(13):
        R=40+k*34; pts=[]
        for j in range(0,361,6):
            a=math.radians(j); m=1+0.13*math.sin(3*a+k*0.35)+0.08*math.sin(5*a-k*0.5)
            pts.append(f'{cx+R*m*math.cos(a):.1f},{cy+R*m*0.82*math.sin(a):.1f}')
        s+=f'<path d="M{" L".join(pts)} Z" fill="none" stroke="{LIGHT}" stroke-width="1.3" opacity="{0.55-k*0.03:.2f}"/>'
    s+=f'<text x="{cx}" y="{cy+16}" text-anchor="middle" font-family="Manrope Variable" font-weight="800" font-size="44" fill="{LIGHT}">03</text>'
    return f'<svg viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{ACC}"/>{s}</svg>', 'dark'

designs=[('A','Maree','Valuri suprapuse, adâncime de culoare. Calm, mult spațiu pentru titlu.',tide,'left-top'),
 ('B','Straturi','Opt benzi, una pentru fiecare capitol. Cea curentă e plină: harta cursului, abstract.',strata,'left'),
 ('C','Orbită','Cercuri concentrice pe fond închis. Punctul înaintează pe orbită de la un capitol la altul.',orbit,'left'),
 ('D','Raster','Puncte care cresc spre colț, ca o imagine tipărită. Luminos și grafic.',halftone,'left'),
 ('E','Cristal','Forme geometrice translucide care se suprapun. Cel mai îndrăzneț.',shards,'left'),
 ('F','Curbe de nivel','Contururi ca pe o hartă de relief, cu numărul în centru.',contour,'left')]

cards=''
for code,name,desc,fn,pos in designs:
    svg,tone=fn()
    num='' if code in ('B','F') else '<div class="num">03</div>'
    cards+=f'''<figure><div class="slide {tone} {pos} d{code}">{svg}<div class="txt">{num}<h1>Reguli pentru date</h1><p>Cel mai important capitol al prelegerii.</p></div></div>
<figcaption><b>{code} · {name}</b><span>{desc}</span></figcaption></figure>'''

html=f'''<!DOCTYPE html><html lang="ro"><head><meta charset="utf-8"><title>Variante: slide de capitol</title>
<style>
@font-face{{font-family:'Manrope Variable';src:url('../../node_modules/@fontsource-variable/manrope/files/manrope-latin-ext-wght-normal.woff2') format('woff2');font-weight:200 800}}
@font-face{{font-family:'Manrope Variable';src:url('../../node_modules/@fontsource-variable/manrope/files/manrope-latin-wght-normal.woff2') format('woff2');font-weight:200 800}}
@font-face{{font-family:'Inter Variable';src:url('../../node_modules/@fontsource-variable/inter/files/inter-latin-ext-wght-normal.woff2') format('woff2');font-weight:100 900}}
@font-face{{font-family:'Inter Variable';src:url('../../node_modules/@fontsource-variable/inter/files/inter-latin-wght-normal.woff2') format('woff2');font-weight:100 900}}
body{{margin:0;background:#dfe9ec;font-family:'Inter Variable',system-ui,sans-serif;color:{INK};padding:40px 48px}}
header h2{{font-family:'Manrope Variable';margin:0 0 4px;font-size:26px}} header p{{margin:0 0 28px;color:#5e7985}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(520px,1fr));gap:36px 32px}}
figure{{margin:0}}
.slide{{position:relative;aspect-ratio:16/9;border-radius:10px;overflow:hidden;box-shadow:0 2px 4px rgb(13 38 51/.08),0 14px 34px rgb(13 38 51/.14);container-type:inline-size}}
.slide svg{{position:absolute;inset:0;width:100%;height:100%;display:block}}
.txt{{position:absolute;left:7%;top:50%;transform:translateY(-50%);width:46%}}
.left-top .txt{{top:13%;transform:none}}
h1{{font-family:'Manrope Variable';font-weight:750;font-size:6.4cqw;line-height:1.04;letter-spacing:-.02em;margin:0 0 1.4cqw}}
p{{margin:0;font-size:2.15cqw;line-height:1.4}}
.num{{font-family:'Manrope Variable';font-weight:800;font-size:1.7cqw;letter-spacing:.25em;margin-bottom:1.8cqw;display:flex;align-items:center;gap:1.2cqw}}
.num::after{{content:'';width:5cqw;height:2px;background:currentColor;opacity:.6}}
.dark h1{{color:{LIGHT}}} .dark p{{color:rgb(243 251 252/.78)}} .dark .num{{color:{AQUA}}}
.light h1{{color:{INK}}} .light p{{color:#2e4a58}} .light .num{{color:{ACC}}}
.dD .txt{{width:44%}}
.dE .txt{{width:40%}}
figcaption{{display:flex;flex-direction:column;gap:3px;margin-top:12px;font-size:14px}} figcaption b{{font-family:'Manrope Variable';font-size:16px}} figcaption span{{color:#5e7985}}
</style></head><body>
<header><h2>Slide de capitol: șase variante</h2><p>Același capitol, "03 · Reguli pentru date", în fiecare variantă. Spuneți litera aleasă.</p></header>
<div class="grid">{cards}</div></body></html>'''
open('/home/cristian/Projects/ai-intro/docs/design/chapter-slides.html','w').write(html)
print('ok')
