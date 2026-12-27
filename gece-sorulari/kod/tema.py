"""Urunden esinlenen arka planlar: SVG uretir"""
import random,math,base64,io
from PIL import Image
W,H=1080,1920
_mc={}
def tint(yol,c,mx):
    k=(yol,c,mx)
    if k not in _mc:
        a=Image.open(yol).split()[-1]; a.thumbnail((mx,mx),Image.LANCZOS); m=Image.new('RGBA',a.size,c); m.putalpha(a); b=io.BytesIO(); m.save(b,'PNG'); _mc[k]='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
    return _mc[k]
_sz={}
def mask(n,c,x,y,w,rot=0,op=.1,h=None,f=''):
    p=f'/tmp/claude-0/s/470583492637/scratchpad/mot/{n}.png'
    if n not in _sz: _sz[n]=Image.open(p).size
    hh=w*_sz[n][1]/_sz[n][0]
    if hh>w*1.15: k=w*1.15/hh; w*=k; hh*=k
    return f'<img src="{tint(p,c,1040 if w>400 else 300)}" style="position:absolute;left:{x-w/2:.0f}px;top:{y-hh/2:.0f}px;width:{w:.0f}px;transform:rotate({rot}deg);opacity:{op};{f}">'
def svg(s): return f'<svg style="position:absolute;inset:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{s}</svg>'
def motif(c,n,R): # dev motif + ince tekrar
    o=''; 
    for j in range(9):
        for i in range(5): o+=mask(n,c,(i+(j%2)*.5)*270,j*250-20,120,-14,.055)
    w,h=Image.open(f'/tmp/claude-0/s/470583492637/scratchpad/mot/{n}.png').size
    return o+mask(n,c,540,1430 if h<w*.62 else 930,1080 if h<w*.62 else 1180,-6,.10 if h<w*.62 else .13)
def motif_desen(c,n,R):
    return ''.join(mask(n,c,(i+(j%2)*.5)*360-20,j*300,250,-12,.11) for j in range(8) for i in range(4))
def hiz(c,n,R):
    s=''.join(f'<path d="M{x} 0h{w}l-520 1920h-{w}z" fill="{c}" opacity="{o}"/>' for x,w,o in((980,90,.10),(1110,34,.16),(1180,14,.22),(1230,150,.07),(420,20,.08)))
    q=54; s+=''.join(f'<rect x="{i*q}" y="{1920-q*(j+1)}" width="{q}" height="{q}" fill="{c}" opacity="{.13-.035*j}"/>' for i in range(20) for j in range(3) if (i+j)%2)
    s+=''.join(f'<rect x="{R.randint(-200,900)}" y="{R.randint(560,1350)}" width="{R.randint(160,620)}" height="{R.choice([2,3,5])}" fill="{c}" opacity="{R.uniform(.08,.2):.2f}"/>' for _ in range(22))
    return svg(s)+(mask(n,c,540,930,1040,-6,.10) if n is not None else '')
def pist(c,n,R):
    s=''.join(f'<path d="M-100 {1500+i*46} C 380 {1420+i*50}, 420 {560+i*30}, 1240 {430+i*44}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{o}"/>' for i,w,o in((0,4,.28),(1,60,.07),(3,60,.10),(5,60,.07),(6.6,4,.28)))
    s+=''.join(f'<rect x="{i*36}" y="{j*36}" width="36" height="36" fill="{c}" opacity="{.16-.045*j}"/>' for i in range(30) for j in range(3) if (i+j)%2)
    return svg(s)
def saha(c,n,R):
    s=''.join(f'<rect x="0" y="{i*160}" width="1080" height="80" fill="{c}" opacity=".05"/>' for i in range(12))
    s+=f'<g fill="none" stroke="{c}" stroke-width="5" opacity=".22"><rect x="50" y="-60" width="980" height="2040"/><path d="M50 960h980"/><circle cx="540" cy="960" r="300"/><path d="M230 -60v250h620v-250M390 190a160 110 0 0 0 300 0M230 1980v-250h620v250M390 1730a160 110 0 0 1 300 0"/></g><circle cx="540" cy="960" r="10" fill="{c}" opacity=".25"/>'
    return svg(s)+(mask(n,c,540,960,560,0,.10) if n is not None else '')
def dalga(c,n,R):
    s=''; r=120
    for j in range(20):
        for i in range(-1,6):
            x=(i+(j%2)*.5)*r*2; y=j*r*.5+840
            if y>2000: continue
            o=min(.17,.03+(y-840)/1100*.16); s+=f'<g opacity="{o:.2f}"><circle cx="{x}" cy="{y}" r="{r}" fill="var(--b2)"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r*k}" fill="none" stroke="{c}" stroke-width="6"/>' for k in(.98,.76,.54,.32))+'</g>'
    return svg(f'<circle cx="800" cy="500" r="250" fill="{c}" opacity=".10"/>'+s)
def cicek(c,n,R):
    p='M0 0C-26 -22 -22 -60 -6 -70L0 -60L6 -70C22 -60 26 -22 0 0Z'; s=''
    for _ in range(46):
        x,y=R.randint(0,1080),R.randint(0,1920); k=R.uniform(.5,1.5); a=R.randint(0,360); o=R.uniform(.12,.34)
        if R.random()<.45: s+=f'<g transform="translate({x} {y}) rotate({a}) scale({k:.2f})" fill="{c}" opacity="{o:.2f}">'+''.join(f'<path d="{p}" transform="rotate({72*q})"/>' for q in range(5))+'</g>'
        else: s+=f'<path d="{p}" transform="translate({x} {y}) rotate({a}) scale({k*.8:.2f})" fill="{c}" opacity="{o:.2f}"/>'
    return svg(f'<path d="M1120 120C860 200 760 330 640 560M900 205C880 320 900 400 960 520M-40 1500C160 1560 260 1700 330 1960" stroke="{c}" stroke-width="13" fill="none" opacity=".22" stroke-linecap="round"/>'+s)
def _sirt(R,y,a,st):
    pts=[(-20,y)]; x=-20
    while x<1120: x+=R.randint(int(st*.6),st); pts.append((x,y-R.randint(0,a)))
    return 'M'+'L'.join(f'{p[0]} {p[1]}' for p in pts)+'L1120 1920L-20 1920Z'
def dag(c,n,R): return svg(f'<circle cx="790" cy="560" r="170" fill="{c}" opacity=".12"/>'+''.join(f'<path d="{_sirt(R,y,a,s)}" fill="{c}" opacity="{o}"/>' for y,a,s,o in((1080,330,190,.09),(1330,280,170,.10),(1560,220,150,.12),(1770,120,120,.14))))
def col(c,n,R):
    s=f'<circle cx="540" cy="820" r="360" fill="{c}" opacity=".16"/>'
    for y,o in((1040,.10),(1220,.10),(1430,.12),(1640,.14)): d=R.choice([-1,1])*70; s+=f'<path d="M-10 {y+d}C250 {y-140},480 {y+130},700 {y}S1000 {y-90},1090 {y-d}V1930H-10Z" fill="{c}" opacity="{o}"/>'
    return svg(s)
def gece(c,n,R):
    s=f'<circle cx="540" cy="900" r="430" fill="#fff" opacity=".45"/><circle cx="540" cy="900" r="520" fill="#fff" opacity=".18"/>'+''.join(f'<circle cx="{R.randint(0,1080)}" cy="{R.randint(0,1900)}" r="{R.choice([2,3,4])}" fill="{c}" opacity=".35"/>' for _ in range(50))
    s+=''.join(f'<g fill="{c}" opacity="{o}"><rect x="{x}" y="{y}" width="{w}" height="70" rx="35"/><rect x="{x+90}" y="{y-44}" width="{w*.55:.0f}" height="90" rx="45"/></g>' for x,y,w,o in((-140,1190,560,.08),(720,1080,520,.08),(300,1460,640,.06),(-90,640,330,.06)))
    return svg(s)+(mask(n,c,540,900,620,-4,.17) if n is not None else '')
def ates(c,n,R):
    s=''
    for k,o in((0,.10),(1,.12),(2,.15)):
        d=f'M-20 1940V{1560+k*90}'; x=-20
        while x<1100:
            w=R.randint(70,150); t=R.randint(330,620)-k*120; y=1560+k*90; d+=f'C{x+w*.1} {y-t*.4},{x+w*.75} {y-t*.55},{x+w*.45} {y-t}C{x+w*1.15} {y-t*.55},{x+w*.8} {y-t*.2},{x+w} {y}'; x+=w
        s+=f'<path d="{d}V1940Z" fill="{c}" opacity="{o}"/>'
    return svg(s)+(mask(n,c,540,900,760,-6,.13) if n is not None else '')
def ag(c,n,R):
    cx,cy=930,240; N=16; s=''; A=[math.pi*2*i/N+.1 for i in range(N)]
    s+=''.join(f'<path d="M{cx} {cy}L{cx+2300*math.cos(a):.0f} {cy+2300*math.sin(a):.0f}"/>' for a in A)
    for k in range(1,15):
        r=k*k*6.5+k*50; d=''
        for i in range(N+1):
            a=A[i%N]; x,y=cx+r*math.cos(a),cy+r*math.sin(a)
            if i==0: d=f'M{x:.0f} {y:.0f}'
            else: b=(A[i-1]+(A[i%N] if i<N else A[0]+2*math.pi))/2; d+=f'Q{cx+r*.80*math.cos(b):.0f} {cy+r*.80*math.sin(b):.0f} {x:.0f} {y:.0f}'
        s+=f'<path d="{d}"/>'
    return svg(f'<g fill="none" stroke="{c}" stroke-width="3.5" opacity=".20">{s}</g>')+(mask(n,c,540,930,820,-6,.12) if n is not None else '')
def kilim(c,n,R):
    s=''
    def dm(x,y,r,o): return ''.join(f'<path d="M{x} {y-r*k}L{x+r*k*.72} {y}L{x} {y+r*k}L{x-r*k*.72} {y}Z" fill="{"none" if q%2 else c}" stroke="{c}" stroke-width="7" opacity="{o}"/>' for q,k in enumerate((1,.78,.5,.24)))
    for j in range(5): s+=dm(540,j*480,290,.085)+dm(0,j*480+240,290,.085)+dm(1080,j*480+240,290,.085)
    for y in(150,1830): s+=''.join(f'<path d="M{i*60} {y}l30 -34l30 34l-30 34z" fill="{c}" opacity=".20"/>' for i in range(18))+f'<path d="M0 {y-52}H1080M0 {y+52}H1080" stroke="{c}" stroke-width="7" opacity=".20"/>'
    return svg(s)
def tas(c,n,R):
    s=''
    for _ in range(420):
        x,y=R.randint(0,1080),R.randint(0,1920); d=abs((x-540)*.8+(y-960)*.5)/700
        if R.random()<d*.7+.15: continue
        r=R.choice([2,2,3,4]); s+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity="{R.uniform(.4,.95):.2f}"/>'
    for _ in range(16):
        x,y,k=R.randint(40,1040),R.choice([R.randint(60,230),R.randint(640,1560),R.randint(1710,1880)]),R.randint(18,58); s+=f'<path d="M{x} {y-k}Q{x} {y} {x+k} {y}Q{x} {y} {x} {y+k}Q{x} {y} {x-k} {y}Q{x} {y} {x} {y-k}Z" fill="#fff" opacity=".85"/>'
    return svg('<path d="M-100 1500L1180 300V760L-100 1960Z" fill="#fff" opacity=".22"/>'+s)+(mask(n,c,540,930,900,-8,.10) if n is not None else '')
def kis(c,n,R):
    s=''
    for _ in range(26):
        x,y,k,o=R.randint(0,1080),R.randint(0,1920),R.uniform(.35,1.5),R.uniform(.35,.9)
        s+=f'<g transform="translate({x} {y}) rotate({R.randint(0,60)}) scale({k:.2f})" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="{o:.2f}">'+''.join(f'<path d="M0 0V-46M0 -30l-12 -12M0 -30l12 -12M0 -16l-8 -8M0 -16l8 -8" fill="none" transform="rotate({60*q})"/>' for q in range(6))+'</g>'
    s+=''.join(f'<circle cx="{R.randint(0,1080)}" cy="{R.randint(0,1920)}" r="{R.randint(3,12)}" fill="#fff" opacity="{R.uniform(.3,.8):.2f}"/>' for _ in range(70))
    return svg(s+f'<path d="M-10 1720C260 1600,500 1760,760 1660S1040 1650,1090 1690V1930H-10Z" fill="#fff" opacity=".55"/>')
def yaz(c,n,R):
    s=''.join(f'<path d="M1080 0L{1080-2600*math.cos(a):.0f} {2600*math.sin(a):.0f}L{1080-2600*math.cos(a+.07):.0f} {2600*math.sin(a+.07):.0f}Z" fill="#fff" opacity=".26"/>' for a in [i*.14+.02 for i in range(12)])
    return svg(s+'<circle cx="1080" cy="0" r="330" fill="#fff" opacity=".5"/>')+(mask(n,c,540,930,900,-8,.10) if n is not None else '')
def kamuflaj(c,n,R):
    s=''
    for o in(.10,.13,.10):
        for _ in range(16):
            x,y=R.randint(-60,1140),R.randint(-60,1980); p=[]; N=9; 
            for i in range(N): a=2*math.pi*i/N; r=R.randint(60,190); p.append((x+r*1.5*math.cos(a),y+r*.62*math.sin(a)))
            d=''; 
            for i in range(N): a,b=p[i],p[(i+1)%N]; m=((a[0]+b[0])/2,(a[1]+b[1])/2); d+=(f'M{m[0]:.0f} {m[1]:.0f}' if i==0 else f'Q{a[0]:.0f} {a[1]:.0f} {m[0]:.0f} {m[1]:.0f}')
            d+=f'Q{p[0][0]:.0f} {p[0][1]:.0f} {(p[0][0]+p[1][0])/2:.0f} {(p[0][1]+p[1][1])/2:.0f}Z'; s+=f'<path d="{d}" fill="{c}" opacity="{o}"/>'
    return svg(s)
def kare(c,n,R):
    s=''
    for i in range(-1,8): x=i*180; s+=f'<rect x="{x}" width="72" height="1920" y="0" fill="{c}" opacity=".08"/><rect x="{x+110}" width="6" height="1920" fill="{c}" opacity=".18"/>'
    for i in range(-1,12): y=i*180; s+=f'<rect y="{y}" height="72" width="1080" fill="{c}" opacity=".08"/><rect y="{y+110}" height="6" width="1080" fill="{c}" opacity=".18"/>'
    return svg(s)
def serit(c,n,R):
    s=''.join(f'<path d="M{x} -10V1930" stroke="{"#fff" if o>.3 else c}" stroke-width="{w}" opacity="{o}"/>' for q,(x,w,o) in enumerate(((70,44,.55),(128,44,.10),(186,44,.55),(894,44,.55),(952,44,.10),(1010,44,.55))))
    return svg(s)+(mask(n,c,540,930,820,-8,.08) if n is not None else '')
def kemer(c,n,R):
    return svg(f'<path d="M90 1500V880a450 450 0 0 1 900 0V1500Z" fill="#fff" opacity=".34"/><path d="M170 1500V890a370 370 0 0 1 740 0V1500Z" fill="{c}" opacity=".06"/><rect y="1360" width="1080" height="560" fill="{c}" opacity=".05"/>')+(mask(n,c,540,880,560,0,.11) if n is not None else '')
def pencere(c,n,R):
    s=''.join(f'<path d="M{x} 380L{x+240} 300L{x+20} 1420L{x-220} 1500Z" fill="#fff" opacity=".34"/>' for x in(300,580,860))
    return svg(s+f'<rect y="1560" width="1080" height="360" fill="{c}" opacity=".06"/>')+(mask(n,c,540,930,900,-8,.09) if n is not None else '')
def yazi(c,n,R,t='ZAEE'):
    return ''.join(f'<div style="position:absolute;left:-60px;top:{i*236-40}px;width:1500px;font:800 250px/236px Inter;letter-spacing:-12px;color:transparent;-webkit-text-stroke:3px {c};opacity:.075;white-space:nowrap;transform:translateX({-90 if i%2 else 0}px)">{t} {t}</div>' for i in range(9))
def orman(c,n,R):
    s=''
    for y,k,o in((1180,1.5,.08),(1450,1.9,.10),(1760,2.3,.12)):
        x=-40
        while x<1140:
            w=R.randint(80,120)*k; h=w*2.2; s+=''.join(f'<path d="M{x} {y-h*q}L{x+w*.5*(1.25-q)} {y-h*q+h*.42}H{x-w*.5*(1.25-q)}Z" fill="{c}" opacity="{o}"/>' for q in(.4,.62,.84)); x+=w*.62
    return svg(s)+(mask(n,c,540,900,640,-4,.13) if n is not None else '')
def tapinak(c,n,R):
    return svg(f'<circle cx="540" cy="800" r="330" fill="{c}" opacity=".15"/><g fill="{c}" opacity=".15"><path d="M60 560Q540 640 1020 560L1000 640Q540 716 80 640Z"/><rect x="150" y="760" width="780" height="52"/><path d="M212 650h78l-18 960h-84zM868 650h-78l18 960h84z"/></g>')
def misir(c,n,R):
    return svg(f'<circle cx="820" cy="560" r="150" fill="{c}" opacity=".14"/><path d="M-160 1700L330 900L820 1700Z" fill="{c}" opacity=".10"/><path d="M330 900L820 1700H520Z" fill="{c}" opacity=".08"/><path d="M480 1700L860 1080L1240 1700Z" fill="{c}" opacity=".10"/><rect y="1700" width="1080" height="220" fill="{c}" opacity=".12"/>')+mask(n,c,540,880,820,-4,.15)
def piksel(c,n,R):
    s=''.join(f'<rect x="{x*30}" y="{y*30}" width="30" height="30" fill="{c}" opacity="{o:.2f}"/>' for x in range(36) for y in range(64) for o in [R.uniform(.02,.09)] if R.random()<.16)
    return svg(s+f'<rect y="1500" width="1080" height="8" fill="{c}" opacity=".35"/>'+''.join(f'<rect x="{R.randint(0,1060)}" y="{R.randint(1520,1570)}" width="{R.choice([14,28,40])}" height="7" fill="{c}" opacity=".3"/>' for _ in range(22)))+mask(n,c,540,900,980,0,.15)
