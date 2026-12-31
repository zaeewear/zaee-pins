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
if SET=='013':
 P.append(('#e2dccf',LG+TB("Parti evde,<br>gömlek üstünde",140,165)+H_('va0',0,560,900,-4,2)+H_('me0k',560,590,840,4,2)+H_('lb1',270,640,880,0,3)
  +h('montu kapıda bırak',600,480,-3,50)+KY(190)))
 P.append(('#e4d8d2',pg(1)+H_('va1',90,140,960,-3,3)+H_('vk0',500,440,720,3,2)+TB("Düğmesi<br>düğme değil",150,100,1)
  +A('Vanta Çift Cepli Oversize Gömlek','899,98',540)+L("İlikli kumaş kapama, iki cep. Koyu kahve ve kiremit.")))
 P.append(('#dbdedd',pg(2)+H_('mb0',20,450,660,-3,2)+H_('ms0k',350,435,630,0,3)+H_('me0k',690,470,600,4,2)+TB("Aynı gömlek,<br>üç ayrı hava",140,145)
  +A('Marble Oversize Gömlek','799,98',540)+L("Mermer damarı, serpme beyaz, iri siyah leke.")))
 P.append(('#d9dfe6',pg(3)+H_('dk4',60,430,730,-3,2)+H_('dk0k',520,440,650,3,3)+TB("Uzaktan düz,<br>yakından labirent",140,132)
  +A('Dokulu Desenli Oversize Gömlek','749,99',540)+L("Kabartma krem kumaş, polo yaka, tek cep.")))
 P.append(('#e6dccb',pg(4)+H_('cb3',110,140,960,-2,3)+H_('cs0k',530,430,690,3,2)+TB("Ütüsü<br>kendinden",150,116,1)
  +A('Crinkle White Oversize Gömlek','749,99',540)+L("Kırışık doku, içine beyaz tişört. Toplam altı renk.")))
 P.append(('#e8d9d6',pg(5)+H_('lb0',40,440,700,-3,3)+H_('lm1',540,450,690,3,2)+TB("Asıl olay<br>sırtta",140,130)
  +A('Legends Baskılı Oversize Gömlek','799,99',540)+L("Önde küçük yazı, sırtta kocaman baskı.")))
 P.append(('#e2dccf',LG+TB("Kapıyı hangisiyle<br>açarsın?",136,138)+num([('va0',100,470,215,-3,35,450),('ms0k',435,470,215,2,365,450),('dk0k',770,470,200,3,690,450),('cb0',215,895,210,-3,140,885),('lb0',610,895,205,3,535,885)])+SON))
if SET=='014':
 P.append(('#d9dcd8',LG+TB("Kombin bitti<br>sanma",140,190)+H_('kg0',60,540,560,-6,2)+H_('sb0',500,520,380,5,3)+H_('pt0',120,930,390,-4,4)+H_('cn0',560,860,560,4,2)
  +h('son dokunuş',650,390,-3,56)+KY(1080 if 0 else 190)))
 P.append(('#e6dfcd',pg(1)+H_('ka0',40,455,600,-5,3)+H_('kg0',500,560,530,6,2)+TB("Boynun boş<br>kalmasın",140,150)
  +A('Premium Taşlı Cuban Kolye','1.399,99',540)+L("Baklaların üstü sıra sıra taş. Altın ve gümüş rengi.")))
 P.append(('#d6dbe0',pg(2)+H_('bg0',50,470,560,-6,3)+H_('bd0',560,560,480,6,2)+TB("Kolu sıva,<br>görünsün",140,155)
  +A('Premium Taşlı Gümüş Bileklik','799,99',540)+L("Biri saat kordonu gibi düz, biri kalın zincir.")))
 P.append(('#dfd6cf',pg(3)+H_('pt0',30,480,480,-4,3)+H_('py0',350,560,480,0,4)+H_('pr0',690,480,480,4,3)+TB("Kapıdan önce<br>kokun girsin",140,150)
  +A('ZAEE Parfüm Koleksiyonu','599,99',540)+L("Privé, Desir, Elixion. Her şişe başka renge dönüyor.")))
 P.append(('#e8d8d8',pg(4)+H_('sb0',50,430,500,-6,3)+H_('sl0',500,640,480,5,2)+TB("Saç yapmaya<br>vaktin yoksa",140,150)
  +A('Star Premium Beanie','449,99',540)+L("Yıldız örgünün içinden çıkıyor. Bordo ve lacivert.")))
 P.append(('#e3dfe2',pg(5)+H_('cn0',60,475,660,-4,3)+H_('cp0',530,505,640,4,2)+TB("Gerisi de<br>çantaya",140,160)
  +A('ZAEE Okul Çantası','999',540)+L("Önde iki gri şerit, köşede ZAEE imzası.")))
 P.append(('#d9dcd8',LG+TB("Tek birini alsan<br>hangisi?",136,142)+num([('kg0',90,480,260,-3,30,440),('bg0',435,490,240,2,370,440),('pr0',780,460,215,3,700,440),('sb0',190,930,270,-3,110,880),('cn0',620,880,240,3,545,870)])+SON))
if SET=='015':
 P.append(('#dcd9e0',LG+TB("1<span style=margin-left:.14em>Ocak’ta</span><br>jean yok",140,205)+H_('zg0',0,590,860,-4,2)+H_('tb0',280,560,880,0,3)+H_('wr0',610,600,860,4,2)
  +h('yarın üniforma bu',620,500,-3,50)+KY(190)))
 P.append(('#e7ddcf',pg(1)+H_('tk0',60,150,960,-2,3)+H_('tf2',620,400,760,3,2)+TB("Pijama<br>değil, takım",150,104,1)
  +A('Basic Oversize Takım','999',540)+L("Tişört ve eşofman birlikte. Bej, füme, sütlü kahve.")))
 P.append(('#dddddb',pg(2)+H_('zg0',40,440,700,-3,3)+H_('zb0',540,450,690,3,2)+TB("Üstünde yazı yok,<br>dert yok",140,145)
  +A('Kışlık Kumaş Oversize Basic Zip Hoodie','1.199',540)+L("Kışlık kumaş, bol kapüşon. Beş&nbsp;renk.")))
 P.append(('#e6d6d6',pg(3)+H_('yb0k',50,470,650,-3,3)+H_('yg1',490,500,590,3,2)+TB("Koltuktan<br>kaldırmaz",140,155)
  +A('Star Nakışlı Her Mevsim Giyilebilen Bol Eşofman Altı','879',540)+L("Paçasındaki ipi çek, bileğe otursun.")))
 P.append(('#d9d9e2',pg(4)+H_('qg0',30,470,620,-4,2)+H_('qp0',630,470,620,4,2)+H_('qb0',330,450,660,0,3)+TB("Nakışsız olsun<br>diyene",140,150)
  +A('Basic Ayarlanabilir Paça Baggy Eşofman Altı','749,99',540)+L("Dümdüz, bol paça. Gri, bordo ve pembe.")))
 P.append(('#d8dde4',pg(5)+H_('ws0',20,460,650,-4,2)+H_('wr0',650,460,650,4,2)+H_('wf0',320,430,700,0,3)+TB("Markete de<br>bununla git",140,155)
  +A('Yıkamalı Script Baskılı Oversize Zip Hoodie','1.449,99',560)+L("Yazı bir koldan öbürüne uzanıyor.")))
 P.append(('#dcd9e0',LG+TB("Yarın hangisiyle<br>uyanırsın?",136,142)+num([('tb0',90,460,230,-3,30,450),('zg0',440,470,210,2,370,450),('yb0k',765,475,190,3,690,450),('qg0',220,895,190,-3,140,885),('ws0',610,895,210,3,535,885)])+SON))
H='<meta charset=utf8><style>'+CSS+'</style>'+''.join(f'<div class=p style="background:{b}">{x}</div>' for b,x in P)
open('post.html','w').write(H)
subprocess.run(['node','cek.js'],check=True)
from PIL import Image
W=Image.new('RGB',(4*640,2*800),'#888')
for i in range(len(P)): W.paste(Image.open(f'out/{i+1}.jpg').resize((632,790),Image.LANCZOS),(i%4*640,i//4*800))
W.save(f't/{SET}.jpg',quality=90)
