import sys;sys.path.insert(0,'.')
from kagit import *
S='grafik-desenli-oversize-triko-kazak'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1650;z=Kagit(W,H,seed=661);w,h=840,1050
for j,(i,cx,cy,g) in enumerate(((6,.50,.54,.92),(0,.50,.54,.92),(7,.50,.54,.92),(5,.50,.50,.95))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_LANCZOS4);px,py=130+j*900,460
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('kaykay',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(420,334),(790,322)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k66.png');Image.fromarray(F_).save('tex/k66f.png')
Image.fromarray(A).resize((1100,478)).save('t6.jpg')

g=al(S,6).astype('f4');g=g[540:1300,380:672];m=np.clip((g.min(2)-115)/60,0,1);b=cv2.resize(m,None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(b,(0,0),8)>.47
nn,l,st,_=cv2.connectedComponentsWithStats(np.uint8(b));b=np.isin(l,np.flatnonzero(st[:,4]>900))&(l>0)
Image.fromarray(np.uint8(np.hstack([b*255,cv2.resize(g,None,fx=5,fy=5).mean(2)]))).resize((1168,1520)).save('t6.jpg');np.save('tex/k66m.npy',b)
# --- tahta dokuları (62x235 mm)
rng=np.random.default_rng(66);W,H=1000,3790;GX,GY=.062,.235;yy,xx=np.mgrid[:H,:W].astype('f4');X=(xx/W-.5)*GX*1e3;Y=(.5-yy/H)*GY*1e3
nz=lambda s,k,ky=None:cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(H//s+2,W//s+2)).astype('f4'),(0,0),k,sigmaY=ky or k),(W,H))*math.sqrt(k*(ky or k))*3.5 if 'math' in globals() else None
import math
l0=l[int(l.shape[0]*.02),int(l.shape[1]*.02)];l1=l[2,l.shape[1]-40];b=b&(l!=l0);nn,l,st,_=cv2.connectedComponentsWithStats(np.uint8(b));b=np.isin(l,[i for i in range(1,nn) if not(st[i,1]<330 and st[i,4]<60000)])
hw,hh=GX*500-1.2,GY*500-1.2;ry=34;dy=np.maximum(np.abs(Y)-(hh-ry),0)
sil=((np.abs(X)/hw)**2.15+(dy/ry)**2.15)<1
wid=1.02;mh=190;tw=int(W*wid);th=int(mh/(GY*1e3)*H);M=cv2.resize(b.astype('f4'),(tw,th),interpolation=cv2.INTER_AREA);M=cv2.GaussianBlur(M,(0,0),1.6)>.5
ox=int(W*.5-tw*.52);oy=int(H*.095);F=np.zeros((H,W),bool);xs=slice(max(0,-ox),min(tw,W-ox));F[oy:oy+th,max(0,ox):max(0,ox)+xs.stop-xs.start]=M[:min(th,H-oy),xs]
ty=lambda r:.5*GY*1e3-(oy+r/1520*th)/H*GY*1e3
ban=np.zeros((H,W),bool);wob=.12*nz(8,20)
for a,c in((-400,215),(465,800),(1130,1500)):ban|=(Y+wob<ty(a))&(Y+wob>ty(c))
RK=[(148,4,22),(56,43,72),(62,67,73)];d=lambda m:cv2.distanceTransform(np.uint8(m),cv2.DIST_L2,5)
kn=np.clip(d(sil)/W*GX*1e3,0,9)
hol=np.zeros((H,W),bool)
for sy in(-1,1):
    for ax in(-1,1):
        for by in(55,71):hol|=np.hypot(X-ax*6.0,Y-sy*by)<1.05
Cs=[]
for j,c in enumerate(RK):
    f=F[:,::-1] if j==1 else F
    if j==2:
        yr=Y<ty(840)+3*np.sin(X/7);k=d(f)/W*GX*1e3;f=np.where(yr,(k>0)&(k<.36),f)>0
    ka=np.array((17,16,17),'f4')*(1+.06*nz(4,2)[...,None]*.5);C=np.where(ban[...,None],np.array(c,'f4')*(1+.03*nz(8,9)[...,None]*.5),ka)
    a=np.clip(d(f)/2.5,0,1);str_=.5+.5*np.clip(nz(4,1.2,7)*.5,-1,1);bey=np.array((236,234,228),'f4')*(1-.05*str_[...,None])
    a=a*(1-.35*np.clip(nz(2,1.2,3)*.5-1.9,0,1));C=C*(1-a[...,None])+bey*a[...,None]
    # kenarda ince çıplak ahşap + ufak çizikler
    e_=np.clip((.55+.12*nz(8,12)*.5-kn)/.25,0,1)[...,None];C=C*(1-e_)+np.array((196,152,104),'f4')*(1+.1*nz(2,1,14)[...,None]*.4)*e_
    if j==2:
        # kurşun kalem taslak çizgisi
        ff=F&(Y<ty(840));kk_=d(~F)/W*GX*1e3;pc=np.exp(-((kk_-.18)/.10)**2)*(Y<ty(800))*(.45+.3*np.clip(nz(2,1)*.5,-1,1));C=C*(1-pc[...,None]*.6)+np.array((150,150,152),'f4')*pc[...,None]*.6
    C[hol]=(14,10,8);cv2.imwrite(f'tex/k66c{j}.png',np.uint8(np.clip(C,0,255))[...,::-1]);np.save('tex/k66a%d.npy'%j,a.astype('f4'));Cs.append(np.where(sil[...,None],C,90))
    cv2.imwrite(f'tex/k66r{j}.png',np.uint8(np.clip(55+75*a+130*e_[...,0]+100*hol,0,255)))
q=(400,int(400*H/W));sm=lambda m:cv2.resize(m.astype('f4'),q,interpolation=cv2.INTER_AREA);np.savez('tex/k66.npz',sil=sm(sil)>.5,hol=sm(hol),kn=sm(kn))
Image.fromarray(np.uint8(np.clip(np.hstack(Cs),0,255))).resize((1500,1895)).save('t6.jpg')
