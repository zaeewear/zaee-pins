import subprocess
import os,sys
CSS='''@font-face{font-family:B;src:url(fonts/b.ttf);font-weight:200 800;font-stretch:75% 100%}@font-face{font-family:C;src:url(fonts/c.ttf);font-weight:400 700}@font-face{font-family:I;src:url(fonts/i.ttf);font-weight:400 700;font-stretch:75% 100%}
*{box-sizing:border-box;margin:0}body{width:1080px}
.p{position:relative;width:1080px;height:1350px;overflow:hidden;color:#1c1b19;isolation:isolate}
.p:after{content:"";position:absolute;inset:0;background:url(paper.png);mix-blend-mode:multiply;z-index:0;opacity:.9}
.p>*{position:absolute;z-index:1}
h1{font:800 84px/.93 B;font-stretch:75%;letter-spacing:-.022em}
.st{filter:drop-shadow(0 2px 2px #0003) drop-shadow(0 16px 18px #0003)}
.h{font:600 46px/1 C;color:#2a3f9d}
.l{font:500 27px/1.42 I}
.ad{font:700 31px/1.2 I;letter-spacing:-.01em}.fi{font:800 62px/1 B;font-stretch:75%;letter-spacing:-.01em;white-space:nowrap}.fi small{font-size:34px}
.ph{background:#fbfaf6;padding:14px;box-shadow:0 1px 2px #0003,0 14px 22px #00000030}.ph i{display:block;width:100%;height:100%;background-size:cover}
.tp{width:150px;height:42px;background:#e9dfbfd0;box-shadow:0 1px 3px #0002;clip-path:polygon(0 0,2% 20%,0 40%,2% 60%,0 80%,1% 100%,99% 100%,100% 80%,98% 60%,100% 40%,98% 20%,100% 0)}
.lg{height:38px;mix-blend-mode:multiply}.pg{font:600 25px/1 I}
svg{overflow:visible}svg path{fill:none;stroke:#2a3f9d;stroke-width:4.5;stroke-linecap:round;stroke-linejoin:round}'''
def s(k,x,y,w,r=0,z=1,f=''): return f'<img class=st src="st/{k}.png" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);z-index:{z};{f}">'
def h(t,x,y,r=-3,sz=46,z=6): return f'<div class=h style="left:{x}px;top:{y}px;transform:rotate({r}deg);font-size:{sz}px;z-index:{z};white-space:nowrap">{t}</div>'
def ok(d,z=6): return f'<svg style="left:0;top:0;z-index:{z}" width=1080 height=1350><path d="{d}"/></svg>'
def ph(k,x,y,w,hh,r,pos='center',sz='cover',z=2): return f'<div class=ph style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;transform:rotate({r}deg);z-index:{z}"><i style="background-image:url(t/{k}.jpg);background-position:{pos};background-size:{sz}"></i></div>'
def tp(x,y,r,z=7): return f'<div class=tp style="left:{x}px;top:{y}px;transform:rotate({r}deg);z-index:{z}"></div>'
def t(x,y,w,txt,sz=84,z=5): return f'<h1 style="left:{x}px;top:{y}px;width:{w}px;font-size:{sz}px;z-index:{z}">{txt}</h1>'
def bil(x,y,w,ad,renk,fi,z=6): 
  a,_,b=fi.partition(',');return f'<div style="left:{x}px;top:{y}px;width:{w}px;z-index:{z}"><div class=ad>{ad}</div><div class=l style="margin:4px 0 14px">{renk}</div><div class=fi>{a}{"<small>,"+b+"</small>" if b else ""} <small>TL</small></div></div>'
def l(x,y,w,txt,z=6): return f'<div class=l style="left:{x}px;top:{y}px;width:{w}px;z-index:{z}">{txt}</div>'
LG='<img class=lg src="t/logo.png" style="left:64px;top:60px;z-index:8">'
def pg(n): return LG+f'<div class=pg style="right:64px;top:66px;z-index:8">{n}/5</div>'
P=[]
Z=lambda q:q.replace('margin:4px 0 14px','margin:0 0 10px;height:0')
P.append(('#f3ede1',LG+t(64,136,960,"ZAEE’de keşfetmen<br>gereken 5 parça",134)
 +s('kumb0',30,520,330,-5,2)+s('jean1',745,560,345,5,2)+s('mot0',330,425,470,1,3)+s('tri0',-45,905,500,-6,5)+s('zip3',590,850,480,6,5)
 +h('bu aralar favorilerimiz',70,424,-3,50)+h('kaydır',800,440,-3,50,9)+ok('M916 464 C945 456 975 455 1006 458 M985 441 L1008 458 L988 476',9)))
P.append(('#e8eae6',pg(1)+s('zip0',395,250,690,0,2)+t(64,140,800,"Dikişini saklamayan<br>hoodie",104)
 +ph('zip2',60,560,330,430,-4,'50% 22%','205%',3)+tp(150,540,-8)
 +h('kontrast hat, koldan<br>gövdeye iniyor',70,408,-3,44)+ok('M386 470 C440 472 486 500 516 552 M492 542 L518 556 L521 526')
 +l(64,1030,330,"İçine düz beyaz tişört, altına gri baggy. Bu kadar.")
 +Z(bil(64,1142,330,'Kontrast Dikiş Detaylı Oversize Zip Hoodie','','1.399,99'))))
P.append(('#eedfd8',pg(2)+t(64,140,960,"Yakası açık da güzel,<br>kapalı da",104)
 +s('tri3',690,300,322,2,3)+s('tri0',18,480,640,-5,2)
 +h('fermuarı yarıda bırak',330,412,-3,48)+ok('M700 440 C745 446 790 452 838 478 M812 478 L841 480 L829 454')
 +l(64,1080,480,"Koyu jeanle dene, altından beyaz tişörtün ucu görünsün.")
 +Z(bil(64,1184,560,'Yarım Fermuarlı Premium Triko Kazak','','1.199,99'))))
P.append(('#ebe4d9',pg(3)+s('mot0',420,345,640,2,3)+t(64,140,960,"Önden sakin,<br>arkadan konuşkan",104)
 +ph('mot3',56,410,350,500,-4,'4% 35%','210%',2).replace('mot3.jpg','mot2.jpg')+tp(160,392,-6)
 +h('önü böyle',140,938,-3,48)
 +l(64,1030,350,"Açık renk bol jeanle giy, sırtı öne çıksın.")
 +Z(bil(64,1142,370,'Motorsport Yıkamalı Oversize Hoodie','','1.399'))))
P.append(('#e0e7ea',pg(4)+t(64,140,960,"Paçası ayakkabının<br>üstüne düşen jean",104)
 +s('jean3',372,440,356,2,2)+s('jean1',36,392,375,-3,3)+s('jean2',748,410,284,3,3)
 +h('ön',190,345,-3,50)+h('arka',515,390,-3,50)+h('yan',880,362,3,50)
 +Z(bil(64,1218,560,'SPR. Ekstra Baggy Kalıp Pantolon','','1.199')).replace('width:560px','width:560px')
 +l(620,1226,400,"Üstü sade tut, şekli pantolon versin.")))
P.append(('#eee6d6',pg(5)+s('kum3',590,350,420,3,3)+s('kumb0',262,430,400,-4,2)+t(64,140,960,"Kumaş pantolonu<br>sneaker’la giy",104)
 +h('buğday',84,640,-4,50)+ok('M210 672 C250 672 285 684 322 712 M296 710 L325 714 L318 686')+h('çikolata',905,1000,-4,48)
 +l(64,1030,270,"Üstüne triko, altına beyaz sneaker.")
 +Z(bil(64,1160,260,'Baggy Kumaş Pantolon','','959,99'))))
N=[('zip3',40,440,330,-4,1,48,412),('tri0',372,452,340,3,2,378,412),('mot0',785,440,232,3,3,735,412),('jean1',235,820,215,-4,4,175,870),('kum3',630,835,200,4,5,565,870)]
nb=''.join(h(str(n),a,b,-4,96,8) for *_,n,a,b in N)
P.append(('#f3ede1',LG+t(64,136,960,"Sen hangisini<br>seçerdin?",134)+''.join(s(k,x,y,w,r,3) for k,x,y,w,r,*_ in N)+nb
 +h('numarasını yorumlara bırak',64,1276,-1,52)+'<div class=ad style="right:64px;top:1288px">zaeegiyim.com.tr</div>'))
H='<meta charset=utf8><style>'+CSS+'</style>'+''.join(f'<div class=p style="background:{b}">{x}</div>' for b,x in P)
open('post.html','w').write(H)
subprocess.run(['node','cek.js'],check=True)
from PIL import Image
W=Image.new('RGB',(4*640,2*800),'#888')
for i in range(7): W.paste(Image.open(f'out/{i+1}.jpg').resize((632,790),Image.LANCZOS),(i%4*640,i//4*800))
W.save('t/out.jpg',quality=90)
