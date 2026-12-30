import sys;sys.path.insert(0,'.')
from kagit import *
from scipy.spatial import cKDTree
S='falling-angel-nakisli-premium-esofman'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=2500,3500;z=Kagit(W,H,seed=371);a=al(S,0);h0,w0=a.shape[:2];rng=np.random.default_rng(6)
G=cv2.GaussianBlur(a,(0,0),.9).astype(int);v=G.max(2);sat=v-G.min(2)
k=np.uint8(v<92);k[:int(.092*h0)]=0;k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)))
bg=np.uint8(G.min(2)>226);n,l,st,_=cv2.connectedComponentsWithStats(bg,connectivity=4);dis=np.isin(l,[i for i in range(1,n) if st[i,4]>1500]);R0=int(.27*h0);R1=int(.905*h0)
k[R0:R1]=np.uint8(~dis)[R0:R1];k[R1-90:]&=np.uint8((sat>25)|(v<110))[R1-90:];ten=np.uint8((G[...,0]-G[...,2]>14)&(v>45));ten[int(.2*h0):]=0;k[cv2.dilate(ten,np.ones((5,5)))>0]=0
k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5),'u1'));k[R0:]=cv2.morphologyEx(k[R0:],cv2.MORPH_CLOSE,np.ones((7,7),'u1'));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax())
orta=int(.4995*w0)
for A_ in(slice(0,orta),slice(orta,w0)):
    p_=k[int(.62*h0):,A_];p_=np.pad(p_,150);p_=cv2.morphologyEx(p_,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(141,141)))[150:-150,150:-150];k[int(.62*h0):,A_]=p_
inv=np.uint8(k==0);n,l,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,0]>2 and st[i,1]>2 and st[i,0]+st[i,2]<w0-2 and st[i,1]+st[i,3]<h0-2 and st[i,4]<4000:k[l==i]=1
ys,xs=np.where(k);e=16;y0,y1,x0,x1=ys.min()-e,min(h0,ys.max()+e),xs.min()-e,xs.max()+e;q=a.copy();a=a[y0:y1,x0:x1];k=cv2.erode(k[y0:y1,x0:x1],np.ones((3,3)))
f=1640/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),3)>.5);print(h,w)
Y,X=np.mgrid[:h,:w].astype('f4');px,py=(W-w)//2,480
z.F[py:py+h,px:px+w]=np.dstack([a/255.,cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')).astype('f4'),(0,0),1.5)])
kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4'),(0,0),1.1);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std()
K=np.maximum(cv2.remap(kn,X+j*5+5,Y+j*3,1),cv2.remap(kn,X-j*4-3,Y+2,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('pirinç kabartma',130,90,230,rot=2,kal=700,koyu=1);z.cizgi([(140,370),(700,358),(1210,338)],6,.95,tek=2);z.logo(lg,2010,170,370)
A,F_=z.bas();Image.fromarray(A).save('tex/k37.png');Image.fromarray(F_).save('tex/k37f.png')
# --- kabartma haritası
from scipy import ndimage as nd
b=al(S,3);s=1484/1200;b=b[int(424*s):int(886*s),int((1004-900)*s):int((1538-900)*s)];q=2.6;b=cv2.resize(b,None,fx=q,fy=q,interpolation=cv2.INTER_CUBIC);hh,ww=b.shape[:2];print(ww,hh)
lu=cv2.GaussianBlur(b,(0,0),1.5).max(2).astype('f4');dk=cv2.GaussianBlur(np.float32(lu>52),(0,0),7);ma=np.uint8(dk>.42);n,l,st,_=cv2.connectedComponentsWithStats(ma)
for i in range(1,n):
    if st[i,4]<700:ma[l==i]=0
inv=np.uint8(cv2.morphologyEx(ma,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)))==0);n,l,st,_=cv2.connectedComponentsWithStats(inv,connectivity=4)
for i in range(1,n):
    if st[i,4]<5200:ma[l==i]=1
ma=cv2.morphologyEx(ma,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)))
D=cv2.distanceTransform(ma,cv2.DIST_L2,5);dom=np.sqrt(1-(1-np.clip(D/46,0,1))**2)
def gz(s):
    k_=max(1,int(s/3));g=cv2.GaussianBlur(cv2.resize(rng.normal(0,1,(hh//k_+2,ww//k_+2)).astype('f4'),(ww,hh),interpolation=cv2.INTER_CUBIC),(0,0),s);return g/g.std()
L0=cv2.GaussianBlur(lu,(0,0),9)/255;L1=(cv2.GaussianBlur(lu,(0,0),2.0)-cv2.GaussianBlur(lu,(0,0),9))/255
# çekiç izli zemin
N=3600;pt=np.c_[rng.uniform(0,hh,N),rng.uniform(0,ww,N)]
yy,xx=np.mgrid[:hh,:ww];d1,_=cKDTree(pt).query(np.c_[yy.ravel(),xx.ravel()],k=1,workers=4);cek=cv2.GaussianBlur((np.clip(d1.reshape(hh,ww)/22,0,1)**2).astype('f4'),(0,0),2.6)
# sol üstteki bulut henüz çizili
ys_=(yy/hh);xs_=(xx/ww);ham=np.zeros((hh,ww),'f4');cv2.fillPoly(ham,[np.int32([(int(x*ww),int(y*hh)) for x,y in((-.1,.47),(.19,.49),(.235,.62),(.36,.80),(.40,1.1),(-.1,1.1))])],1);ham=np.clip((cv2.GaussianBlur(ham,(0,0),22)+gz(16)*.10-.5)*4+.5,0,1)
Hk=(dom*2.5+dom*L0*1.5+np.clip(L1,-.35,.35)*2.6*cv2.GaussianBlur(ma.astype('f4'),(0,0),2))+(1-ma)*(cek*.42-.25)
ciz=cv2.GaussianBlur(cv2.morphologyEx(ma,cv2.MORPH_GRADIENT,np.ones((3,3),'u1')).astype('f4'),(0,0),1.6);Lz=cv2.GaussianBlur(lu,(0,0),4);ic=cv2.GaussianBlur(np.float32(np.abs(cv2.Laplacian(Lz,5,ksize=5))>14)*ma,(0,0),1.3)
Hh=-np.clip(ciz*1.0+ic*.6,0,1)*.30+gz(120)*.10;Hm=Hk*(1-ham)+Hh*ham
Hm=cv2.GaussianBlur(Hm.astype('f4'),(0,0),1.1);oy=np.clip((cv2.GaussianBlur(Hm,(0,0),16)-Hm)*.85+.16,0,1)*(1-ham)+ham*np.clip((ciz+ic)*.8,0,.8);oy=np.clip(oy+(1-ma)*.10*(1-ham)+.02*gz(40),0,1)
ke=np.clip((np.minimum(np.minimum(xx,ww-1-xx),np.minimum(yy,hh-1-yy))-4)/34,0,1);ke=ke*ke*(3-2*ke);Hm=(Hm*ke).astype('f4');oy=oy*ke+.05*(1-ke)
np.save('tex/k37h.npy',cv2.resize(Hm,(1100,int(1100*hh/ww)),interpolation=cv2.INTER_AREA));Image.fromarray(np.uint16((Hm-Hm.min())/(Hm.max()-Hm.min())*65535)).save('tex/k37b.png');Image.fromarray(np.uint8(oy*255)).save('tex/k37o.png')
O=Image.new('RGB',(1800,1096));O.paste(Image.fromarray(A).resize((830,1096)),(0,0));p=Image.fromarray(np.uint8((Hm-Hm.min())/(Hm.max()-Hm.min())*255));p.thumbnail((960,1000));O.paste(p,(840,0));O.save('t6.jpg')
