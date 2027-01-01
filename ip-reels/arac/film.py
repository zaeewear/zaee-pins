"""ZAEE ip filmi. python3 film.py <çalışma klasörü> <logo.webp> kare <t,t,...> | parca <i> <n>"""
import sys,os,glob,functools,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from ip import *
cv2.setNumThreads(1)
S,LOGO=sys.argv[1:3]; W,H=1080,1920; FPS=30; SURE=24.6
PO=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../foto/')
M=doku(S+'/doku.npz'); BEY=(.95,.94,.95); KIR=(.80,.045,.095); SIY=(.055,.055,.06)
kl=lambda x,a=0,b=1:min(b,max(a,x))
def e3(t,a,b): x=kl((t-a)/(b-a)); return 1-(1-x)**3
def eio(t,a,b): x=kl((t-a)/(b-a)); return 16*x**5 if x<.5 else 1-(-2*x+2)**5/2
def sm(t,a,b): x=kl((t-a)/(b-a)); return x*x*(3-2*x)
mix=lambda a,b,k:a*(1-k)+b*k
F=lambda ad,p:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{ad}.otf',p)
# ---- kamera
class Kam:
    def __init__(s,x,y,z=1,roll=0,ty=0,tx=0,kx=0,ky=0):
        f=2400.; cr,sr=np.cos(roll),np.sin(roll); cy,sy=np.cos(ty),np.sin(ty); cx,sx=np.cos(tx),np.sin(tx)
        R=np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[cr,-sr,0],[sr,cr,0],[0,0,1]])
        K=np.array([[f,0,W/2+kx],[0,f,H/2+ky],[0,0,1]]); A=np.stack([R[:,0]*z,R[:,1]*z,-R[:,0]*z*x-R[:,1]*z*y+np.array([0,0,f])],1); s.H=K@A; s.z=z
    def p(s,P):
        P=np.asarray(P,float); q=np.c_[P[:,:2],np.ones(len(P))]@s.H.T; w=q[:,2:]; return q[:,:2]/w,2400./w[:,0]
def serit(im,k,P,r,renk=BEY,s0=0,adim=None,**kw):
    """dünya eğrisi -> ekran; r dünya yarıçapı"""
    r_ek=r*k.z; Q,s=yol(P,max(1.2,min(.15*r_ek,12))/k.z); q,w=k.p(Q); ip(im,q,r*k.z*w,(s+s0)/r,M,renk=renk,**kw)
# ---- katman
class Kat:
    def __init__(s,a): # RGBA uint8 -> premult float pyramid
        a=np.asarray(a).astype('f4')/255
        if a.shape[2]==3: a=np.dstack([a,np.ones(a.shape[:2],'f4')])
        a=a[...,[2,1,0,3]].copy(); a[...,:3]*=a[...,3:]; s.p=[a]
        while min(s.p[-1].shape[:2])>24 and len(s.p)<7: b=s.p[-1]; s.p.append(cv2.resize(b,(max(1,b.shape[1]//2),max(1,b.shape[0]//2)),interpolation=cv2.INTER_AREA))
def koy(im,k,L,x,y,w,al=1):
    if al<=.003: return
    a0=L.p[0]; h=w*a0.shape[0]/a0.shape[1]; c,_=k.p(np.array([[x,y],[x+w,y],[x+w,y+h],[x,y+h]])); mn=np.floor(c.min(0))-1; mx=np.ceil(c.max(0))+2
    X0,Y0=int(max(0,mn[0])),int(max(0,mn[1])); X1,Y1=int(min(W,mx[0])),int(min(H,mx[1]))
    if X1-X0<1 or Y1-Y0<1: return
    lv=int(kl(np.floor(np.log2(max(1,a0.shape[1]/max(1,np.linalg.norm(c[1]-c[0]))))+.25),0,len(L.p)-1)); a=L.p[lv]; ah,aw=a.shape[:2]
    G=cv2.getPerspectiveTransform(np.float32([[0,0],[aw,0],[aw,ah],[0,ah]]),np.float32(c-[X0,Y0]))
    o=cv2.warpPerspective(a,G,(X1-X0,Y1-Y0),flags=cv2.INTER_LINEAR)*al; R=im[Y0:Y1,X0:X1]; R*=1-o[...,3:]; R+=o[...,:3]
@functools.lru_cache(512)
def yazi(t,ad,px,renk):
    f=F(ad,px); b=f.getbbox(t); w=int(f.getlength(t))+px//2; i=Image.new('RGBA',(w,int(px*1.5)),renk+(0,)); ImageDraw.Draw(i).text((px//4,px*.15),t,font=f,fill=renk+(255,)); return Kat(i),w
def yaz(im,k,t,x,y,px,renk=(255,255,255),ad='InterDisplay-Bold',al=1,orta=False):
    """px dünya boyu; 2x çizilir"""
    if not t: return 0
    L,w=yazi(t,ad,int(px*2),renk); koy(im,k,L,x-px/4-(w/4-px/4 if orta else 0),y,w/2,al); return w/2-px/2
def yuvar(w,h,r,renk,a=255):
    i=Image.new('RGBA',(w*3,h*3),renk+(0,)); ImageDraw.Draw(i).rounded_rectangle((0,0,w*3-1,h*3-1),r*3,fill=renk+(a,)); return Kat(i.resize((w,h),Image.LANCZOS))
lg=Image.open(LOGO).convert('RGBA'); _a=np.asarray(lg).astype(float); la=(_a[...,3]*(1-_a[...,:3].mean(2)/255)).astype('u1')
def logo(renk): a=np.zeros(la.shape+(4,),'u1'); a[...,:3]=renk; a[...,3]=la; return a
i=Image.new('RGBA',(480,480),(255,255,255,0)); ImageDraw.Draw(i).ellipse((2,2,477,477),fill=(244,243,245,255)); l=Image.fromarray(logo((12,12,14))).resize((336,85),Image.LANCZOS); i.alpha_composite(l,(72,198)); AV=Kat(i)
i=Image.new('RGBA',(480,480),(0,0,0,0)); ImageDraw.Draw(i).ellipse((2,2,477,477),fill=(14,14,16,255)); i.alpha_composite(Image.fromarray(logo((255,255,255))).resize((336,85),Image.LANCZOS),(72,198)); AVK=Kat(i)
def poster(ad,w,r=34):
    """3:4 fotoğraf, yuvarlak köşe"""
    g=Image.open(PO+ad).convert('RGB'); q,h=g.size
    if q*4>h*3: n=h*3//4; g=g.crop(((q-n)//2,0,(q-n)//2+n,h))
    else: n=q*4//3; g=g.crop((0,(h-n)//2,q,(h-n)//2+n))
    g=g.resize((w,w*4//3),Image.LANCZOS).convert('RGBA'); m=Image.new('L',(w*2,w*4//3*2)); ImageDraw.Draw(m).rounded_rectangle((0,0,m.width-1,m.height-1),r*2*w/820,fill=255); g.putalpha(m.resize(g.size,Image.LANCZOS)); return g
KART=[('1-bere.jpg','Bere mi arıyorsun?'),('2-hoodie.jpg','Nakışlı hoodie mi?'),('3-esofman.jpg','Ya ZAEE eşofman?'),('4-yildiz.jpg','Yıldıza yakından bak.')]
BTN=yuvar(240,92,46,(244,243,245)); HAL=Kat((lambda i:(ImageDraw.Draw(i).ellipse((6,6,393,393),outline=(255,255,255,255),width=7),i)[1])(Image.new('RGBA',(400,400),(255,255,255,0)))); CUR=yuvar(6,84,3,(90,140,255))
AX=-400; ADIM=1750; KW=740; KX=-300   # kartlar
ky=lambda i:900+i*ADIM
# hoodie üstündeki yıldız (2000x3000 afiş koordinatı)
Yp=np.array([(80,290),(357,155),(190,368),(302,287),(378,398),(265,343),(127,432),(277,232),(163,318)],float); Yk=np.array([(224,147),(247,190),(190,247)],float)
yk=KW/3072; O3=np.array([KX,ky(3)+130.])
def afis(P): return O3+(P*.5357+[2445.8,2860.5])*yk  # yakın çekim ızgarası -> 4-yildiz.jpg (3072x4096) -> dünya
YA,YB=afis(Yp),afis(Yk); YM=(YA.min(0)+YA.max(0))/2
_c={}
def onb(k,f):
    if k not in _c: _c[k]=f()
    return _c[k]
def duvar():
    L=sorted(os.listdir(PO+'duvar')); r=np.random.default_rng(7); C,Rw,w=13,12,250; g=Image.new('RGBA',(C*320,Rw*413),(0,0,0,0)); T=[poster('duvar/'+n,w,40) for n in L]; son=[]
    for c in range(C):
        for y in range(Rw):
            k=next(k for k in r.permutation(len(T)) if k not in son[-45:]); son.append(k); g.alpha_composite(T[k],(c*320+52,y*413+12+(c%2)*55))
    return Kat(g)
def zemin(im,b): im[:]=b
def sal(t,a=1,f=1): return a*(np.sin(t*2.1*f)+.5*np.sin(t*3.7*f+1))
def asili(P0,P1,t,a=16,n=9,hiz=0):
    u=np.linspace(0,1,n); x=P0[0]+(P1[0]-P0[0])*u+np.sin(np.pi*u)*(a*np.sin(t*2.6-u*4)+hiz)+np.sin(2*np.pi*u)*a*.7*np.sin(t*1.9+1); return catmull(np.c_[x,P0[1]+(P1[1]-P0[1])*u],30)
def dilim(Q,a,b):
    """yol uzunluğuna göre parça"""
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; a,b=max(a,0),min(b,d[-1]); 
    if b-a<1e-3: return None,0
    s=np.r_[a,d[(d>a)&(d<b)],b]; return np.stack([np.interp(s,d,Q[:,0]),np.interp(s,d,Q[:,1])],1),a
boy=lambda Q:np.linalg.norm(np.diff(Q,axis=0),axis=1).sum()
# logo (972x218 birim) dünya: genişlik 900
LK=900/972.; lp=lambda P:(np.array(P,float)-[500,126])*LK
ANA=yuvarla(lp([(16,39),(224,39),(24,213),(276,213),(360,26),(446,213),(722,213)]),15)
BAR=[lp([(508,39),(984,39)]),lp([(508,126),(722,126)]),lp([(770,126),(984,126)]),lp([(770,213),(984,213)])]
# ---------------- sahneler
def ust(t):  # 0 - 9.9 sn: makro, gönderi, kartlar
    im=np.empty((H,W,3),'f4'); im[:]=(.047,.039,.039)
    # kamera
    z=np.exp(mix(np.log(13.5),0,eio(t,1.55,2.75))); k1=eio(t,1.55,2.75)
    cx=AX+sal(t,2.0)*(1-k1)+400*k1/z; cy=-118+14*t*(1-k1)+158*k1/z; roll=mix(.98+.05*t,0,k1)
    T=[5.0,6.15,7.25,8.35]; hedef=[ky(i)+600 for i in range(4)]; v=0; tl=0
    for a,h in zip(T,hedef):
        q=eio(t,a,a+.62); cy=mix(cy,h,q); v+=np.sin(np.pi*q)
    for i,a in enumerate(T):
        s_=(-1)**i; q=sm(t,a,a+.55); tl=mix(tl,s_*(.20-.10*sm(t,a+.3,a+1.3)),q)
    k4=eio(t,9.15,10.35); tl*=1-k4; z2=1+.045*sm(t,2.8,5)+.05*v
    z*=z2*np.exp(np.log(20.0)*k4); m=1-(1-k4)**1.0
    # yıldıza dalış: ekran merkezini yıldıza yaklaştır
    gz=min(1,(1-1/np.exp(np.log(20.0)*k4))/(1-1/20.)); cx=mix(cx,YM[0],gz); cy=mix(cy,YM[1],gz); roll+=.05*v
    K=Kam(cx,cy,z,roll+.02*tl,ty=tl*1.1,tx=-.35*abs(tl))
    kart_al=1-sm(t,10.35,10.95)
    # gönderi
    a1=sm(t,2.35,2.9); hz=-v*60
    if t<6.2:
        gon=sm(t,4.45,4.7); yaz(im,K,'Yeni gönderi',0,-420,40,ad='Inter-SemiBold',al=a1*(1-gon),orta=True)
        yaz(im,K,'zaeestudio',-285,-212,40,ad='Inter-SemiBold',al=a1); yaz(im,K,'şimdi',-45,-209,36,(135,133,140),'Inter-Regular',al=a1*gon)
        tx='Bugün ne giysek?'; n=int(kl((t-2.75)/1.25)*len(tx)+.001); w=yaz(im,K,tx[:n],-285,-150,86,al=a1)
        if t<4.45 and (int(t*3)%2==0 or 0<n<len(tx)): koy(im,K,CUR,-285+w+6,-134,5.5,a1)
        b=1-.07*np.exp(-((t-4.33)/.07)**2); koy(im,K,BTN,390-120*b,180-46*b,240*b,a1*(1-gon)*(1 if n==len(tx) else .35)); yaz(im,K,'Paylaş',390,148,42,(14,14,16),'Inter-SemiBold',al=a1*(1-gon),orta=True)
        q=kl((t-4.3)/.5)
        if 0<q<1: koy(im,K,HAL,390-60-130*q,180-60-130*q,120+260*q,(1-q)*.8)
    # ipler (avatarların arkasında)
    ys=[-180]+[ky(i)+40 for i in range(4)]
    r=mix(15.5,13,k1)
    if t<2.95 or t<6.2:
        alt=mix(150,ys[1],eio(t,4.45,5.2)); Pk=asili((AX,-180),(AX,alt),t,mix(5,17,k1),hiz=hz*.4)
        if t<2.6: Pk=np.vstack([[AX-3,-420],Pk]) if k1<.4 else Pk
        serit(im,K,Pk,r,s0=0)
    for i in range(4):
        if abs(cy-ky(i)-600)>2600: continue
        y=ky(i); a=kart_al*sm(t,4.35,4.6)
        if i<3: 
            if t>4.5: serit(im,K,asili((AX,ys[i+1]),(AX,ys[i+2]),t+i,20,hiz=hz),13)
        koy(im,K,onb(f'k{i}',lambda:Kat(poster(KART[i][0],1100 if i<3 else 3072))),KX,y+130,KW,a); im[:]=cv2.GaussianBlur(im,(0,0),.16*K.z) if i==3 and K.z>5 and a>0 else im; koy(im,K,AV,AX-58,y-20,116,a)
        yaz(im,K,KART[i][1],-310,y+27,68,al=a); yaz(im,K,'zaeestudio',-308,y-28,34,(170,168,176),'Inter-Medium',al=a)
    if t<6.2: koy(im,K,AV,AX-62,-242,124,a1 if t<3 else 1)
    if t<3.2: koy(im,K,AV,AX-26,124,52,a1*(1-sm(t,3.0,3.2)))
    elif t<4.9: koy(im,K,AV,AX-26,mix(124,ys[1]-26,eio(t,4.45,5.2)),52,1-sm(t,4.45,4.6))
    # açılış yazısı
    if t<1.9:
        N=Kam(0,0,1); a=sm(t,.12,.4)*(1-sm(t,1.45,1.7)); yaz(im,N,'Her şey',-470,410+30*(1-e3(t,.1,.6)),104,al=a); a=sm(t,.3,.6)*(1-sm(t,1.45,1.7)); yaz(im,N,'bir iple başlar.',-470,522+30*(1-e3(t,.3,.8)),104,al=a)
    if t>9.5: yildiz(im,K,t)
    return im
def yildiz(im,K,t):
    """kırmızıya dönen ip, hoodie üstündeki yıldızın çevresini çizer"""
    r=.84; A=np.vstack([YA,YA[:1]]); A=np.roll(YA,-5,0); A=yuvarla(A,1.5,True)  # alt uçtan başla
    C=np.r_[[A[0]+[60,70]],[A[0]+[32,46]],[A[0]+[8,22]],[A[0]]]; giris=catmull(C,30)
    tam=np.vstack([giris,A[1:],A[1:9]]); Lg,Lt=boy(giris),boy(tam); q=sm(t,9.85,11.05); bas=q*Lt; kuy=Lg*eio(t,10.9,11.5)
    c=sm(t,11.15,11.4); renk=tuple(mix(np.array(BEY),np.array(KIR),c)); vur=1+.10*np.exp(-((t-11.42)/.09)**2)+.02*np.sin(t*5)*c
    P,s0=dilim(tam,kuy,bas)
    if P is not None and len(P)>3: serit(im,K,YM+(P-YM)*vur,r*vur,renk,s0,golge=.35)
    B=yuvarla(YB,.8,True); P,s0=dilim(B,0,eio(t,10.7,11.35)*boy(B))
    if P is not None and len(P)>3: serit(im,K,YM+(P-YM)*vur,r*.9*vur,renk,s0,golge=.35)
def yildizs(t):  # 10.5-12.3
    im=np.empty((H,W,3),'f4'); im[:]=(.047,.039,.039); u=t-11.; x=eio(t,11.95,12.55)
    K=Kam(YM[0]+x*62,YM[1]+.8*sm(u,0,.6),20.9*(1+.02*u),.02*np.sin(u*2)+.10*x); yildiz(im,K,t); N=Kam(x*1240,0,1)
    a=sm(t,11.2,11.5); yaz(im,N,'STAR',0,560+40*(1-e3(t,11.2,11.7)),150,al=a,orta=True); return im
def dikis(t):  # 12.25 - 14.3 zikzak
    im=np.empty((H,W,3),'f4'); im[:]=(.047,.039,.039); x0=1240*(1-eio(t,11.95,12.55)); ck=eio(t,13.95,14.5); K=Kam(-x0,ck*1500,1+.10*sm(t,12.4,14.2),.03*np.sin(t*1.3)-.05,ty=.22-.16*sm(t,12.3,14.2))
    n=15; X=np.linspace(-430,430,n); am=np.array([150+105*np.sin(i*1.7)*np.cos(i*.9+t*4.2) for i in range(n)]); amp=e3(t,12.45,13.3)
    Z=[(-3200,40),(-600,40)]+[(X[i],(-1)**i*am[i]*amp*sm(t,12.45+i*.035,12.75+i*.035)+10) for i in range(n)]+[(600,40),(1600,40)]
    P=yuvarla(Z,26); L=boy(P); P,s0=dilim(P,0,mix(1250,L,sm(t,11.9,12.75))); serit(im,K,P,17,s0=s0)
    a=sm(t,12.6,12.9); koy(im,K,AV,-460,-560,116,a); yaz(im,K,'zaeestudio',-315,-566,36,(170,168,176),'Inter-Medium',al=a); tx='ZAEE ZAEE ZAEE'; yaz(im,K,tx[:5*int(kl((t-12.45)/.75)*3+.001)],-317,-520,92); return im
def beyaz(t):  # 14.2 - 18.2
    im=np.empty((H,W,3),'f4'); im[:]=mix(.047,.925,sm(t,14.14,14.30))
    k=e3(t,14.2,15.6); z=mix(2.1,.60,k)*(1+.05*(t-15.6)*(t>15.6)); q=eio(t,15.75,16.5); dal=eio(t,17.45,18.25); DW=4160; D=onb('duvar',duvar); Lh=12*413
    cy=mix(mix(-500,0,eio(t,14.0,14.6)),4200,q); z=mix(z,1,q); cy+=2300*dal; z*=1+.5*dal; K=Kam(mix(60-90*(t-14.2),0,q),cy,z,mix(mix(.0,-.20,k),0,q),ty=mix(mix(.1,.42,k),0,q),tx=mix(mix(0,.38,k),0,q))
    al=sm(t,14.14,14.30)
    if t<16.5:
        for c in range(0,14):
            X=-DW/2+c*320+14; serit(im,K,np.array([(X+7*np.sin(y*.004+c+t*2),y) for y in np.linspace(-Lh/2-100,Lh/2+150,60)]),4.2,SIY,ks=.1)
        koy(im,K,D,-DW/2,-Lh/2,DW,al)
    if t>15.7:
        y=4200; 
        serit(im,K,asili((-400,2600),(-400,y-150),t,12),13,SIY,ks=.12); koy(im,K,AVK,-462,y-212,124); yaz(im,K,'zaeestudio',-285,y-212,40,(14,14,16),'Inter-SemiBold'); yaz(im,K,'şimdi',-45,y-209,36,(135,133,140),'Inter-Regular')
        tx='Hepsi tek imza.'; yaz(im,K,tx[:int(kl((t-16.35)/.65)*len(tx)+.001)],-285,y-150,86,(14,14,16))
    # siyah ip süpürür ve ekranı kaplar
    if t>17.1:
        P=catmull([(-400,y-90),(-425,y+330),(-170,y+640),(230,y+700),(470,y+1000),(330,y+1500),(-150,y+1900),(-500,y+2500)],40); P,s0=dilim(P,0,boy(P)*mix(0,1,sm(t,17.1,17.95)))
        ters=sm(t,17.72,17.9)
        if ters>0: im[:]=im*(1-ters)+ters*np.array((.047,.039,.039),'f4')
        if P is not None and len(P)>3: serit(im,K,P,mix(13,24,sm(t,17.5,18)),tuple(mix(np.array(SIY),np.array(BEY),ters)),s0,ks=.1)
    return im
def son(t):   # 18.0 - bitiş
    im=np.empty((H,W,3),'f4'); im[:]=(.047,.039,.039); g=catmull([(-900,900),(-980,420),(-860,60),(-640,-60),tuple(ANA[0])],40); tam=np.vstack([g,ANA[1:]]); Lg,Lt=boy(g),boy(tam)
    q=kl((t-18.0)/2.0); q=q*q*(3-2*q); bas=Lt*mix(.22,1,q); kuy=Lg*eio(t,19.7,20.3)
    tip,_=dilim(tam,bas-1,bas); tip=tip[-1]; zz=mix(2.7,3.7,sm(t,19.9,20.3)); u=eio(t,20.75,21.5); z=np.exp(mix(np.log(zz),0,u))
    hx=mix(tip[0]-60,-135,sm(t,19.55,20.3)); hy=mix(tip[1]*.5,10,sm(t,19.55,20.3)); K=Kam(hx*(1-u),hy*(1-u)+30*u,z*(1+.03*sm(t,21.5,SURE)),mix(-.10+.22*sm(t,18,20.8),0,u),ty=mix(.25-.30*sm(t,18.3,20.9),0,u))
    R=44*LK/2*1.06
    for i,b in enumerate(BAR): # barlar ekran dışından süzülür
        a=21.05+i*.11; h=eio(t,a,a+.95)
        if h<=0: continue
        c=b[::-1]; G=catmull([(1250+i*70,820-i*40),(900,560-i*30),(620,300+i*18),(c[0][0]+150,c[0][1]+50),(c[0][0]+50,c[0][1]+6),tuple(c[0])],30); Q=np.vstack([G,yol(c,4)[0][1:]]); Lq,Lb=boy(Q),boy(c); bb=Lq*h; k0=max(0,Lg*0+(Lq-Lb)*eio(t,a+.25,a+1.15)); P,s0=dilim(Q,min(k0,bb-5),bb)
        if P is not None and len(P)>3: serit(im,K,P,R,s0=s0)
    P,s0=dilim(tam,kuy,bas); serit(im,K,P,R,s0=s0)
    N=Kam(0,0,1); a=sm(t,22.25,22.7); yaz(im,N,'zaeegiyim.com.tr',0,235+24*(1-e3(t,22.2,22.9)),50,(235,234,238),'Inter-Medium',al=a,orta=True); a=sm(t,22.5,22.95); yaz(im,N,'@zaeestudio',0,312+24*(1-e3(t,22.45,23.1)),40,(140,138,146),'Inter-Medium',al=a,orta=True)
    return im
def sahne(t):
    if t<11.0: return ust(t)
    if t<11.9: return yildizs(t)
    if t<12.6:
        a=yildizs(t); b=dikis(t); return np.maximum(a,b)
    if t<14.2: return dikis(t)
    if t<18.0: return beyaz(t)
    return son(t)
def kare(t):
    dt=.5/FPS; a=sahne(t); b=sahne(t+dt); d=float(np.abs(cv2.resize(a,(270,480))-cv2.resize(b,(270,480))).mean()); n=3 if d<.004 else 5 if d<.012 else 10 if d<.022 else 30
    o=a+b
    for i in range(1,n-1): o+=sahne(t+dt*i/(n-1))
    o/=n; r=np.random.default_rng(int(t*1000)); g=cv2.resize(r.standard_normal((H//2,W//2)).astype('f4'),(W,H)); return (np.clip(o*VIN+g[...,None]*.006,0,1)*255+.5).astype('u1')
yy,xx=np.mgrid[:H,:W].astype('f4'); VIN=(1-.13*np.clip(((xx/W-.5)**2*1.6+(yy/H-.5)**2*1.9),0,1))[...,None]
if __name__=='__main__':
    if sys.argv[3]=='kare':
        for t in sys.argv[4].split(','): cv2.imwrite(f'{S}/kare/{float(t):06.2f}.jpg',cv2.resize(kare(float(t)) if len(sys.argv)>5 else (np.clip(sahne(float(t)),0,1)*255).astype('u1'),(540,960),interpolation=3))
    else:
        i,n=int(sys.argv[4]),int(sys.argv[5]); N=int(SURE*FPS); a,b=N*i//n,N*(i+1)//n
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','8','-pix_fmt','yuv444p',f'{S}/p{i:02}.mkv'],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(kare(f/FPS).tobytes())
        p.stdin.close(); p.wait()
