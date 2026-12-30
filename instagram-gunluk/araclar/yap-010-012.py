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
if SET=='010':
 P.append(('#e3d6c6',LG+TB("Deri ceket<br>vakti",140,205)+H_('dt0',10,560,980,-4,2)+H_('il0',560,590,900,4,2)+H_('vi0',235,640,860,0,3)
  +h('beşi de bol kesim' if 0 else 'siyah tek seçenek değil',560,520,-3,48)+KY(200)))
 P.append(('#e6dfd3',pg(1)+H_('dt4',50,140,960,-3,3)+H_('ds5',570,405,750,4,2)+TB("Siyah<br>şart mı?",150,124,1)
  +A('Klasik Drop Deri Ceket','1.799',520)+L("Sütlü kahve ve siyah. Yaka gömlek yaka, göğüste fermuarlı cep.")))
 P.append(('#d8dde0',pg(2)+H_('bo5',40,150,950,-3,2)+H_('bo0',560,385,740,3,3)+TB("Arkadan<br>balon gibi",130,112,1)
  +A('Oversize Premium Bomber Deri Ceket','2.399',500)+L("Kol da sırt da bol, etek toplanıyor.")))
 P.append(('#e5d3d3',pg(3)+H_('vi0',30,435,690,-3,3)+H_('ak0',540,455,670,4,2)+TB("Vişne çürüğü,<br>parlak",140,150)
  +A('R Drop Peace Oversize Crop Boy Premium Deri Ceket','2.750',540)+L("Beli kısa, yüzeyi parlak. Acı kahvesi de burada.")))
 P.append(('#dcdcd8',pg(4)+H_('il0',50,440,690,-3,3)+H_('il1',570,440,690,4,2)+TB("Yaklaşınca<br>görünüyor",140,150)
  +h('siyah üstüne<br>siyah nakış',760,190,-4,54)+A('Illusion Nakış Detaylı Oversize Deri Ceket','3.499,99',540)+L("Önden düz, sırtında ton sür ton Illusion yazısı.")))
 P.append(('#dfe3d9',pg(5)+H_('mi3',30,130,960,-3,3)+H_('mi0',640,430,730,4,2)+TB("Üstünde<br>hiçbir şey<br>yazmıyor",130,94,1)
  +A('Minimal Deri Ceket','1.549,99',520)+L("Düz siyah, düz fermuar. Neyin üstüne giysen olur.")))
 P.append(('#e3d6c6',LG+TB("Kapıdan çıkarken<br>hangisi?",136,140)+num([('dt0',110,460,190,-3,40,440),('bo0',435,460,205,2,355,440),('vi0',745,460,250,3,665,440),('il0',190,915,215,-3,95,905),('mi0',620,915,180,3,525,905)])+SON))
if SET=='011':
 P.append(('#dde2d3',LG+TB("Jean bugün<br>kirlide",140,205)+H_('wl5',40,570,860,-3,2)+H_('pk0',330,600,860,1,3)+H_('kt0',660,580,860,4,2)
  +h('yerine beş pantolon',610,455,-3,50)+KY(180)))
 P.append(('#eadfd2',pg(1)+H_('pk0',60,130,940,-2,3)+H_('pb1',590,395,760,3,2)+TB("Pilesi<br>dize kadar",150,112,1)
  +A('Büyük Pileli Ekstra Baggy Premium Kumaş Pantolon','1.199',560)+L("Kahverengi, bej ve beyaz.")))
 P.append(('#e0ddd6',pg(2)+H_('dp0',430,425,730,2,3)+TB("Üstüne kapüşon,<br>altına kumaş",140,140)
  +h('ütü masası<br>kapalı kalsın' if 0 else 'spor ayakkabıyla<br>daha güzel',90,620,-4,56)+A('Drape Ekstra Baggy Kumaş Pantolon','1.149',560)+L("Belden pileli, paçada bol bol kumaş.")))
 P.append(('#e8d8d6',pg(3)+H_('gu0',60,130,940,-2,3)+H_('gu1',600,400,760,3,2)+TB("Bacağında<br>bir gül",150,120,1)
  +A('Carpenter Cepli Baggy Pantolon','1.049,99',560)+L("Gül nakış, yanında çekiç askısı.")))
 P.append(('#e6e3d2',pg(4)+H_('wl0',150,430,710,-2,3)+H_('wl5',540,430,740,3,2)+TB("Çamur değil,<br>desen",140,145)
  +A('Yüksek Bel Wide Leg Kadın Pantolon','1.199',560)+L("Bej üstüne dumanlı gri lekeler. Beli yüksek.")))
 P.append(('#d5ddd0',pg(5)+H_('kt0',50,130,940,-2,3)+H_('kt1',620,415,760,3,2)+TB("Hakinin<br>rahatı",150,136,1)
  +A('Oversize Rahat Keten Pantolon','879,99',560)+L("Önde iki pile, bol paça. Kahve ve bej tonları da var.")))
 P.append(('#dde2d3',LG+TB("Yarın hangisini<br>giyiyoruz?",136,145)+num([('pk0',110,470,185,-3,45,450),('dp0',430,470,180,2,365,450),('gu0',760,470,180,3,690,450),('wl5',230,890,185,-3,155,880),('kt0',620,890,190,3,545,880)])+SON))
if SET=='012':
 P.append(('#d6d9c8',LG+TB("Kamuflaj,<br>ama görün",140,205)+H_('ct1',10,570,900,-4,3)+H_('cc1',560,555,860,2,2)+H_('kk0',690,700,720,4,1)
  +h('saklanmak için değil',640,500,-3,50)+KY(180)))
 P.append(('#e0dccb',pg(1)+ph('ct2',70,150,560,780,-3,'50% 60%')+tp(270,130,-3)+H_('ct1',560,385,770,3,3)+TB("Üstü altı<br>belli",140,118,1)
  +A('Kamuflaj Desenli Oversize Zip Ceket & Baggy Eşofman Takımı','3.499,99',560)+L("Ceket ve eşofman birlikte geliyor.")))
 P.append(('#dadfd6',pg(2)+H_('cc0',110,150,990,-2,3)+H_('cf1',600,390,770,3,2)+TB("Üst siyah,<br>alt desenli",150,104,1)
  +A('Kamuflaj Desenli Crop Zip Hoodie ve Balon Paça Eşofman Takımı','2.499,99',570)+L("Hoodie kısa, kemeri ve bileği kamuflaj. Fümesi arkada.")))
 P.append(('#d9dce2',pg(3)+H_('cg0',400,430,700,2,3)+TB("Yeşil sevmeyene<br>grisi",140,150)
  +h('kapüşondan<br>paçaya aynı',110,640,-5,54)+A('Kamuflaj Desenli Oversize Zip Hoodie ve Bol Paça Eşofman Takımı','2.499,99',570)+L("Paça aşağı doğru iyice genişliyor.")))
 P.append(('#e6dcd6',pg(4)+H_('kk0',30,440,660,-3,3)+H_('kj0',370,475,604,1,2)+H_('ky0',700,440,650,3,3)+TB("Telefon, anahtar,<br>yer kaldı",140,135)
  +A('Kamuflaj Desenli Ekstra Baggy Kargo Pantolon','1.499,99',560)+L("İki yanda kapaklı cep. Toplam beş renk.")))
 P.append(('#d8dccb',pg(5)+H_('kw4',420,425,715,2,3)+TB("Üstüne beyaz,<br>yeter",140,150)
  +h('beli bağcıklı',150,680,-4,56)+A('Kamuflaj Premium Baggy Kalıp Pantolon','1.149',560)+L("Koyu haki, soluk desen. Paça bol düşüyor.")))
 P.append(('#d6d9c8',LG+TB("Seni hangisinde<br>görürüz?",136,145)+num([('ct1',85,470,230,-3,30,450),('cc1',450,470,122,2,370,450),('cg0',750,470,180,3,680,450),('kk0',190,890,205,-3,115,880),('kw4',640,890,150,3,560,880)])+SON))
if SET=='bere':
 P.append(('#e9dcd2',LG+TB("Bordo sakin,<br>taş değil",140,165)+H_('bt0',170,460,680,-5,3)
  +h('imza baştan başa taş',620,1225,-3,50)+f'<div style="left:64px;bottom:60px;width:480px;z-index:6"><div class=ad>ZAEE Signature Premium Beanie</div><div class=l>Taşlı</div></div>'))
H='<meta charset=utf8><style>'+CSS+'</style>'+''.join(f'<div class=p style="background:{b}">{x}</div>' for b,x in P)
open('post.html','w').write(H)
subprocess.run(['node','cek.js'],check=True)
from PIL import Image
W=Image.new('RGB',(4*640,2*800),'#888')
for i in range(len(P)): W.paste(Image.open(f'out/{i+1}.jpg').resize((632,790),Image.LANCZOS),(i%4*640,i//4*800))
W.save(f't/{SET}.jpg',quality=90)
