import sys;sys.path.insert(0,'.')
from kagit import *
S='yildiz-desenli-oversize-triko-kazak'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1650;z=Kagit(W,H,seed=651);w,h=840,1050
for j,(i,cx,cy,g) in enumerate(((5,.50,.50,1.0),(0,.50,.50,1.0),(3,.50,.50,1.0),(4,.50,.50,1.0))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_LANCZOS4);px,py=130+j*900,460
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('kurabiye',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(420,334),(840,322)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k65.png');Image.fromarray(F_).save('tex/k65f.png')
Image.fromarray(A).resize((1100,478)).save('t6.jpg')

a=al(S,5);g=a.astype('f4');H0,W0=g.shape[:2]
# zemin beyaz: kenardan ulaşılan açık alan
ac=np.uint8(g.min(2)>205);pd=np.pad(ac,1,constant_values=1);cv2.floodFill(pd,None,(0,0),2);sil=np.uint8(pd[1:-1,1:-1]!=2);nn,l,st,_=cv2.connectedComponentsWithStats(sil);sil=np.uint8(l==1+np.argmax(st[1:,4]))
ys,xs=np.nonzero(sil);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();print(x0,x1,y0,y1);P_=18;cr=lambda m:m[y0-P_:y1+P_,x0-P_:x1+P_]
pe=np.uint8((g[...,0]-g[...,1]>28)&(g[...,0]>95)&(sil>0));z=lambda m,s_:cv2.GaussianBlur(m.astype('f4'),(0,0),s_)
sil=cr(sil);pe=cr(pe);kw=900;kh=int(kw*sil.shape[0]/sil.shape[1]);bu=lambda m,s_:cv2.resize(z(m,s_),(kw,kh),interpolation=cv2.INTER_AREA)
sil=bu(sil,5)>.5;pe=bu(pe,5)>.46;nn,l,st,_=cv2.connectedComponentsWithStats(np.uint8(pe));pe=np.isin(l,np.flatnonzero(st[:,4]>120))&(l>0);print(kw,kh,pe.mean())
ren=[]
for i in(5,0,3,4):
    q=al(S,i).astype('f4');q=q[y0-P_:y1+P_,x0-P_:x1+P_];q=cv2.resize(q,(kw,kh),interpolation=cv2.INTER_AREA);mm=cv2.erode(np.uint8(pe),np.ones((9,9)))>0;ren.append(np.median(q[mm],0))
print(ren);np.savez('tex/k65.npz',sil=sil,pe=pe,ren=np.array(ren))
Image.fromarray(np.uint8(sil*70+pe*185)).save('t6.jpg')
# --- krema yükseklik + renk dokuları
rng=np.random.default_rng(65);k2=2;W,H=kw*k2,kh*k2;U=lambda m:cv2.resize(m.astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)
S=cv2.GaussianBlur(U(sil),(0,0),13)>.5;Pm=cv2.GaussianBlur(U(pe),(0,0),3)>.5;yy,xx=np.mgrid[:H,:W].astype('f4');X,Y=xx/k2,yy/k2;px_=.118/W*1e3 # mm/px
nz=lambda s,k:cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(H//s+2,W//s+2)).astype('f4'),(0,0),k),(W,H))*k*3.5
dist=lambda m:cv2.distanceTransform(np.uint8(m),cv2.DIST_L2,5)*px_
ds=dist(np.pad(S,1))[1:-1,1:-1]
der=np.zeros((H,W),'u1')
def yol(p,w=7):cv2.polylines(der,[np.int32(np.array(p)*k2*16)],False,1,w,cv2.LINE_8,4)
yol([(372,42),(300,130),(232,300),(212,500),(203,740),(200,790)]);yol([(524,42),(596,130),(666,300),(686,500),(699,740),(702,790)])
hem=[(196,742),(330,748),(450,749),(570,748),(706,742)];yol(hem);yol([(10,752),(80,772),(196,752)]);yol([(704,752),(820,772),(895,752)]);bz=[(338,40),(372,62),(410,74),(448,78),(486,74),(524,62),(558,40)];yol(bz)
yaka=np.zeros((H,W),'u1');cv2.fillPoly(yaka,[np.int32(np.array(bz+[(560,0),(336,0)])*k2)],1)
lastik=((Y>np.interp(X,[10,80,196,330,450,570,706,820,895],[752,772,745,748,749,748,745,772,752]))|(yaka>0))&S
sy=(ds>1.55)&(der==0);dy=dist(sy);h=np.sqrt(np.clip(1-(1-np.clip(dy/1.5,0,1))**2,0,1))*1.55
ani=np.arctan2(X-448,Y+190);ribs=np.where(yaka>0,ani*62,X/11.5);rb=np.abs(np.sin(np.pi*ribs))**.6;h=np.where(lastik,h*(.45+.62*rb),h)
def kur(j,renk):
    pm=Pm&(ds>.55)
    if j==3:
        # son kurabiye: sağ yarısında yalnız kontur çekilmiş
        yr=X>470+18*np.sin(Y/21);d_=dist(pm);pm=np.where(yr,(d_>0)&(d_<1.0),pm)>0
    d=dist(pm);r0=1.35;hp=np.sqrt(np.clip(1-(1-np.clip(d/r0,0,1))**2,0,1))*np.minimum(1.25,.55+d.max()*0+.75);dl=(1+.05*nz(8,7)*.5)
    hh=h+hp*dl*(pm>0)+.03*nz(16,8)*.5*(ds>1.5);kb=np.sqrt(np.clip(1-(1-np.clip(ds/1.3,0,1))**2,0,1));hh+=5.2+1.3*kb-1.3+(.10*nz(4,2)*.5+.07*nz(8,4)*.5)*(ds<=1.6)*kb
    kc=np.array((58,36,27),'f4')*(1+.16*nz(4,2)[...,None]*.5);krm=np.array((15,14,15),'f4');m1=np.clip(dy/.12,0,1)[...,None];m2=cv2.GaussianBlur(pm.astype('f4'),(0,0),1.)[...,None]
    C=kc*(1-m1)+krm*m1;C=C*(1-m2)+np.array(renk,'f4')*m2;ro=np.where((m1[...,0]>.5)|(m2[...,0]>.5),70,215)
    cv2.imwrite(f'tex/k65c{j}.png',np.uint8(np.clip(C,0,255))[...,::-1]);cv2.imwrite(f'tex/k65r{j}.png',np.uint8(ro));q=(600,int(600*H/W));np.save(f'tex/k65h{j}.npy',cv2.resize(cv2.GaussianBlur(hh.astype('f4'),(0,0),1.2),q,interpolation=cv2.INTER_AREA));return C
Cs=[kur(j,r) for j,r in enumerate([(240,168,204),(90,98,62),(76,16,60),(112,12,42)])]
np.save('tex/k65s.npy',cv2.resize(S.astype('f4'),(600,int(600*H/W)),interpolation=cv2.INTER_AREA)>.5)
O=np.vstack([np.hstack(Cs[:2]),np.hstack(Cs[2:])]);Image.fromarray(np.uint8(np.clip(O,0,255))).resize((1400,int(1400*O.shape[0]/O.shape[1]))).save('t6.jpg')
