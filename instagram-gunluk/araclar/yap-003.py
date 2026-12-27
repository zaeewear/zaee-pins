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
KAY='' if 'reel' in sys.argv else h('kaydır',800,400,-3,50,9)+ok('M916 424 C945 416 975 415 1006 418 M985 401 L1008 418 L988 436',9)
P.append(('#e6e0d3',LG+t(64,136,960,"Üstüne<br>bir şey al",168)
 +s('kon0',-60,640,430,-5,2)+s('kap0',700,560,440,5,2)+s('pel1',235,470,590,0,3)+s('eko0',-50,1010,440,-6,5)+s('kad0',690,890,400,4,5)
 +h('annen haklıydı',660,170,-4,60)+KAY))
P.append(('#ebe5d6',pg(1)+t(64,140,960,"Battaniyeyi<br>evde bırak",120)+s('pel0',440,350,570,2,3)
 +ph('pel1',60,480,340,430,-4,'50% 20%','cover',2)+tp(160,460,-7)
 +h('yakası dik,<br>içi yumuşacık'.replace('içi','kendi'),95,940,-3,48)
 +l(64,1066,340,"İçine beyaz tişört, altına siyah jean.")
 +Z(bil(64,1172,340,'Oversize Premium Peluş Ceket','','1.999'))))
P.append(('#dfe2e4',pg(2)+t(64,140,960,"Desenli işte,<br>gerisi sade",120)+s('kad0',80,400,420,-3,3)+s('kad2',670,400,285,3,2)
 +h('kadife dokulu denim',590,352,-3,48)
 +l(620,1240,400,"Beyaz tişört ve yıpranmış jean yeter.")
 +Z(bil(64,1160,500,'Premium Kadife Dokulu Oversize Denim Ceket','','2.399,99'))))
P.append(('#e8dcd0',pg(3)+t(64,140,960,"Kapüşonu<br>tak, çık",120)+s('kap1',620,300,400,4,2)+s('kap0',70,430,405,-3,3)
 +h('çift yönlü fermuar',560,1070,-3,48)
 +l(620,1240,400,"Mavi jeanle kahverengi hep iyi durur.")
 +Z(bil(64,1218,540,'Oversize Kapüşonlu Fermuarlı Mont','','2.299'))))
P.append(('#ecdcdc',pg(4)+t(64,140,960,"Tişörtü de<br>içinde geliyor",120)+s('eko0',330,410,690,3,3)+s('ekg0',50,770,310,-5,4)
 +h('bu da grisi',90,700,-4,50)+h('beyaz tişört dikili',720,345,-3,46)
 +l(620,1215,400,"Düğmeleri aç, katman hazır.")
 +Z(bil(64,1165,480,'Ekose Oversize İç Tişört Detaylı Gömlek','','999,98'))))
P.append(('#dbe2e8',pg(5)+t(64,140,960,"Siyah, ama<br>dikişine bak",120)+s('kon0',80,395,400,-3,3)+s('kon1',680,330,280,3,2)
 +h('kontrast dikiş',440,440,-4,50)
 +l(620,1240,400,"Altına koyu baggy, takım gibi olur.")
 +Z(bil(64,1165,500,'Kontrast Dikiş Detaylı Oversize Fermuarlı Ceket','','2.699,99'))))
N=[('pel0',95,420,225,-3,1,40,430),('kad0',440,420,225,2,2,375,430),('kap0',785,420,215,3,3,715,430),('eko0',170,900,310,-3,4,105,870),('kon0',640,846,215,3,5,575,870)]
nb=''.join(h(str(n),a,b,-4,96,8) for *_,n,a,b in N)
P.append(('#e6e0d3',LG+t(64,136,960,"Hangisini<br>kapıp çıkıyorsun?",140)+''.join(s(k,x,y,w,r,3) for k,x,y,w,r,*_ in N)+nb
 +h('numaranı yaz, kombini bizden',64,1286,-1,46)+'<div class=ad style="right:64px;top:1290px">zaeegiyim.com.tr</div>'))
H='<meta charset=utf8><style>'+CSS+'</style>'+''.join(f'<div class=p style="background:{b}">{x}</div>' for b,x in P)
open('post.html','w').write(H)
subprocess.run(['node','cek.js'],check=True)
from PIL import Image
W=Image.new('RGB',(4*640,2*800),'#888')
for i in range(7): W.paste(Image.open(f'out/{i+1}.jpg').resize((632,790),Image.LANCZOS),(i%4*640,i//4*800))
W.save('t/out.jpg',quality=90)
