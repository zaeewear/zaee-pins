import sys;sys.path.insert(0,'.')
from kagit import *
S='oversize-star-graphic-triko-kazak'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1650;z=Kagit(W,H,seed=591);w,h=840,1050
for j,(i,cx,cy,g) in enumerate(((0,.50,.43,.86),(0,.495,.45,.42),(7,.50,.43,.86),(7,.50,.45,.42))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_LANCZOS4);px,py=130+j*900,460
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('jakar',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(400,334),(600,324)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k59.png');Image.fromarray(F_).save('tex/k59f.png')
Image.fromarray(A).resize((1100,478)).save('t6.jpg')

a=al(S,0);H0,W0=a.shape[:2];ko=990/(.8*W0);X=lambda v:int(.1*W0+v/ko);Y=lambda v:int(.25*H0+v/ko)
b=a[Y(196):Y(534),X(288):X(692)];g=cv2.cvtColor(b,cv2.COLOR_RGB2GRAY).astype('f4');g=cv2.GaussianBlur(g,(0,0),3)
NC,NR=60,50;m=cv2.resize(g,(NC,NR),interpolation=cv2.INTER_AREA);m=(m+m[:,::-1])/2;print(np.percentile(m,(5,25,50,75,95)))
yy,xx=np.mgrid[:NR,:NC];r=np.hypot((xx-29.5)/30,(yy-24.5)/25);M=(m>np.percentile(m[r<1],58))&(r<1.03)
np.save('tex/k59.npy',M);O=Image.new('RGB',(1300,1250),'white');O.paste(Image.fromarray(A).resize((1300,564)),(0,0));O.paste(Image.fromarray(np.uint8(~M*255)).resize((780,650),0),(0,580));O.save('t6.jpg')
