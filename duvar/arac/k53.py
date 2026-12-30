import sys;sys.path.insert(0,'.')
from kagit import *
S='cherry-rush-baskili-tisort'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1650;z=Kagit(W,H,seed=531);w,h=840,1050
for j,(i,cx,cy,g) in enumerate(((0,.50,.53,.92),(5,.50,.53,.96),(8,.50,.42,.92),(2,.50,.53,.92))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_AREA);px,py=130+j*900,460
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('tığ işi',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(400,334),(700,322)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k53.png');Image.fromarray(F_).save('tex/k53f.png')
a=al(S,0);H0,W0=a.shape[:2];q=a[int(.28*H0):int(.72*H0),int(.25*W0):int(.75*W0)];q=cv2.resize(q,(893,1100),interpolation=cv2.INTER_AREA);np.save('tex/k53c.npy',cv2.bilateralFilter(q,9,40,9))
f=3.2;t=q[890:1050,155:700].astype('f4');t=cv2.resize(t,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);d=t[...,0]-t[...,1];m=np.uint8(cv2.GaussianBlur(d,(0,0),4.5)>72);n,l,st,_=cv2.connectedComponentsWithStats(m)
for k in range(1,n):
    if st[k,4]<500 or st[k,1]<=1:m[l==k]=0
np.save('tex/k53.npy',cv2.GaussianBlur(np.pad(m,20).astype('f4'),(0,0),2));print(m.shape)
O=Image.new('RGB',(1520,1100));O.paste(Image.fromarray(A).resize((1520,660)),(0,0));O.paste(Image.fromarray(m*255).resize((1370,403)),(0,670));O.save('t6.jpg')
