# konsept 7: iki figür (ön, arka), büyüteçli detaylar, kahverengi defter notları
from figur import *
W,H=2160,2760;Z=.60;A,B=[1-np.load(f'f7b_{i}.npy')[...,0] for i in(1,0)];kA,kB=[json.load(open(f'f7b_{i}.json')) for i in(1,0)]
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
S_='zaee-edition-nakisli-premium-oversize-cropped-zipper';a,m=kesim(S_,0,3.);D1=1-kursun_(a,m,71,.40)[...,0]
q=lambda x,y:(x*2.2*3,y*2.2*3)
p=u(kA,367,352);det(D1,q(367,352),190,(235,560),190,(sA(p)[0]-18,sA(p)[1]),3)
p=u(kA,300,335);det(D1,q(300,335),200,(1075,300),165,(sA(p)[0]+12,sA(p)[1]-8),4)
p=v_(kA,115,722);det(A,v_(kA,120,712),95,(215,2150),170,sA(v_(kA,118,722)),5)
p=u(kB,300,262);det(B,u(kB,300,255),260,(1935,560),180,(sB(u(kB,345,255))[0],sB(u(kB,345,255))[1]),6)
im=Image.new('L',(W*2,H*2),0);d=ImageDraw.Draw(im)
def yz(t,x,y,b=72,a='lm'):
    fo=ImageFont.truetype('fonts/Caveat.ttf',b*2);fo.set_variation_by_axes([460])
    for i,s in enumerate(t.split('\n')):d.text((x*2,(y+i*b*.95)*2),s,font=fo,fill=255,anchor=a)
yz('ZAEE Edition takım',80,130,118);yz('cropped zip hoodie ve bol eşofman',84,228,68)
yz('göğüste imza\nnakışı',90,810);yz('metal fermuar,\nuzun çekecek',1260,270);yz('sırtı sade',1830,800,70);yz('paça ipi,\nayarlı',90,2375)
yz('ön',sA((850,0))[0],2330,84,'mm');yz('arka',sB((850,0))[0],2330,84,'mm')
yz('Not: hoodie belde biter,\nboyu uzun gösterir.\nKol bol, manşet dar.',1010,2490,66);yz('zaeegiyim.com.tr',90,2640,66)
def ig(X,Y):
    egri(K,np.linspace((X,Y),(X+250,Y-70),30),5,.8,81,.6);egri(K,[(X+215+22*math.cos(v),Y-60+7*math.sin(v)-6*math.cos(v)) for v in np.linspace(0,6.4,40)],3,.8,82,.3);egri(K,[(X+215+w*170,Y-60+46*math.sin(w*7)*(.4+w)) for w in np.linspace(0,1,80)],3,.75,83,.8)
ig(500,2640)
K=np.maximum(bl(K,.7),np.array(im.resize((W,H),3)).astype('f4')/255);K=eg(K,9,60,1.2)*np.clip(.86+gur(8,(H,W),1.3)*.12+gur(7,(H,W),50)*.08,0,1)
I=1-(1-P)*(1-bl(O,.7)*.88);pg=np.array([.985,.972,.945],'f4')*(1+gur(2,(H,W),1.1)*.007+gur(4,(H,W),260)*.006)[...,None];pg=pg*(1-I[...,None])+.13*I[...,None];pg=pg*(1-K[...,None]*.88)+np.array([.47,.31,.17],'f4')*K[...,None]*.88
l=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');l=l.crop(l.point(lambda v:255*(v<128)).getbbox());l=l.resize((300,int(l.height*300/l.width)),3);v=(1-np.array(l).astype('f4')/255)[...,None]*.88;y=2610;pg[y:y+l.height,W-395:W-95]=pg[y:y+l.height,W-395:W-95]*(1-v)+.13*v
o=Image.fromarray(np.uint8(pg.clip(0,1)*255+.5));o.save('f7b.jpg',quality=96,subsampling=0);o.resize((1080,1380),3).save('p1.jpg')
