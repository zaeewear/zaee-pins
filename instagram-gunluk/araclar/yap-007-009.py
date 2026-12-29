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
if SET=='007':
 P.append(('#d9dfe6',LG+t(64,985,960,"Fermuarı<br>çek, çık",172)+H_('st0',50,140,820,-4,2)+H_('zn0',440,125,780,3,3)+H_('crb0',640,640,370,-5,4)
  +h('mont şart değil',620,1090,-3,50)+KY(1230)))
 P.append(('#e6e2da',pg(1)+H_('kz0',90,130,740,-3,3)+H_('kzs0',560,160,700,3,2)+T2("Grinin<br>en sakini")
  +h('siyahı da duruyor',700,960,-3,48)+A('ZAEE Kışlık Oversize Double Zip Hoodie','1.199,99',620)))
 P.append(('#dde1dc',pg(2)+H_('zn0',70,130,730,-3,3)+H_('zn1',590,170,690,3,2)+T2("Yazı kapüşonda<br>başlıyor")
  +h('önü düz siyah',740,1075,-3,48)+A('ZS Nakışlı Premium Oversize Zip Hoodie','1.199',620)))
 P.append(('#e3dde6',pg(3)+H_('zt0',165,135,745,-3,3)+T2("Kapatınca<br>yazı tamam")
  +h('harfler taştan',720,960,-3,54)+A('ZS Taşlı Oversize Double Zip Hoodie','1.399',620)))
 P.append(('#e7dfd2',pg(4)+H_('stg0',550,130,740,3,3)+H_('st0',100,160,700,-3,2)+T2("Göğüste<br>tek yıldız")
  +h('fermuar iki yönlü',700,960,-3,48)+A('Star Kışlık Oversize Double Zip Hoodie','1.199,99',900)))
 P.append(('#e8dada',pg(5)+H_('crb0',40,130,560,-5,3)+H_('cr0',470,340,540,4,2)+T2("Kısa kesim<br>arayana")
  +h('belde bitiyor',680,960,-3,54)+A('ZAEE Nakışlı Her Mevsim Giyilebilen Cropped Zip Hoodie','849,99',950)))
 P.append(('#d9dfe6',LG+t(64,1005,960,"Hangisinin<br>fermuarı senin?",130)+num([('kz0',95,170,225,-3,40,150),('zn0',420,170,235,2,360,150),('zt0',730,200,290,3,690,150),('st0',215,570,225,-3,150,560),('cr0',560,610,350,4,520,560)])
  +SON))
if SET=='008':
 P.append(('#e2dce8',LG+t(64,136,960,"Taş gibi<br>tişört",210)+H_('dr0',-40,560,860,-4,2)+H_('sr0',620,600,850,4,2)+H_('ka0',300,640,590,2,3)
  +h('ceketi ilk sen çıkarırsın',560,470,-3,46)+KY(180)))
 P.append(('#dfe5e1',pg(1)+ph('ts0',64,140,560,790,-2,'50% 60%')+tp(260,120,-3)+ph('ts2',600,560,400,480,4)+tp(730,540,5)+SG(("Yıldız<br>önde de,<br>arkada da",400),190,92)
  +h('yakından bak',690,1065,-3,50)+A('Star Taşlı Oversize Tişört','879,99',620)))
 P.append(('#eadfd6',pg(2)+H_('sn0',30,140,950,-3,3)+H_('sn5',640,520,620,4,2)+SG(("Önden<br>sessiz,",440),170,120)
  +h('arkadan değil',700,425,-4,60)+A('Signature Oversize Taş İşlemeli Tişört','899,97',620)))
 P.append(('#dbe2ea',pg(3)+H_('srb0',30,140,950,-3,3)+H_('sr0',620,480,660,4,2)+SG(("Zaee,<br>ama sivri",440),170,112)
  +h('yazı baştan sona taş',660,1140,-3,46)+A('Starline Oversize Taş İşlemeli Tişört','899,98',600)))
 P.append(('#ecdde4',pg(4)+H_('ka0',40,150,690,-4,3)+H_('kal1',650,480,680,4,2)+SG(("Omurga<br>görünüyor",440),170,88)
  +h('taşlar pembe,<br>sağdaki lacivert',90,900,-3,50)+A('Taşlı Kanatlı Oversize Premium Tişört','699,99',620)))
 P.append(('#e3e1da',pg(5)+H_('dr0',30,140,950,-3,3)+H_('dr1',650,500,640,4,2)+SG(("Harfler<br>akmış",440),170,124)
  +h('yağmurda değil',700,430,-4,52)+A('Star Taşlı Oversize Premium Tişört','789,99',620)))
 P.append(('#e2dce8',LG+t(64,136,960,"Sırtında<br>hangisi olsun?",160)+ph('ts5',95,480,255,345,-3,'50% 50%')+num([('ts5',0,-2000,10,0,40,460),('sn0',435,470,195,2,372,460),('srb0',760,470,190,3,690,460),('ka0',160,900,320,-3,110,880),('dr0',620,880,185,3,545,880)]).replace('<img class=st src="st/ts5.png"','<img hidden class=st src="st/ts5.png"')+SON))
if SET=='009':
 P.append(('#dfe4dc',LG+t(64,136,960,"Yılbaşında<br>ne giysen?",190)+yl((930,170,34),(850,290,20))+H_('tk0',50,560,900,-3,2)+H_('pe0',560,600,860,4,2)+H_('us0',270,640,850,0,3)
  +h('üç gün kaldı' if 0 else 'saat 12 olmadan karar ver',90,500,-2,48)+KY(500)))
 P.append(('#e8dcd8',pg(1)+BASLIK("Süsü ağaca<br>değil, buna")+yl((960,190,30),(890,300,18))+H_('us0',90,395,750,-3,3)+H_('uss0',570,430,700,3,2)
  +L("Harfler kırmızı, mavi, beyaz taşlarla dolu.")+A('ZAEE USA Flag Taşlı Oversize Hoodie','1.099,99')))
 P.append(('#e0dfe8',pg(2)+BASLIK("Işık vurunca<br>kanat açıyor")+yl((980,200,26),(910,330,20))+H_('kb0',90,390,770,-3,3)+H_('kbs0',570,440,690,3,2)
  +L("Kelebek sırtta, tamamı pul. Füme ve siyah.")+A('Kelebek Pullu Oversize Zip Hoodie','1.299,99')))
 P.append(('#dbe4e6',pg(3)+BASLIK("Tablo değil,<br>hoodie")+yl((960,210,30),(850,330,18))+H_('pe0',90,385,725,-3,3)+H_('pel0',560,430,700,3,2)
  +L("Tavus kuşu çerçevenin içinde, altı nakış.")+A('Peacock Nakışlı Premium Oversize Hoodie','1.699,99')))
 P.append(('#e7e2d6',pg(4)+BASLIK("Altını üstünü<br>düşünme")+yl((980,190,24),(900,320,28))+H_('tk0',160,385,740,-3,3)+H_('tkg0',640,385,740,3,2)
  +h('takım<br>bu',500,590,-4,60)+L("Ceket ve baggy pantolon birlikte.")+A('Desenli Oversize Denim Ceket ve Baggy Pantolon Takımı','3.499,99',540)))
 P.append(('#dfe6dc',pg(5)+BASLIK("Evde<br>kutlayana")+yl((960,190,32),(700,320,18),(880,330,24))+H_('sg80',100,385,725,-3,3)+H_('sg70',590,430,700,3,2)
  +L("İmza etekte, küçüğü de bilekte.")+A('Signature Baskılı Oversize Uzun Kollu Tişört','799,99')))
 P.append(('#dfe4dc',LG+t(64,136,960,"Gece 12’de<br>üstünde hangisi var?",130)+yl((960,180,30),(860,220,18))+num([('us0',95,450,215,-3,40,440),('kb0',420,450,220,2,360,440),('pe0',750,450,220,3,690,440),('tk0',285,865,125,-3,205,870),('sg80',620,870,190,3,550,870)])+SON))
H='<meta charset=utf8><style>'+CSS+'</style>'+''.join(f'<div class=p style="background:{b}">{x}</div>' for b,x in P)
open('post.html','w').write(H)
subprocess.run(['node','cek.js'],check=True)
from PIL import Image
W=Image.new('RGB',(4*640,2*800),'#888')
for i in range(len(P)): W.paste(Image.open(f'out/{i+1}.jpg').resize((632,790),Image.LANCZOS),(i%4*640,i//4*800))
W.save(f't/{SET}.jpg',quality=90)
