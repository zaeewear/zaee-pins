import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='zstudio-premium-beanie'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
def bere(i,w):
    a=al(S,i);f=a.astype('i4');mn,mx=f.min(2),f.max(2);q=np.uint8((mn<215)|(mx-mn>20));q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((9,9),'u1'));l,n=nd.label(q);sz=np.bincount(l.ravel());sz[0]=0;m=np.uint8(nd.binary_fill_holes(l==sz.argmax()));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((15,15),'u1'))
    ys,xs=np.where(m);e=20;y0,y1,x0,x1=max(0,ys.min()-e),min(a.shape[0],ys.max()+e),max(0,xs.min()-e),min(a.shape[1],xs.max()+e);a,m=a[y0:y1,x0:x1],m[y0:y1,x0:x1];h=round(a.shape[0]*w/a.shape[1]);print(i,a.shape)
    return cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if w<a.shape[1] else cv2.INTER_LANCZOS4),np.uint8(cv2.resize(cv2.GaussianBlur(m.astype('f4'),(0,0),1.5),(w,h))>.5)
W,H=2900,3000;z=Kagit(W,H,seed=201);a,m=bere(8,2250);h,w=m.shape;L,R=bolge(a,m,3);print(R,h);gx,gy=(W-w)//2,560
z.gecis(a,m,L,R,gx,gy,b1=.22,b2=.38,eg_=.12,seed=8);z.yazi('studio bere',150,100,280,rot=2,kal=700,koyu=1);z.cizgi([(160,420),(600,405),(1190,375)],6,.95,tek=2);z.logo(lg,2260,190,430)
z.yazi('örgü yönü',300,gy+h+20,140,rot=2,koyu=1);z.cizgi([(820,gy+h+90),(1200,gy+h+120),(1330,gy+h-10)],5,.85,ok=True)
A,F_=z.bas();Image.fromarray(A).save('tex/k20.png');Image.fromarray(F_).save('tex/k20f.png')
W,H=3300,1150;z2=Kagit(W,H,seed=202);D=np.zeros((H,W,4),'u1')
for j,i in enumerate((0,7,9,3)):
    a,m=bere(i,700);h,w=m.shape;x=100+j*790;y=250;al_=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')).astype('f4'),(0,0),1.);D[y:y+h,x:x+w]=np.dstack([a,np.uint8(al_*255)]);z2.yazi(('siyah','lacivert','bordo','pembe')[j],x+210,y+h+10,120,rot=1.5,koyu=1)
z2.yazi('renkler',110,50,150,rot=1.5,kal=700,koyu=1);A2,_=z2.bas();g=cv2.GaussianBlur(np.roll(np.roll(D[...,3]/255.,8,0),-6,1),(0,0),10)[...,None]*.3;q=D[...,3:]/255.;P=np.uint8(A2*(1-g)*(1-q)+D[...,:3]*q);Image.fromarray(P).save('tex/k20r.png');Image.fromarray(D).save('tex/k20rf.png')
o=Image.new('RGB',(2100,1050));o.paste(Image.fromarray(A).resize((1000,1034)),(0,0));o.paste(Image.fromarray(P).resize((1080,376)),(1010,0));o.save('t5.jpg')
