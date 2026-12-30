import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
a=np.asarray(Image.open('prodb/premium-tasli-cuban-kolye-0.png').convert('RGB'));a=cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);f=a.astype('f4');mx=f.max(2);sat=(mx-f.min(2))/np.maximum(mx,1);sat=cv2.GaussianBlur(sat,(0,0),1.5)
m=sat>.16;m=cv2.morphologyEx(np.uint8(m),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(19,19)))
l,n=nd.label(1-m);sz=np.bincount(l.ravel());m|=np.uint8((sz<9000)[l]);l,n=nd.label(m);sz=np.bincount(l.ravel());sz[0]=0;m=np.uint8(l==sz.argmax())
m=cv2.erode(m,np.ones((3,3),'u1'));y,x=np.where(m);p=30;y0,y1,x0,x1=y.min()-p,y.max()+p,x.min()-p,x.max()+p;c=a[y0:y1,x0:x1].copy();m=m[y0:y1,x0:x1];print(c.shape)
# halka aralarındaki stüdyo fonu: açık, renksiz ve düz lekeler
q=c.astype('f4');g=q.mean(2);sd=np.sqrt(np.maximum(cv2.blur(g*g,(9,9))-cv2.blur(g,(9,9))**2,0));mx=q.max(2);st=cv2.blur((mx-q.min(2))/np.maximum(mx,1),(5,5))
b=np.uint8((st<.22)&(sd<9)&(g>150)&(m>0));b=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((5,5),'u1'));l,n=nd.label(b);sz=np.bincount(l.ravel());sz[0]=0;b=np.uint8((sz>170)[l]);b=cv2.dilate(b,cv2.getStructuringElement(2,(9,9)));print('ara',int((sz>170).sum()));m=m*(1-b)
m=cv2.erode(m,cv2.getStructuringElement(2,(5,5)));m=np.uint8(cv2.GaussianBlur(m*1.,(0,0),2)>.5)
# kenar rengini içeriden taşı (beyaz hale kalmasın)
i_=cv2.erode(m,np.ones((7,7),'u1'));d,ix=nd.distance_transform_edt(1-i_,return_indices=True);c2=c[ix[0],ix[1]];k=np.clip(d/3,0,1)[...,None];c=np.uint8(c*(1-k)+c2*k)
A=np.uint8(cv2.GaussianBlur(m*255.,(0,0),1.2));o=np.dstack([c,A]);Image.fromarray(o).save('tex/k12.png');Image.fromarray(o).save('tex/k12f.png')
bg=np.full(c.shape,18,'f4');al_=A[...,None]/255.;Image.fromarray(np.uint8(c*al_+bg*(1-al_))).resize((1100,int(1100*c.shape[0]/c.shape[1]))).save('t5.jpg',quality=92)

# karakalem ayrıntı kâğıdı: kilit ve baklalar
W,H=2600,2000;z=Kagit(W,H,seed=77);o=Image.open('tex/k12.png');w0,h0=o.size
t=o.crop((int(w0*.20),int(h0*.80),int(w0*.80),h0));f=2050/t.width;t=t.resize((2050,int(t.height*f)),3);r=np.asarray(t);mm=np.uint8(r[...,3]>128);al_=r[...,3:]/255.;aa=np.uint8(r[...,:3]*al_+255*(1-al_));L=np.where(mm>0,0,255).astype('u1')
K=kalem(aa,mm,L,3,tone=1.35);K=np.clip(K*1.35,0,1);yy,xx_=np.mgrid[:K.shape[0],:K.shape[1]];r9=np.random.default_rng(4);cz=r9.normal(0,1,400)[((xx_+yy*.5)/16).astype(int)%400];K=K*np.clip((yy-40-28*cz-60)/90,0,1);z.koy(K,None,270,1010);z.yazi('cuban kolye',150,130,250,rot=2,kal=700,koyu=1);z.cizgi([(160,410),(640,392),(1130,368)],6,.95,tek=2)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();z.logo(lg.crop(b_),2020,190,420)
z.yazi('kilit',1500,640,150,rot=2,koyu=1);z.cizgi([(1560,820),(1530,920),(1420,1040)],6,.85,ok=True)
A,F_=z.bas();Image.fromarray(A).save('tex/k12s.png')
B=np.asarray(Image.open('tex/k12.png').crop((0,0,900,900)));q=B[...,3:]/255.;P_=Image.new('RGB',(2000,900));P_.paste(Image.fromarray(np.uint8(B[...,:3]*q+18*(1-q))),(0,0));P_.paste(Image.fromarray(A).resize((1100,846)),(900,0));P_.save('t5.jpg')
