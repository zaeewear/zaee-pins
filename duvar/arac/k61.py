import sys;sys.path.insert(0,'.')
from kagit import *
S='on-siparis-dantel-kanatli-oversize-hoodie'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1650;z=Kagit(W,H,seed=611);w,h=840,1050
for j,(i,cx,cy,g) in enumerate(((7,.50,.50,.95),(7,.47,.58,.50),(6,.50,.50,.95),(3,.50,.50,.95))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_LANCZOS4);px,py=130+j*900,460
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('dantel',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(420,334),(690,324)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k61.png');Image.fromarray(F_).save('tex/k61f.png')
Image.fromarray(A).resize((1100,478)).save('t6.jpg')
