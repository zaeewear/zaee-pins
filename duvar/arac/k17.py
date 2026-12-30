import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='zaee-parfume-koleksiyonu'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
def sise(i,w):
    a=al(S,i);f=a.astype('i4');mn,mx=f.min(2),f.max(2);q=np.uint8((mn<150)|(mx-mn>60));q=cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((3,3),'u1'));q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((9,9),'u1'));l,n=nd.label(q);sz=np.bincount(l.ravel());sz[0]=0;m=nd.binary_fill_holes(l==sz.argmax())
    m=cv2.morphologyEx(np.uint8(m),cv2.MORPH_OPEN,np.ones((21,21),'u1'))
    # taban çizgisi: gövde genişliğinin altındaki gölge atılır
    g=m.sum(1);ys=np.where(g>g.max()*.93)[0];m[ys.max()+1:]=0
    # kapak: parlayan yan yüzeyler maskeden düşmesin
    ys,xs=np.where(m);t=ys.min();H1=ys.max()-t;wr=m.sum(1);nk=t+int(.10*H1)+np.where(wr[t+int(.10*H1):t+int(.30*H1)]<wr[t:t+int(.10*H1)].max()*.75)[0][0];hull=cv2.convexHull(np.argwhere(m[t:nk-2])[:,::-1].astype('i4'));cap=np.zeros_like(m[t:nk-2]).copy();cv2.fillConvexPoly(cap,hull,1);m=m.copy();m[t:nk-2]|=cap
    ys,xs=np.where(m);e=24;y0,y1,x0,x1=max(0,ys.min()-e),min(a.shape[0],ys.max()+e),max(0,xs.min()-e),min(a.shape[1],xs.max()+e);a,m=a[y0:y1,x0:x1],m[y0:y1,x0:x1];h=round(a.shape[0]*w/a.shape[1]);inter=cv2.INTER_AREA if w<a.shape[1] else cv2.INTER_LANCZOS4
    a=cv2.resize(a,(w,h),interpolation=inter);m=np.uint8(cv2.resize(cv2.GaussianBlur(m.astype('f4'),(0,0),1.5),(w,h))>.5);return a,m
W,H=2500,3200;z=Kagit(W,H,seed=171);a,m=sise(3,1750);h,w=m.shape;L,R=bolge(a,m,4);print(R,h);gx,gy=(W-w)//2,470
z.gecis(a,m,L,R,gx,gy,b1=.20,b2=.36,eg_=.12,seed=8);z.yazi('parfüm',140,90,270,rot=2,kal=700,koyu=1);z.cizgi([(150,385),(430,370),(760,345)],6,.95,tek=2);z.logo(lg,1930,170,400)
yb=gy+h;z.cizgi([(gx+24,yb+60),(gx+w-24,yb+60)],4,.8);[z.cizgi([(x,yb+30),(x,yb+90)],4,.8) for x in(gx+24,gx+w-24)];z.yazi('50 ml',W//2-110,yb+60,120,rot=1.5,koyu=1)
z.yazi('altın toz',1950,840,130,rot=3,koyu=1);z.cizgi([(2120,1000),(2230,1150),(gx+int(w*.965),gy+int(h*.56))],5,.85,ok=True)
A,F_=z.bas();Image.fromarray(A).save('tex/k17.png');Image.fromarray(F_).save('tex/k17f.png')
# küçük kart: dört renk şişe, gerçek hâliyle
W,H=2600,1500;z2=Kagit(W,H,seed=172);D=np.zeros((H,W,4),'u1')
for j,i in enumerate((5,6,7,9)):
    a,m=sise(i,560);h,w=m.shape;x=110+j*600;y=250;al_=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),'u1')).astype('f4'),(0,0),.9);D[y:y+h,x:x+w]=np.dstack([a,np.uint8(al_*255)])
    px=a[int(h*.86):int(h*.92)][m[int(h*.86):int(h*.92)]>0].reshape(-1,3);c=np.percentile(px,70,axis=0);print(i,c);z2.boya(x+90,1130,380,170,c,seed=i)
z2.yazi('renk denemeleri',120,50,150,rot=1.2,kal=700,koyu=1);A2,_=z2.bas();q=D[...,3:]/255.;P=np.uint8(A2*(1-q)+D[...,:3]*q);Image.fromarray(P).save('tex/k17r.png');Image.fromarray(D).save('tex/k17rf.png')
o=Image.new('RGB',(2100,1200));o.paste(Image.fromarray(A).resize((937,1200)),(0,0));o.paste(Image.fromarray(P).resize((1140,658)),(950,0));o.save('t5.jpg')
