import sys;sys.path.insert(0,'.')
from kagit import *
S='vintage-star-oversize-yikamali-tisort'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1500;z=Kagit(W,H,seed=501);w,h=660,900
for j,(i,cx,cy,g) in enumerate(((0,.50,.50,.92),(8,.50,.52,.92),(9,.50,.52,.98),(10,.50,.52,.92),(11,.50,.52,.98))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_AREA);px,py=130+j*720,460;print(i,ch/H0,a.shape)
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('kâğıt kıvırma',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(640,332),(1180,314)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k50.png');Image.fromarray(F_).save('tex/k50f.png');Image.fromarray(A).resize((1900,750)).save('t6.jpg')
for i in(8,9,10,11):a=al(S,i);h0,w0=a.shape[:2];print(i,np.median(a[int(.70*h0):int(.8*h0),int(.4*w0):int(.55*w0)].reshape(-1,3),0))
