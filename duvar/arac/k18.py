import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='zaee-okul-cantasi'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
def canta(i,w,e1=205):
    a=al(S,i);print(a.shape);f=a.astype('i4');mn,mx=f.min(2),f.max(2);q=np.uint8((mn<e1)|(mx-mn>22));q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((9,9),'u1'));l,n=nd.label(q);sz=np.bincount(l.ravel());sz[0]=0;m=np.uint8(nd.binary_fill_holes(l==sz.argmax()));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),'u1'))
    ys,xs=np.where(m);e=24;y0,y1,x0,x1=max(0,ys.min()-e),min(a.shape[0],ys.max()+e),max(0,xs.min()-e),min(a.shape[1],xs.max()+e);a,m=a[y0:y1,x0:x1],m[y0:y1,x0:x1];h=round(a.shape[0]*w/a.shape[1])
    a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if w<a.shape[1] else cv2.INTER_LANCZOS4);m=np.uint8(cv2.resize(cv2.GaussianBlur(m.astype('f4'),(0,0),1.5),(w,h))>.5);return a,m
W,H=2500,3200;z=Kagit(W,H,seed=181);a,m=canta(2,1760);h,w=m.shape;L,R=bolge(a,m,4);print(R,h);gx,gy=(W-w)//2,480
z.gecis(a,m,L,R,gx,gy,b1=.24,b2=.42,eg_=.12,seed=8);z.yazi('sırt çantası',140,90,250,rot=2,kal=700,koyu=1);z.cizgi([(150,375),(600,362),(1130,330)],6,.95,tek=2);z.logo(lg,1930,170,400)
z.yazi('okul için',W//2-260,gy+h+30,130,rot=1.5,koyu=1)
A,F_=z.bas();Image.fromarray(A).save('tex/k18.png');Image.fromarray(F_).save('tex/k18f.png')
W,H=1700,2300;z=Kagit(W,H,seed=182);b,mb=canta(0,1240,120);h,w=mb.shape;x,y=(W-w)//2,(H-h)//2+70;al_=cv2.GaussianBlur(cv2.erode(mb,np.ones((5,5),'u1')).astype('f4'),(0,0),1.1);z.yazi('siyah',110,70,190,rot=2,kal=700,koyu=1);z.logo(lg,1290,120,290)
P,_=z.bas();D=np.zeros((H,W,4),'u1');D[y:y+h,x:x+w]=np.dstack([b,np.uint8(al_*255)]);g=cv2.GaussianBlur(np.roll(np.roll(D[...,3]/255.,14,0),-10,1),(0,0),16)[...,None]*.35;q=D[...,3:]/255.;P=np.uint8(P*(1-g)*(1-q)+D[...,:3]*q)
Image.fromarray(P).save('tex/k18s.png');Image.fromarray(D).save('tex/k18sf.png')
o=Image.new('RGB',(2100,1200));o.paste(Image.fromarray(A).resize((937,1200)),(0,0));o.paste(Image.fromarray(P).resize((887,1200)),(1000,0));o.save('t5.jpg')
