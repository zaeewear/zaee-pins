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
if SET=='004':
 P.append(('#dfe3e6',LG+t(64,136,960,"Kazak<br>havası",190)+s('im0',-40,640,400,-5,2)+s('slf0',560,1010,560,6,5)+s('sg2',330,400,560,0,3)+s('yp0',-60,1060,480,-5,5)
  +h('kaloriferi biraz kıs',640,190,-4,54)+KY(400)))
 P.append(('#dbe2ea',pg(1)+BASLIK("Aynısından<br>iki tane al")+H_('sg0',60,400,760,-3)+H_('sg2',570,370,790,2,2)
  +L("Kollardaki desen gövdeden farklı. Açık mavi baggy ile.")+A('Oversize Star Graphic Triko Kazak','1.499,97')))
 P.append(('#e9e0d2',pg(2)+BASLIK("Kol ucunda<br>ip bile var")+s('sl0',60,360,640,-4,3)+s('slm0',570,660,450,5,2)+s('slf0',90,810,410,3,4)
  +h('istersen büz',760,520,-3,50)+L("Kahverengi, mavi, füme. Bir de grisi var.")+A('Starline Oversize Triko Kazak','1.399,99')))
 P.append(('#efdde3',pg(3)+BASLIK("Pembesi<br>şerit kadar")+s('yp0',50,390,760,-4,3)+s('yp1',600,850,410,5,2)
  +h('arkası düz siyah',300,1110,-4,50)+A('Yıldız Desenli Oversize Triko Kazak','1.399',640)))
 P.append(('#eadcd8',pg(4)+BASLIK("İmza önde<br>başlıyor,")+H_('im0',80,400,750,-2)+H_('im1',570,410,740,2,2)
  +h('arkada bitiyor',690,320,-3,60)+L("Gerisi düz bordo. Koyu jean yeter.")+A('Signature Oversize Triko Kazak','1.099')))
 P.append(('#e3e1dc',pg(5)+BASLIK("Yazı göğüsten<br>kola taşmış")+ph('fa1',330,395,555,735,3,'50% 0%')+tp(540,373,1)
  +h('grafiti gibi,<br>ama örgü',90,640,-4,54)+L("Kırmızısı ve gümüş grisi de var.")+A('Pano Desen Oversize Premium Triko Kazak','1.249',480)))
 P.append(('#dfe3e6',LG+t(64,136,960,"Bu hafta<br>hangisi üstünde?",140)+num([('sg0',95,430,215,-3,40,440),('sl0',375,520,330,2,355,440),('yp0',725,520,310,3,705,440),('im0',215,880,205,-3,150,880)])
  +ph('fa1',600,890,270,345,3,'50% 0%')+h('5',545,880,-4,96)+h('numaranı yaz, altını biz söyleyelim',64,1286,-1,44)+SON))
if SET=='005':
 P.append(('#dde2e6',LG+t(64,136,960,"Baggy mi<br>arıyordun?",180)+s('ak0',-30,620,430,-5,2)+s('ba0',330,540,430,0,3)+s('wl1',720,620,420,5,2)
  +h('doğru yerdesin',715,340,-4,60)+KY(480)))
 P.append(('#e4dfd8',pg(1)+BASLIK("Paçanda<br>akrep var")+H_('ak0',100,390,740,-3)+H_('akh0',600,400,690,3,2)
  +h('bu da haki yeşili',690,300,-3,50)+L("Üstü sade kalsın, akrep görünsün.")+A('Akrep Nakışlı Premium Oversize Baggy Jean Pantolon','1.499,99')))
 P.append(('#dfe4e4',pg(2)+BASLIK("Dizini biz<br>yırttık")+H_('yi3',90,385,750,-2)+ph('yi2',570,430,420,590,3,'50% 40%')+tp(710,408,2)
  +h('arkası sağlam',700,310,-3,54)+L("Kısa beyaz bluz ya da bol hoodie ile.")+A('Yırtık Detaylı Premium Baggy Jean Pantolon','1.149')))
 P.append(('#dbe3ec',pg(3)+BASLIK("Balon gibi,<br>ama jean")+H_('ba0',90,380,790,-3)+ph('ba1',580,440,410,570,4,'50% 30%')+tp(710,418,3)
  +h('arkası da böyle',690,320,-3,54)+L("Üstüne siyah kazak, bitti.")+A('ZAEE Ballon Baggy Jean Pantolon','1.199,99')))
 P.append(('#e5e1ea',pg(4)+BASLIK("Beli lastikli,<br>çaktırma")+H_('wl1',610,390,760,3)+ph('wl0',90,430,430,600,-4,'50% 20%')+tp(230,410,-7)
  +h('lastiği arkada',700,310,-3,54)+L("Önden düz jean gibi duruyor.")+A('Wide Leg Beli Lastikli Premium Baggy Jean Pantolon','1.149,99')))
 P.append(('#e6e0d3',pg(5)+BASLIK("Dünkü ceketin<br>altı bu")+H_('kd0',90,390,740,-3)+H_('kd1',690,350,790,3,2)
  +h('takım<br>olunca',500,590,-4,54)+L("Beyaz dikiş siyahın üstünde ince ince görünüyor.")+A('Kontrast Dikiş Detaylı Baggy Pantolon','1.499,99',500)))
 P.append(('#dde2e6',LG+t(64,136,960,"Hangi paça<br>senin?",160)+num([('ak0',105,480,185,-3,45,460),('yi2',430,470,170,2,365,460),('ba0',770,480,185,3,710,460),('wl1',265,885,170,-3,190,880),('kd0',620,885,180,3,550,880)])
  +h('numaranı yaz, üstünü biz seçelim',64,1286,-1,44)+SON))
if SET=='006':
 P.append(('#e6dfe2',LG+t(64,136,960,"Pazartesiye<br>eşofman",170)+s('zs0',-20,620,420,-5,2)+s('scm1',385,450,350,0,3)+s('nmf0',700,620,420,5,2)
  +h('jean yarın',760,180,-4,60)+KY(480)))
 P.append(('#e4e2dc',pg(1)+BASLIK("Yazı belden<br>paçaya iniyor")+ph('sc0',290,390,520,730,-2,'50% 60%')+tp(470,368,-3)
  +h('beli de yazılı',70,560,-4,50)+h('iki yanda da',835,800,-4,50)+A('Script Yazı Nakış Detay Premium Baggy Eşofman Altı','1.199,99',600)))
 P.append(('#eaddd9',pg(2)+BASLIK("Baştan aşağı<br>el yazısı")+H_('nm0',110,370,725,-3)+H_('nmf0',600,400,700,3,2)
  +h('fümesi de var',710,310,-4,54)+L("Zaee Named Collective, bacağın boyunca nakış.")+A('Özel Seri NMT CLTIVE Nakışlı Ayarlanabilir Paça Baggy Eşofman Altı','999,99')))
 P.append(('#e9e0d2',pg(3)+BASLIK("İmzayı<br>bacağa attık")+H_('zs0',310,370,770,-3)
  +h('Zaee Studio',90,620,-4,58)+h('paça ipi var,<br>istersen daralt',770,900,-4,48)+A('Signature ZAEESTUDIO Baskılı Baggy Ayarlanabilir Eşofman Altı','1.099',620)))
 P.append(('#eadbe0',pg(4)+BASLIK("Altını al,<br>üstü de var")+H_('scm1',130,375,745,-2)+H_('scg1',600,370,790,3,2)
  +h('mürdüm',440,470,-4,54)+h('gri',930,560,-4,54)+L("Üstü Scuba zip hoodie, ayrı satılıyor.")+A('Scuba Oversize Bol Paça Eşofman Altı','1.499,99')))
 P.append(('#dedfe0',pg(5)+BASLIK("Yanlarında<br>deri var")+ph('da0',90,400,480,670,-3,'50% 40%')+tp(250,380,-4)+H_('da1',680,360,770,3)
  +h('aplike',890,560,-4,58)+L("Eskitme siyah, bol paça.")+A('Dark Ronin Özel Seri Deri Aplikeli Ayarlanabilir Paça Baggy Eşofman Altı','1.199')))
 P.append(('#e6dfe2',LG+t(64,136,960,"Hangisiyle<br>evden çıkıyorsun?",140)+ph('sc0',100,440,225,315,-3,'50% 60%')+h('1',40,430,-4,96)+num([('zs0',0,0,1,0,-900,0),('nm0',430,440,180,2,370,430),('zs0',770,440,180,3,700,430),('scm1',285,865,138,-3,200,860),('da2',610,870,185,3,545,860)])
  +h('numaranı yaz, üstünü konuşalım',64,1286,-1,44)+SON))
if SET=='bere':
 P.append(('#e2dcd2',LG+t(64,140,960,"Kırmızısı<br>taştan",170)+s('bz0',170,470,740,-4,3)+h('siyah örgü üstüne',680,370,-3,50)+A('Zstudio Premium Beanie, Koyu Kırmızı','599,99',620)))
 P.append(('#d9e0ea',LG+s('bs0',130,190,820,4,3)+t(64,980,960,"İmzalı<br>bere",170)+h('lacivert üstüne beyaz',560,1010,-3,50)+Z(bil(560,1150,460,'ZAEE Signature Premium Beanie, Lacivert','','449,99'))))
H='<meta charset=utf8><style>'+CSS+'</style>'+''.join(f'<div class=p style="background:{b}">{x}</div>' for b,x in P)
open('post.html','w').write(H)
subprocess.run(['node','cek.js'],check=True)
from PIL import Image
W=Image.new('RGB',(4*640,2*800),'#888')
for i in range(len(P)): W.paste(Image.open(f'out/{i+1}.jpg').resize((632,790),Image.LANCZOS),(i%4*640,i//4*800))
W.save(f't/{SET}.jpg',quality=90)
