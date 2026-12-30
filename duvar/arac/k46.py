import sys;sys.path.insert(0,'.')
from kagit import *
S='dis-desenli-premium-beanie';rng=np.random.default_rng(46)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
def kes(i):
    a=al(S,i);k=np.uint8(cv2.GaussianBlur(a,(0,0),1.).min(2)<150);n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(cv2.GaussianBlur(a,(0,0),.8).min(2)>200),connectivity=4);k=np.ones(a.shape[:2],'u1')
    for q in range(1,n):
        x,y,w,h,ar=st[q]
        if x==0 or y==0 or x+w==a.shape[1]:k[l==q]=0
    n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());ys,xs=np.where(k);e=14;return a[ys.min()-e:ys.max()+e,xs.min()-e:xs.max()+e],k[ys.min()-e:ys.max()+e,xs.min()-e:xs.max()+e]
W,H=3300,1500;z=Kagit(W,H,seed=461)
for j,i in enumerate((0,2,3)):
    a,k=kes(i);f=880/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);h,w=a.shape[:2];m=np.clip(cv2.resize(k.astype('f4'),(w,h),interpolation=cv2.INTER_AREA)*1.8-.8,0,1);px,py=int(600+j*1050-w/2),1370-h;print(i,h,w)
    z.F[py:py+h,px:px+w]=np.dstack([a/255.,m]);Y,X=np.mgrid[:h,:w].astype('f4');kn=cv2.GaussianBlur(cv2.morphologyEx(np.uint8(m>.5),cv2.MORPH_GRADIENT,np.ones((4,4),'u1')).astype('f4'),(0,0),1.);g=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),40);g/=g.std();K=np.maximum(cv2.remap(kn,X+g*3+6,Y+g*2+2,1),cv2.remap(kn,X-g*2-5,Y-3,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('linol baskı',150,75,225,rot=2,kal=700,koyu=1);z.cizgi([(160,350),(480,338),(980,322)],6,.95,tek=2);z.logo(lg,2740,150,420)
A,F_=z.bas();Image.fromarray(A).save('tex/k46.png');Image.fromarray(F_).save('tex/k46f.png')
# --- diş deseni: örgü basamakları yumuşatılmış, kenarı bıçak kesimi
a,k=kes(2);h,w=a.shape[:2];y=np.uint8((a.min(2)>120)&(cv2.erode(k,np.ones((25,25),'u1'))>0));
y[:int(.16*h)]=0;y[int(.965*h):]=0;n,l,st,_=cv2.connectedComponentsWithStats(y)
for q in range(1,n):
    if st[q,4]<60:y[l==q]=0
ys,xs=np.where(y);y=y[ys.min():ys.max()+1,xs.min():xs.max()+1]
BW,BH=2700,2130;f=BW*.84/y.shape[1];y=cv2.resize(y.astype('f4'),None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);y=np.uint8(cv2.GaussianBlur(y,(0,0),13)>.5);print(y.shape)
T=np.zeros((BH,BW),'u1');py,px=(BH-y.shape[0])//2,(BW-y.shape[1])//2;T[py:py+y.shape[0],px:px+y.shape[1]]=y;Z=np.zeros_like(T);cs=cv2.findContours(T,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]
for c in cs:
    if cv2.contourArea(c)>500:cv2.fillPoly(Z,[cv2.approxPolyDP(c,5,True)],1)
T=Z[:,::-1].copy() # kalıp ters oyulur
# --- oyma: dişlerin çevresini dolanan kepçe izleri
D=cv2.distanceTransform(1-T,cv2.DIST_L2,5);G=cv2.GaussianBlur(D,(0,0),14);gy,gx=np.gradient(G);HM=np.zeros((BH,BW),'f4');YY,XX=np.mgrid[:BH,:BW].astype('f4')
for q in range(7200):
    x,yy=rng.uniform(0,BW),rng.uniform(0,BH);xi,yi=int(x),int(yy)
    if T[yi,xi]:continue
    t=np.arctan2(gx[yi,xi],-gy[yi,xi])+rng.normal(0,.13);L=rng.uniform(45,150);r=rng.uniform(11,19)
    n=14;P=np.array([(x+(i/n-.5)*L*np.cos(t),yy+(i/n-.5)*L*np.sin(t)) for i in range(n+1)]);x0,x1=max(0,int(P[:,0].min()-r-2)),min(BW,int(P[:,0].max()+r+3));y0,y1=max(0,int(P[:,1].min()-r-2)),min(BH,int(P[:,1].max()+r+3))
    X=XX[y0:y1,x0:x1]-x;Y=YY[y0:y1,x0:x1]-yy;u=(X*np.cos(t)+Y*np.sin(t))/(L/2);v=(-X*np.sin(t)+Y*np.cos(t))/r;dd=np.clip(1-u**2,0,1)**.5;d=np.clip(1-(v/np.maximum(dd,.25))**2,0,1)*dd*rng.uniform(.75,1.)*(np.abs(u)<1);HM[y0:y1,x0:x1]=np.maximum(HM[y0:y1,x0:x1],d)
kn=np.clip(D/9,0,1);HM=1-HM*kn;HM[T>0]=1;HM=cv2.GaussianBlur(HM.astype('f4'),(0,0),1.6);np.save('tex/k46h.npy',HM)
# mürekkep yalnız yüksekte kalan yere değer
g1=cv2.GaussianBlur(rng.normal(0,1,(BH,BW)).astype('f4'),(0,0),1.4);g1/=g1.std();g2=cv2.GaussianBlur(rng.normal(0,1,(BH,BW)).astype('f4'),(0,0),60);g2/=g2.std()
top=np.clip((HM-.86)/.05,0,1);top=np.where((D>0)&(D<34),top*np.clip(1-(D-3)/6,0,1),top);top=np.where(D>34,top*(g2>-.2),top)
li=np.array([.56,.45,.345])*(1+.03*g1+.03*g2)[...,None]*(.80+.20*HM)[...,None];kr=np.array([.47,.010,.014])*(1+.05*g2)[...,None];blk=li*(1-top[...,None])+kr*top[...,None];Image.fromarray(np.uint8(255*blk.clip(0,1))).save('tex/k46b.png');Image.fromarray(np.uint8(255*top)).save('tex/k46t.png')
# --- baskı kâğıdı
PW,PH=2700,2850;z=Kagit(PW,PH,seed=462);bm=top[:,::-1];s=.84;bm=cv2.resize(bm.copy(),(int(BW*s),int(BH*s)),interpolation=cv2.INTER_AREA);h,w=bm.shape;g=rng.normal(0,1,(h,w)).astype('f4');s1=cv2.GaussianBlur(g,(0,0),1.6);s1/=s1.std();s2=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),30);s2/=s2.std();tuz=np.clip((s1+.35*s2+2.35)*1.6,0,1);M=(bm*(.80+.20*tuz)*np.where(tuz<.5,.5,1))[...,None];C=1-M*(1-np.array([.60,.022,.030])*(1+.03*s2)[...,None]);z.koy(np.zeros((h,w),'f4'),C.astype('f4'),(PW-w)//2,330)
z.yazi('3/20',250,2420,150,rot=1,kal=600,koyu=.8);z.logo(lg,2010,2450,420,.8);A2,_=z.bas();Image.fromarray(A2).save('tex/k46p.png')
O=Image.new('RGB',(2100,1500));O.paste(Image.fromarray(A).resize((1300,591)),(0,0));O.paste(Image.open('tex/k46b.png').resize((1100,868)),(0,600));O.paste(Image.fromarray(A2).resize((850,897)),(1200,600));O.save('t6.jpg')
