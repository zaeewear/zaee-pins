import sys;sys.path.insert(0,'.')
from kagit import *
S='dark-thorn-oversize-tisort'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1650;z=Kagit(W,H,seed=511);w,h=840,1050
for j,(i,cx,cy,g) in enumerate(((0,.50,.53,.92),(7,.50,.53,.92),(4,.50,.53,.96),(3,.50,.53,.96))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_AREA);px,py=130+j*900,460
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('metal döküm',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(600,332),(1120,314)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k51.png');Image.fromarray(F_).save('tex/k51f.png')
a=al(S,0);H0,W0=a.shape[:2];c=a[int(.30*H0):int(.58*H0),int(.275*W0):int(.735*W0)].min(2).astype('f4');f=2600/c.shape[1];c=cv2.resize(c,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);c=cv2.GaussianBlur(c,(0,0),3.0);m=np.uint8(c>138);n,l,st,_=cv2.connectedComponentsWithStats(m)
for q in range(1,n):
    if st[q,4]<260 or st[q,0]<=1 or st[q,0]+st[q,2]>=c.shape[1]-1:m[l==q]=0
n,l,st,_=cv2.connectedComponentsWithStats(1-m)
for q in range(1,n):
    if st[q,4]<120:m[l==q]=1
ys,xs=np.where(m);e=40;m=np.pad(m,e)[ys.min():ys.max()+2*e+1,xs.min():xs.max()+2*e+1];s=2400/m.shape[1];g=cv2.resize(cv2.GaussianBlur(m.astype('f4'),(0,0),2),None,fx=s,fy=s,interpolation=cv2.INTER_AREA);np.save('tex/k51.npy',g);print(g.shape)
O=Image.new('RGB',(2100,900));O.paste(Image.fromarray(A).resize((1000,434)),(0,0));O.paste(Image.fromarray(np.uint8(g*255)).resize((1090,int(1090*g.shape[0]/g.shape[1]))),(1005,0));O.save('t6.jpg')
