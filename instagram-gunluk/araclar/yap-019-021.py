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
SET=[a for a in sys.argv[1:] if a!='reel'][0]
def num(N): return ''.join(s(k,x,y,w,r,3)+h(str(i+1),a,b,-4,96,8) for i,(k,x,y,w,r,a,b) in enumerate(N))
SON='<div class=ad style="right:64px;top:1290px">zaeegiyim.com.tr</div>'
BASLIK=lambda x,sz=120:t(64,140,960,x,sz)
from PIL import Image as I_
def H_(k,x,y,hh,r=0,z=3): 
 a=I_.open(f'st/{k}.png');return s(k,x,y,round(hh*a.width/a.height),r,z)
def A(ad,fi,w=540): 
 a,_,b=fi.partition(',');return f'<div style="left:64px;bottom:54px;width:{w}px;z-index:6"><div class=ad style="margin-bottom:10px">{ad}</div><div class=fi>{a}{"<small>,"+b+"</small>" if b else ""} <small>TL</small></div></div>'
def L(txt): return f'<div class=l style="left:640px;bottom:54px;width:376px;z-index:6">{txt}</div>'
def KY(y): return '' if not KAY else f'<div style="left:0;top:{y-400}px;z-index:9">'+h('kaydır',800,400,-3,50,9).replace('class=h style="','class=h style="position:absolute;')+ok('M916 424 C945 416 975 415 1006 418 M985 401 L1008 418 L988 436',9).replace('style="','style="position:absolute;')+'</div>'

def T2(x,y=900,sz=128): return t(64,y,960,x,sz)
def SG(x,y,sz=96): return f'<h1 style="right:64px;top:{y}px;width:{x[1]}px;font-size:{sz}px;z-index:5;text-align:right">{x[0]}</h1>'
def yl(*p): return ''.join(ok(f'M{x} {y-r} L{x+r*.6:.0f} {y+r*.8:.0f} L{x-r*.95:.0f} {y-r*.3:.0f} L{x+r*.95:.0f} {y-r*.3:.0f} L{x-r*.6:.0f} {y+r*.8:.0f} Z',1) for x,y,r in p)

TB=lambda x,y,sz,r=False: f'<h1 style="{"right" if r else "left"}:64px;top:{y}px;font-size:{sz}px;z-index:5;{"text-align:right" if r else ""}">{x}</h1>'
def AR(ad,fi,w=560):
 return A(ad,fi,w).replace('left:64px','right:64px;text-align:right')
def pn(n,N): return pg(n).replace('/5','/'+str(N))
def s5(a): return num([(k,x,y,w,r,nx,ny) for k,(x,y,w,r,nx,ny) in a])+SON
if SET=='019':
 P.append(('#dcdfe3',LG+TB("Sırtı desenli hoodie<br>mi arıyorsun?",140,140)+H_('al0',-30,490,930,-4,2)+H_('mb0',610,490,930,4,2)+H_('ry0',285,530,960,0,3)
  +KY(330)))
 P.append(('#d5e0e6',pn(1,5)+H_('ks0',60,425,690,-3,3)+H_('kb0',600,430,690,3,2)+TB("Sırtındaki pencereye<br>yakından bak",140,126)
  +A('Kuş Figürlü Nakış Detaylı Premium Oversize Hoodie','1.699,99',540)+L("Kuş evinin püskülü gerçek, sallanıyor. Siyah, beyaz, kahverengi.")))
 P.append(('#e6dccb',pn(2,5)+H_('ry0',100,430,685,-3,3)+H_('ry1',680,425,720,3,2)+TB("Önde küçük,<br>arkada kocaman",140,145)
  +A('Royal Motif Nakışlı Premium Oversize Hoodie','1.699,99',540)+L("Halı motifi, işlemeli çerçeve, üstünde kabartma aplike. Yeşil.")))
 P.append(('#e8ddd6',pn(3,5)+H_('al0',60,440,680,-3,2)+H_('ak0',590,440,680,3,3)+TB("Püsküllü hoodie<br>gördün mü hiç?",140,145)
  +A('Arabic Art Nakış Detaylı Premium Oversize Hoodie','1.199,99',540)+L("Şeridin kenarları püsküllü, altında hat yazısı. Lacivert, kahverengi.")))
 P.append(('#ead7d8',pn(4,5)+H_('mb0',470,170,1000,2,3)+TB("Bu yıldız<br>neyden<br>yapılmış?",150,138)
  +h('komple taş',84,640,-4,58)+ok('M190 712 C230 800 400 850 660 760 M622 752 L662 759 L640 792')
  +A('Motive 2M Oversize Hoodie','1.399',500)+L("Kalın, tok kumaş. Bordoda yıldız gümüş tonlu.")))
 P.append(('#dedede',pn(5,5)+H_('sf0',330,415,695,2,3)+TB("Desen kollara da<br>insin diyorsan",140,142)
  +A('STARFANG Premium Oversize Hoodie','1.299,99',540)+L("Baskı göğüste ve iki kolda. İçi şardonlu, siyah.")))
 P.append(('#dcdfe3',LG+TB("Hangisinin sırtı<br>daha iyi?",136,150)+s5([('ks0',(110,470,205,-3,35,450)),('ry0',(440,470,200,2,365,450)),('ak0',(755,470,205,3,690,450)),('mb0',(215,895,205,-3,135,885)),('sf0',(610,895,215,3,535,885))])))
H='<meta charset=utf8><style>'+CSS+'</style>'+''.join(f'<div class=p style="background:{b}">{x}</div>' for b,x in P)
open('post.html','w').write(H)
subprocess.run(['node','cek.js'],check=True)
from PIL import Image
W=Image.new('RGB',(4*640,2*800),'#888')
for i in range(len(P)): W.paste(Image.open(f'out/{i+1}.jpg').resize((632,790),Image.LANCZOS),(i%4*640,i//4*800))
W.save(f't/{SET}.jpg',quality=90)
