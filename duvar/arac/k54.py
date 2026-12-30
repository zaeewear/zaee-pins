import sys;sys.path.insert(0,'.')
from kagit import *
S='blue-eye-nakisli-premium-oversize-sweatshirt'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1650;z=Kagit(W,H,seed=541);w,h=840,1050
for j,(i,cx,cy,g) in enumerate(((0,.50,.53,.92),(2,.50,.53,.92),(6,.50,.53,.92),(7,.50,.53,.92))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_AREA);px,py=130+j*900,460
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('cam göz',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(450,334),(860,322)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k54.png');Image.fromarray(F_).save('tex/k54f.png')
q=cv2.imread('tex/k54goz.png');s=1086/1080
P=np.float32([(470,80),(640,100),(800,190),(920,380),(970,600),(940,800),(878,908),(800,990),(700,1040),(600,1056),(450,1024),(300,908),(170,740),(100,590),(110,450),(170,280)])*s
C=np.array([535,570])*s;D_=P-C;th=np.arctan2(D_[:,1],D_[:,0]);rr=np.hypot(D_[:,0],D_[:,1]);o=np.argsort(th);th,rr=th[o],rr[o];tt=np.linspace(-np.pi,np.pi,721);r=np.interp(tt,np.r_[th-2*np.pi,th,th+2*np.pi],np.r_[rr,rr,rr]);from scipy.ndimage import gaussian_filter1d as gf;r=gf(r[:-1],9,mode='wrap');r=np.r_[r,r[0]]
N=1400;Y,X=np.mgrid[:N,:N];X=(X-N/2)/(N/2);Y=(Y-N/2)/(N/2);T=np.arctan2(Y,X);KK=1.075;Q=np.minimum(np.hypot(X,Y)*KK,1.2)*np.interp(T,tt,r)*.975
g=cv2.remap(q,np.float32(C[0]+Q*np.cos(T)),np.float32(C[1]+Q*np.sin(T)),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);g=cv2.bilateralFilter(g,9,26,5)
# siyahlaşan kulak bölgelerini zemin rengiyle ört
hq=np.hypot(X,Y)*KK;hs=cv2.cvtColor(g,cv2.COLOR_BGR2HSV);sm=cv2.GaussianBlur(hs[...,1].astype('f4'),(0,0),3);m_=np.uint8((hq>.905)&(hq<1.03)&(sm>128)&(hs[...,2]>95));m_=cv2.morphologyEx(m_,cv2.MORPH_OPEN,np.ones((5,5),'u1'));m_=cv2.dilate(m_,np.ones((9,9),'u1'));g=cv2.inpaint(g,m_,7,cv2.INPAINT_TELEA)
w_=np.clip((np.hypot(X,Y)*KK-.985)/.02,0,1).astype('f4')
for pl in([(515,868),(600,839),(640,819),(664,803),(668,787),(705,772),(760,740),(760,880),(515,905)],[(380,852),(400,850),(428,858),(430,900),(375,900)]):
    mm=np.zeros((N,N),'f4');cv2.fillPoly(mm,[np.int32(np.array(pl)*N/900)],1.);w_=np.maximum(w_,cv2.GaussianBlur(mm,(0,0),2.5))
w_=w_[...,None];ze=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(N,N,1)).astype('f4'),(0,0),30)[...,None];ze=ze/ze.std()*5+np.array([150,205,236.]);g=(g*(1-w_)+ze*w_);g=np.uint8(np.clip(255*(np.clip(g,0,255)/255)**1.45,0,255))
ye=cv2.inRange(np.float32(np.hypot(X,Y)),0,1.0);cv2.imwrite('tex/k54g.png',g)
def ters(p):
    d=np.array(p)*s-C;t=np.arctan2(d[1],d[0]);k=np.hypot(*d)/(np.interp(t,tt,r)*.975)/KK;return N/2+N/2*k*np.cos(t),N/2+N/2*k*np.sin(t)
print([tuple(round(v) for v in ters(p)) for p in((580,575),(398,560),(765,560),(580,365),(600,785))])
g=np.where(np.hypot(X,Y)[...,None]<1,g,0).astype('u1')
O=Image.new('RGB',(1520,1420));O.paste(Image.fromarray(A).resize((1520,660)),(0,0));O.paste(Image.fromarray(g[...,::-1]).resize((750,750)),(0,665));O.save('t6.jpg')
