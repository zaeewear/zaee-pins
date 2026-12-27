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
P.append(('#dfe5ea',LG+t(64,136,960,"Hangi hoodie<br>senin tarzın?",150)
 +s('bas1',-90,560,470,-7,2)+s('zsb0',690,570,470,7,2)+s('sha0',300,440,480,0,3)+s('clb0',20,850,400,-4,5)+s('scu0',640,840,410,4,5)
 +h('beş hoodie, beş ayrı kafa',70,446,-3,42)+h('kaydır',800,440,-3,50,9)+ok('M916 464 C945 456 975 455 1006 458 M985 441 L1008 458 L988 476',9)))
P.append(('#e9e6df',pg(1)+t(64,140,960,"Kulübe<br>hoş geldin",120)+s('clb0',400,330,640,2,3)
 +ph('clb3',56,470,350,450,-4,'50% 30%','cover',2)+tp(160,450,-7)
 +h('ikili giyince<br>daha güzel',110,952,-3,46)
 +l(64,1072,340,"Gri hoodie, gri eşofman, beyaz sneaker.")
 +Z(bil(64,1176,340,'ZAEE Club Baskılı Oversize Hoodie','','1.099,99'))))
P.append(('#ecdcd3',pg(2)+t(64,140,960,"Konuşmasan da<br>sırtın anlatır",120)+s('zsb2',50,420,620,-2,3)
 +ph('zsb1',690,440,320,430,4,'50% 20%','cover',2)+tp(780,420,6)
 +h('önü küçük logo',720,905,-3,48)
 +l(700,1010,320,"Altından beyaz tişört görünsün, jean koyu kalsın.")
 +Z(bil(700,1142,320,'ZS Sırt Baskılı Premium Oversize Hoodie','','1.099'))))
P.append(('#e3e6dd',pg(3)+t(64,140,960,"Önü de nakış,<br>arkası da",120)+s('sha3',600,400,405,4,2)+s('sha0',90,410,420,-3,3)
 +h('ön',80,500,-4,50)+h('arka',935,375,3,50)
 +l(620,1226,400,"Gri yıkamalı jeanle giy, çizgiler öne çıksın.")
 +Z(bil(64,1218,520,'Premium Nakışlı Shadow Zip Hoodie','','1.549'))))
P.append(('#eddfdd',pg(4)+t(64,140,960,"Tepeden<br>tırnağa mürdüm",120)+s('scu0',90,440,425,-3,2)+s('scu3',680,330,300,3,3)
 +h('çift yönlü fermuar',370,432,-3,46)
 +l(620,1240,400,"Aynı tonda eşofmanla takım gibi dursun.")
 +Z(bil(64,1218,520,'Scuba Oversize Double Zip Hoodie','','1.799,99'))))
P.append(('#dde4ec',pg(5)+t(64,140,960,"Bazen en iyisi<br>düz olanı",120)+s('bas0',430,360,600,2,3)
 +ph('bas3',56,470,340,440,-4,'50% 12%','115%',2)+tp(155,450,-7)
 +h('gece mavi',130,945,-3,50)
 +l(64,1040,340,"Gri eşofman altıyla giy, üstüne düşünme.")
 +Z(bil(64,1160,340,'Basic Oversize Hoodie','','1.049'))))
N=[('clb0',85,412,235,-3,1,40,430),('zsb2',430,412,235,2,2,375,430),('sha0',775,412,235,3,3,715,430),('scu0',245,846,222,-3,4,175,870),('bas0',620,846,222,3,5,555,870)]
nb=''.join(h(str(n),a,b,-4,96,8) for *_,n,a,b in N)
P.append(('#dfe5ea',LG+t(64,136,960,"Sen<br>hangisisin?",150)+''.join(s(k,x,y,w,r,3) for k,x,y,w,r,*_ in N)+nb
 +h('numaranı yaz, kombini bizden',64,1276+10,-1,46)+'<div class=ad style="right:64px;top:1290px">zaeegiyim.com.tr</div>'))
H='<meta charset=utf8><style>'+CSS+'</style>'+''.join(f'<div class=p style="background:{b}">{x}</div>' for b,x in P)
open('post.html','w').write(H)
subprocess.run(['node','cek.js'],check=True)
from PIL import Image
W=Image.new('RGB',(4*640,2*800),'#888')
for i in range(7): W.paste(Image.open(f'out/{i+1}.jpg').resize((632,790),Image.LANCZOS),(i%4*640,i//4*800))
W.save('t/out.jpg',quality=90)
