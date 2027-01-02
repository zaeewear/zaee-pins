# konsept 7: iki figür (ön, arka), büyüteçli detaylar, kahverengi defter notları
from figur import *
import sys;kk=sys.argv[1]
W,H=2160,2760;Z=.60;A,B=[1-np.load(f'f9{kk}_{i}.npy')[...,0] for i in(1,0)];kA,kB=[json.load(open(f'f9{kk}_{i}.json')) for i in(1,0)]
P=np.zeros((H,W),'f4');yA,yB=330,330;xA,xB=300,1010+30
def koy(F,x,y):
    f=cv2.resize(F,None,fx=Z,fy=Z,interpolation=cv2.INTER_AREA);y1=min(H,y+f.shape[0]);x1=min(W,x+f.shape[1]);s=np.s_[y:y1,x:x1];P[s]=np.maximum(P[s],f[:y1-y,:x1-x])
koy(A,xA,yA);koy(B,xB,yB)
O=np.zeros((H,W),'f4');K=np.zeros((H,W),'f4')
def egri(O,Q,kal=4,koyu=.85,sd=0,am=1.4):
    r=np.random.default_rng(sd);Q=np.array(Q,'f4')+np.stack([np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,8),r.normal(0,am,8)) for _ in(0,1)],1)
    for a,b,u in zip(Q[:-1],Q[1:],np.linspace(0,1,len(Q))):cv2.line(O,tuple(int(v*8) for v in a),tuple(int(v*8) for v in b),float(koyu*(.75+.25*math.sin(u*9+sd))),kal,cv2.LINE_AA,3)
def ok(a,b,sd):a,b=np.array(a,'f4'),np.array(b,'f4');egri(O,[a+(b-a)*u for u in np.linspace(0,1,40)],4,.9,sd,1.);d=(b-a)/np.linalg.norm(b-a);n=np.array([-d[1],d[0]]);cv2.fillPoly(O,[np.int32(np.array([b,b-d*28+n*10,b-d*28-n*10])*8)],.9,cv2.LINE_AA,3)
def det(F,src,r,C,R,hed,sd):
    M=np.float32([[R/r,0,R-src[0]*R/r],[0,R/r,R-src[1]*R/r]]);t=cv2.warpAffine(F,M,(2*R,2*R),flags=cv2.INTER_CUBIC,borderValue=0);yy,xx=np.mgrid[:2*R,:2*R];m=np.clip(R-np.hypot(xx-R+.5,yy-R+.5),0,1);s=np.s_[C[1]-R:C[1]+R,C[0]-R:C[0]+R];P[s]=P[s]*(1-m)+t*m;egri(O,[(C[0]+R*math.cos(v),C[1]+R*math.sin(v)) for v in np.linspace(0,2*math.pi+.1,160)],5,.92,sd,1.6)
    h=np.array(hed,'f4');v=h-np.array(C);v/=np.linalg.norm(v);ok(np.array(C)+v*R,h,sd)
u=lambda k,x,y:(k['ox']+x*2.2*k['k1'],k['oy']+y*2.2*k['k1']);v_=lambda k,x,y:(k['px']+x*2.2*k['k2'],k['py']+y*2.2*k['k2'])
sA=lambda p:(xA+p[0]*Z,yA+p[1]*Z);sB=lambda p:(xB+p[0]*Z,yB+p[1]*Z)
f_=lambda x,y:(x/560*1700,y/560*1700)
D={'m':[(A,(950,500),150,(205,640),165,sA,4),(A,(833,1330),130,(195,1250),160,sA,5),(A,(1091,1734),110,(195,1850),155,sA,6),(B,(850,720),260,(1930,580),180,sB,7)],
'h':[(A,(1010,610),150,(205,640),165,sA,4),(A,(850,1490),150,(195,1250),160,sA,5),(A,(1115,1860),110,(195,1850),155,sA,6),(B,(850,640),240,(1930,580),180,sB,7)],
'd':[(A,(800,640),150,(205,640),165,sA,4),(A,(605,1058),170,(195,1250),160,sA,5),(A,(1108,1673),110,(195,1850),155,sA,6),(B,(848,665),270,(1930,580),180,sB,7)],
'p':[(A,(760,620),170,(205,640),165,sA,4),(A,(500,1500),150,(195,1250),160,sA,5),(A,(1115,1680),105,(195,1850),155,sA,6),(B,(848,470),220,(1930,580),180,sB,7)],'v':[(A,(215,402),60,(205,690),165,sA,4),(A,(362,254),52,(1090,300),165,sA,5),(A,(160,908),42,(195,1650),155,sA,6),(B,(280,255),85,(1925,540),180,sB,7)],
'u':[(A,(255,330),62,(205,690),165,sA,4),(A,(360,262),55,(1090,300),165,sA,5),(A,(352,595),48,(195,1650),155,sA,6),(B,(132,330),75,(1925,560),180,sB,7)],
'g':[(A,(302,270),42,(1090,300),165,sA,4) if 0 else (A,(278,262),46,(205,640),165,sA,4),(A,(363,617),48,(195,1650),155,sA,6),(B,(345,380),95,(1925,560),185,sB,7)],
'c':[(A,(190,300),80,(205,640),165,sA,4),(A,(112,470),62,(190,1300),155,sA,5),(A,(370,706),48,(195,1950),150,sA,6),(B,(282,282),58,(1925,520),175,sB,7)],
's':[(A,(337,294),42,(1090,300),165,sA,4),(A,(278,520),80,(205,900),165,sA,5),(A,(363,608),48,(195,1650),155,sA,6),(B,(270,205),100,(1925,560),180,sB,7)],
't':[(A,(277,292),165,(205,640),170,sA,4),(A,(363,615),46,(195,1700),155,sA,6),(B,(280,300),110,(1930,560),185,sB,7)],
'k':[(A,(188,262),70,(205,640),165,sA,4),(A,(222,382),78,(195,1250),160,sA,5),(A,(353,632),50,(195,1850),155,sA,6),(B,(280,215),105,(1925,560),180,sB,7)],
'e':[(A,(236,195),75,(205,640),165,sA,4),(A,(192,525),85,(195,1250),160,sA,5),(A,(358,645),52,(195,1850),155,sA,6),(B,(282,345),100,(1930,580),180,sB,7)]}[kk]
def har(F_,p,r):
    if kk in 'dpmh':return p,r
    i=int(F_ is A);e=json.load(open(f'eski/f7{kk}_{i}.json'));j=(kB,kA)[i];x,y=f_(*p);a,b,k=('px','py','k2') if p[1]>560 else ('ox','oy','k1');t=j[k]/e[k];return (j[a]+(x-e[a])*t,j[b]+(y-e[b])*t),r*t
for F_,p,r,C,R,sk,sd in D:q,r=har(F_,p,r);det(F_,q,r,C,R,sk(q),sd)
im=Image.new('L',(W*2,H*2),0);d=ImageDraw.Draw(im)
def yz(t,x,y,b=72,a='lm'):
    fo=ImageFont.truetype('fonts/Caveat.ttf',b*2);fo.set_variation_by_axes([460])
    for i,s in enumerate(t.split('\n')):d.text((x*2,(y+i*b*.95)*2),s,font=fo,fill=255,anchor=a)
if kk=='m':
    yz('Minimal deri ceket',80,130,118);yz('altında bol paça Dragon eşofman',84,228,68)
    yz('klasik\nyaka',110,860);yz('metal fermuar,\ndüz etek',65,1465);yz('Dragon\nnakışı',105,2060);yz('sırtta tek roba\ndikişi',1735,295,66)
    N='Not: gövde düz, baskı ve logo yok.\nKol düşük omuzdan iner.'
elif kk=='h':
    yz('Kapüşonlu mont',80,130,118);yz('altında bol paça 444 eşofman',84,228,68)
    yz('geniş\nkapüşon',95,860);yz('lastikli etek',80,1465);yz('444\nnakışı',115,2060);yz('kapüşon\nüç parça',1790,295,66)
    N='Not: fermuar boydan, cepler yanda.\nEtek ve bilek lastikli.'
elif kk=='d':
    yz('Bomber deri ceket',80,130,118);yz('altında bol paça Blade Star eşofman',84,228,68)
    yz('çıtçıtlı\nkapak',100,860);yz('biyeli cep',75,1465);yz('Blade Star\nnakışı',90,2060);yz('sırtta tek\nroba dikişi',1750,295,66)
    N='Not: gövde bol, etek lastikli.\nKol düşük omuzdan iner.'
elif kk=='p':
    yz('Boxy bomber',80,130,118);yz('içinde beyaz tişört, altında Tribal Star eşofman',84,228,68)
    yz('ribana yaka',75,860);yz('ribana\nmanşet',100,1465);yz('Tribal Star\nnakışı',85,2060);yz('sırtı düz,\nyaka dik',1770,295,66)
    N='Not: gövde kısa ve geniş.\nEtek lastikli, belde toplar.'
elif kk=='v':
    yz('Street ceket',80,130,118);yz('altında bol paça Creation eşofman',84,228,68)
    yz('iki yama cep',85,895);yz('göğüste\nfermuarlı cep',1275,300);yz('paça\nipi',130,1860);yz('sırtta omuz\ndikişi',1790,245,66)
    N='Not: kol düşük omuzdan başlar.\nSırt düz, dikiş omuzda.'
elif kk=='u':
    yz('Panel kot ceket',80,130,118);yz('oversize, altında Dragon eşofman',84,228,68)
    yz('metal\ndüğmeler',100,905);yz('kapaklı\ngöğüs cebi',1275,300);yz('Dragon\nnakışı',105,1860);yz('kol boyunca\ndikiş',1790,265,66)
    N='Not: kol iki panelden oluşur.\nDikiş omuzdan manşete iner.'
elif kk=='g':
    yz('Sakura nakışlı zip',80,130,118);yz('altında bol paça 777 eşofman',84,228,68)
    yz('iki uçlu\nfermuar',100,865);yz('777\nnakışı',115,1860);yz('sırtta çiçekli\nağaç nakışı',1745,265,66)
    N='Not: nakış sağ omuzdan bele iner.\nÖnü düz, cepler kanguru.'
elif kk=='c':
    yz('Shadow zip',80,130,118);yz('altında bol paça Flash eşofman',84,228,68)
    yz('omuzdan inen\nkıvrım',70,865);yz('dirsekte\naynı çizgi',70,1515);yz('Flash\nnakışı',110,2155);yz('ensede yıldızlı\nlogo',1745,265,66)
    N='Not: çizgiler ince nakış.\nÖnde ve arkada simetrik.'
elif kk=='s':
    yz('STAR double zip',80,130,118);yz('altında bol paça Dino eşofman',84,228,68)
    yz('göğüste\nSTAR nakışı',1285,280);yz('iki uçlu\nfermuar',110,1110);yz('Dino\nnakışı',110,1855);yz('sırtı düz,\nkapüşon bol',1870,810,66)
    N='Not: fermuar alttan da açılır.\nKol düşük omuzdan iner.'
elif kk=='t':
    yz('Kanat tişört',80,130,118);yz('önü baskılı, sırtı taşlı; altında Flame eşofman',84,228,68)
    yz('Zaeestudio\nbaskısı',85,860);yz('Flame\nnakışı',110,1905);yz('sırtta omurga\nve kanat',1770,240,66)
    N='Not: kanat omuzdan bele iner.\nOmurga sırtın tam ortasında.'
elif kk=='k':
    yz('Kontrast dikiş takım',80,130,118);yz('fermuarlı hoodie, bol paça Dumbbell eşofman',84,228,68)
    yz('omuzda biye',80,860);yz('bel oyuğu\nbiyeyle çizili',70,1465);yz('Dumbbell\nnakışı',90,2060);yz('kapüşonda biye',1745,325,70)
    N='Not: biye omuzdan manşete iner.\nBeyaz çizgi, siyah kumaş.'
else:
    yz('Ekose gömlek',80,130,118);yz('içinde beyaz tişört, altında Ghost eşofman',84,228,68)
    yz('sivri yaka',95,860);yz('lastikli etek',80,1465);yz('Ghost\nnakışı',100,2060);yz('sırtta iki pili',1790,345,70)
    N='Not: etek lastikli, belde toplar.\nKol bol, manşet düğmeli.'
yz('ön',sA((850,0))[0],2380,84,'mm');yz('arka',sB((850,0))[0]+40,2380,84,'mm');yz(N,1010,2510,66);yz('zaeegiyim.com.tr',90,2640,66)
def ig(X,Y):
    egri(K,np.linspace((X,Y),(X+250,Y-70),30),5,.8,81,.6);egri(K,[(X+215+22*math.cos(v),Y-60+7*math.sin(v)-6*math.cos(v)) for v in np.linspace(0,6.4,40)],3,.8,82,.3);egri(K,[(X+215+w*170,Y-60+46*math.sin(w*7)*(.4+w)) for w in np.linspace(0,1,80)],3,.75,83,.8)
ig(500,2640)
K=np.maximum(bl(K,.7),np.array(im.resize((W,H),3)).astype('f4')/255);K=eg(K,9,60,1.2)*np.clip(.86+gur(8,(H,W),1.3)*.12+gur(7,(H,W),50)*.08,0,1)
I=1-(1-P)*(1-bl(O,.7)*.88);pg=np.array([.985,.972,.945],'f4')*(1+gur(2,(H,W),1.1)*.007+gur(4,(H,W),260)*.006)[...,None];pg=pg*(1-I[...,None])+.13*I[...,None];pg=pg*(1-K[...,None]*.88)+np.array([.47,.31,.17],'f4')*K[...,None]*.88
l=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');l=l.crop(l.point(lambda v:255*(v<128)).getbbox());l=l.resize((300,int(l.height*300/l.width)),3);v=(1-np.array(l).astype('f4')/255)[...,None]*.88;y=2610;pg[y:y+l.height,W-395:W-95]=pg[y:y+l.height,W-395:W-95]*(1-v)+.13*v
o=Image.fromarray(np.uint8(pg.clip(0,1)*255+.5));o.save(f'f9{kk}.jpg',quality=96,subsampling=0);o.resize((1080,1380),3).save(f'f9{kk}_p.jpg')
