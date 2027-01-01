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
if SET=='016':
 P.append(('#e3dad4',LG+TB("Taşlı eşofman<br>mı arıyorsun?",140,165)+H_('nr0',-20,480,960,-4,2)+H_('nb0',590,480,960,4,2)+H_('jp0k',290,520,960,0,3)
  +KY(190)))
 P.append(('#ead6d6',pn(1,5)+H_('nr1',20,430,710,-2,3)+H_('nb0',600,430,740,3,2)+TB("Bacağındaki yazı<br>komple taş",140,140)
  +A('ZAEE NMT Taşlı Baggy Eşofman Altı','999',540)+L("Zaee Named Collective yazısı paçaya kadar iniyor.")))
 P.append(('#dcdcda',pn(2,5)+H_('jp0k',480,150,1010,2,3)+TB("Kırmızı<br>taşlısı<br>da var",150,138)
  +f'<div class=ph style="left:70px;top:620px;width:360px;height:420px;transform:rotate(-4deg);z-index:2"><i style="background-image:url(t/jpz.jpg)"></i></div>'+tp(170,600,-7)
  +A('Japanese Taşlı Baggy Kışlık Eşofman Altı','1.099',520)+L("Kışlık kumaş, paçası ayarlanabilir. Siyah.")))
 P.append(('#dde1e6',pn(3,5)+H_('tb1',40,430,600,-4,2)+H_('tw1',440,540,580,4,3)+TB("Üstüne taşlı<br>zip hoodie?",140,160)
  +A('2M Motive Taşlı Oversize Zip Hoodie','1.399,98',540)+L("Yıldız sırtta. Önü sade, sekiz rengi var.")))
 P.append(('#e7dfcf',pn(4,5)+H_('ak0',50,430,710,-3,3)+H_('af1',560,430,710,4,2)+TB("Arkanı dönünce<br>kanat çıkıyor",140,145)
  +A('Angel Pullu Oversize Zip Hoodie','1.299',540)+L("Kanatlar pullu, altın ve gümüş tonlu. Siyah ve füme.")))
 P.append(('#e0dbe3',pn(5,5)+H_('st3',90,410,705,-3,2)+H_('sr0',560,410,705,3,3)+TB("Yıldızlar gümüş mü<br>olsun, kırmızı mı?",140,124)
  +A('Star Taşlı Oversize Premium Zip Hoodie','1.499,99',540)+L("Yıldızlar kollarda ve sırtta da devam ediyor.")))
 P.append(('#e3dad4',LG+TB("Sen hangisini<br>giyerdin?",136,150)+s5([('nr0',(110,470,205,-3,35,450)),('jp0k',(440,470,205,2,365,450)),('tb1',(740,500,290,3,700,450)),('ak0',(200,895,235,-3,120,885)),('sr0',(610,895,210,3,535,885))])))
if SET=='017':
 P.append(('#dfe1dc',LG+TB("Herkeste olmayan<br>triko mu arıyorsun?",140,128)+H_('ds0',-10,480,900,-4,2)+H_('zs0',600,480,900,4,2)+H_('at0',290,530,900,0,3)
  +KY(150)))
 P.append(('#d6dee4',pn(1,5)+H_('ds0',70,420,730,-3,3)+H_('dg0k',560,425,640,3,2)+TB("Trikodaki köpek<br>balıklarını gördün mü?",140,118)
  +A('Desenli Oversize Premium Triko','1.200',540)+L("Desen kollarda da sürüyor. Bordo, gece mavisi, siyah.")))
 P.append(('#e3dfcb',pn(2,5)+H_('at0',480,150,1010,2,3)+TB("Yazı<br>nerede<br>bitiyor?",150,142)
  +h('koldan başlıyor',80,640,-4,52)+ok('M210 720 C260 800 360 850 490 848 M462 824 L492 848 L466 874')
  +A('STL Oversize Triko Kazak','1.199,99',500)+L("Kalın krem yazı, göğsü boydan boya geçiyor. Haki yeşil.")))
 P.append(('#e8dad6',pn(3,5)+H_('vs0',40,420,500,-4,2)+H_('vb0',540,440,500,4,2)+H_('vw0',270,660,490,0,3)+TB("Dişli triko<br>gördün mü hiç?",140,150)
  +A('Diş Desenli Oversize Triko Kazak','1.199',540)+L("Diş deseni örgünün içinde. Siyah, bordo, beyaz.")))
 P.append(('#dddddd',pn(4,5)+H_('zs0',90,420,705,-3,3)+H_('zs1',560,420,705,3,2)+TB("Önünde yıldız,<br>arkasında ne var?",140,135)
  +A('ZAEE Star Premium Oversize Triko Kazak','1.199',540)+L("Sırtında el yazısıyla &ldquo;Be different with ZAEE&rdquo;.")))
 P.append(('#d8dce6',pn(5,5)+H_('ss0',20,440,690,-4,2)+H_('sl0',680,440,690,4,2)+H_('sb0',335,430,725,0,3)+TB("Sade triko ama<br>imzası var",140,145)
  +A('Signature Oversize Triko Kazak','1.099',540)+L("İmza yandan arkaya dönüyor. Siyah, bordo, lacivert.")))
 P.append(('#dfe1dc',LG+TB("Hangi triko<br>senin olsun?",136,150)+s5([('ds0',(110,470,205,-3,35,450)),('at0',(440,470,205,2,365,450)),('vw0',(745,520,290,3,705,450)),('zs0',(215,895,205,-3,135,885)),('sb0',(610,895,205,3,535,885))])))
if SET=='018':
 P.append(('#d9dfe6',LG+TB("Bol paça jean<br>mi arıyorsun?",140,165)+H_('dk0k',-20,480,960,-4,2)+H_('km0',590,480,960,4,2)+H_('bk0k',290,520,960,0,3)
  +KY(190)))
 P.append(('#dcdde0',pn(1,4)+H_('da0',20,420,690,-4,2)+H_('dv0k',680,420,690,4,2)+H_('dk0k',345,410,725,0,3)+TB("Her gün giyeceğin<br>baggy jean",140,140)
  +A('ZAEE Denim Baggy Kalıp Jean Pantolon','1.099,99',540)+L("Acı kahve, kobalt mavi, koyu lacivert. Daha fazlası sitede.")))
 P.append(('#e7ddcd',pn(2,4)+H_('bh0k',20,430,710,-4,2)+H_('bt2',690,430,710,3,2)+H_('bk0k',350,425,730,0,3)+TB("Mavi jean’den<br>sıkıldın mı?",140,155)
  +A('Ballon Fit Jean','1.199',540)+L("Haki, kahverengi, kiremit. Balon paça.")))
 P.append(('#d8e0e6',pn(3,4)+H_('uf1',130,415,735,-3,2)+H_('uv0',660,410,760,2,3)+TB("Paçası ayakkabıyı<br>örten jean",140,140)
  +A('Urban Style Bol Paça Jean','1.199',540)+L("Füme ve vintage lacivert. Dizden aşağı iyice genişliyor.")))
 P.append(('#dfe0d0',pn(4,4)+H_('km0',490,150,1010,2,3)+TB("Kamuflaj<br>jean<br>denedin<br>mi?",150,122)
  +A('Kamuflaj Desenli Premium Oversize Baggy Jean','1.499,99',500)+L("Yeşil ve siyahın arasında turuncu lekeler.")))
 P.append(('#d9dfe6',LG+TB("Dolabına hangisi<br>girsin?",136,150)+s5([('dk0k',(235,470,200,-3,150,450)),('bk0k',(650,470,200,3,570,450)),('uv0',(255,895,125,-2,150,885)),('km0',(650,895,200,3,570,885))])))
H='<meta charset=utf8><style>'+CSS+'</style>'+''.join(f'<div class=p style="background:{b}">{x}</div>' for b,x in P)
open('post.html','w').write(H)
subprocess.run(['node','cek.js'],check=True)
from PIL import Image
W=Image.new('RGB',(4*640,2*800),'#888')
for i in range(len(P)): W.paste(Image.open(f'out/{i+1}.jpg').resize((632,790),Image.LANCZOS),(i%4*640,i//4*800))
W.save(f't/{SET}.jpg',quality=90)
