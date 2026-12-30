import sys;sys.path.insert(0,'.')
from kagit import *
S='orme-ekstra-kalin-desenli-premium-triko-kazak'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1650;z=Kagit(W,H,seed=641);w,h=840,1050
for j,(i,cx,cy,g) in enumerate(((4,.52,.48,.88),(6,.52,.48,.88),(3,.50,.50,.95),(5,.50,.50,.95))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_LANCZOS4);px,py=130+j*900,460
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('kintsugi',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(420,334),(840,322)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k64.png');Image.fromarray(F_).save('tex/k64f.png')
Image.fromarray(A).resize((1100,478)).save('t6.jpg')

N=3000;MR=.126;R_=.122;rng=np.random.default_rng(64);yy,xx=np.mgrid[:N,:N].astype('f4');X=(xx/N-.5)*2*MR;Y=(.5-yy/N)*2*MR;rr=np.hypot(X,Y)/R_
nz=lambda s,k:cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(N//s+2,N//s+2)).astype('f4'),(0,0),k),(N,N))*k*3.5
def spl(P,n=60):
    P=np.asarray(P,float);m=len(P);O=[]
    for i in range(m-1):
        g=lambda j:P[min(max(j,0),m-1)]
        p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2);f=np.linspace(0,1,n,endpoint=False)[:,None];O.append(.5*(2*p1+(p2-p0)*f+(2*p0-5*p1+4*p2-p3)*f*f+(3*p1-p0-3*p2+p3)*f**3))
    return np.concatenate(O+[P[-1:]])
def px(P):
    # kazak pikseli -> doku pikseli, hafif kırık titremesi
    P=(np.asarray(P,float)-(500,540))*.000305;q=np.c_[(P[:,0]/MR/2+.5)*N,(P[:,1]/MR/2+.5)*N];t=np.arange(len(q));w=np.c_[np.interp(t,np.arange(0,len(q)+30,17),rng.normal(0,4.5,len(np.arange(0,len(q)+30,17)))),np.interp(t,np.arange(0,len(q)+30,17),rng.normal(0,4.5,len(np.arange(0,len(q)+30,17))))];w[0]=w[-1]=0;return q+w
D=(442,462)
S1=px(spl([D,(370,400),(290,300),(240,205),(200,130)]));S2=px(spl([D,(452,380),(470,290),(520,215),(610,184),(700,190),(756,232),(765,290),(738,350),(716,403)]));S3=px(spl([D,(560,422),(650,406),(716,403)]));S3b=px(spl([(716,403),(800,392),(910,360)]));S4=px(spl([D,(560,505),(660,562),(728,632),(800,730),(850,800)]));S5=px(spl([D,(340,520),(285,590),(270,680),(290,770),(330,812)]));S6=px(spl([(330,812),(240,858),(170,880),(120,900)]));S7=px(spl([(330,812),(440,830),(560,860),(690,888),(790,930)]));S8=px(spl([(270,642),(200,606),(90,585)]))
def hat(L,w=2):
    m=np.zeros((N,N),'u1');[cv2.polylines(m,[np.int32(np.round(p*16))],False,255,w,cv2.LINE_AA,4) for p in L];return m
par=np.zeros((N,N),'u1');cv2.fillPoly(par,[np.int32(np.round(np.r_[S2,S3[::-1]]*16))],1,cv2.LINE_8,4)
dc=cv2.distanceTransform(255-hat([S1,S3b,S4,S5,S6,S7,S8])*1,cv2.DIST_L2,5)*(2*MR/N)*1e3   # mm
ds=cv2.distanceTransform(1-par,cv2.DIST_L2,5)*(2*MR/N)*1e3;di=cv2.distanceTransform(par,cv2.DIST_L2,5)*(2*MR/N)*1e3
gen_=1.28+.32*nz(8,14)*.6+.16*nz(8,5)*.6;dug=np.maximum(0,1-np.hypot(xx-S1[0,0],yy-S1[0,1])/75)*1.0
g=np.clip((gen_+dug-dc)/.10,0,1)*(ds>.15);kub=np.sqrt(np.clip(1-(dc/np.maximum(gen_+dug,.3))**2,0,1))*(ds>.15)
# birkaç sıçrama damlası
for _ in range(16):
    x,y,r=rng.uniform(500,2500),rng.uniform(500,2500),rng.uniform(1.5,4.5);g=np.maximum(g,np.clip(r-np.hypot(xx-x,yy-y),0,1)*(ds>1))
sir=np.array((56,13,21),'f4')*np.ones((N,N,1),'f4');sir*=(1+.10*nz(32,8)[...,None]*.6);ak=np.clip((rr-.955)/.03,0,1)+.45*np.exp(-((rr-.70)/.014)**2);ak=np.clip(ak*(1+.3*nz(8,10)*.6),0,1)[...,None];sir=sir*(1-ak)+np.array((84,42,27),'f4')*ak
be=(np.clip(nz(4,1.2)*.9-2.1,0,1))[...,None];sir=sir*(1-.5*be)+np.array((150,60,50),'f4')*.5*be
kil=np.array((196,168,138),'f4')*(1+.05*nz(4,2)[...,None]*.6)
kd=np.where(par>0,di,ds);kr=np.clip((.42+.16*nz(8,8)*.6-kd)/.10,0,1)[...,None];sir=sir*(1-kr)+kil*kr
# lake: tabaktaki kırık kenara sürülmüş
lk=np.clip((1.0+.25*nz(8,10)*.6-ds)/.10,0,1)*(par==0)*(cv2.distanceTransform(255-hat([S3]),cv2.DIST_L2,5)*(2*MR/N)*1e3<1.6);lk=lk[...,None];sir=sir*(1-lk)+np.array((26,8,6),'f4')*lk
gum=np.array((222,218,210),'f4')*(1+.05*nz(4,2)[...,None]*.6);C_=sir*(1-g[...,None])+gum*g[...,None]
cv2.imwrite('tex/k64c.png',np.uint8(np.clip(C_,0,255))[...,::-1]);cv2.imwrite('tex/k64m.png',np.uint8(g*255));cv2.imwrite('tex/k64r.png',np.uint8(np.clip((.10*(1-g)+.27*g)*(1-kr[...,0])*255+kr[...,0]*200,0,255)))
q=1500;kk=lambda a,i=cv2.INTER_AREA:cv2.resize(a.astype('f4'),(q,q),interpolation=i)
np.savez('tex/k64.npz',par=kk(par)>.5,kub=kk(kub),lak=kk(lk[...,0]),rr=kk(rr),mer=[(xx[par>0].mean()/N-.5)*2*MR,(.5-yy[par>0].mean()/N)*2*MR])
Image.fromarray(np.uint8(np.clip(C_*np.where((par>0)[...,None],.6,1)*(rr<1)[...,None],0,255))).resize((1300,1300)).save('t6.jpg')
