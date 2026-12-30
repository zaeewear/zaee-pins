import sys;sys.path.insert(0,'.')
from kagit import *
from scipy.spatial import cKDTree
S='desert-nomad-nakisli-baggy-esofman-alti'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=2500,3300;z=Kagit(W,H,seed=361);a=al(S,0);h0,w0=a.shape[:2];rng=np.random.default_rng(6)
G=cv2.GaussianBlur(a,(0,0),.9).astype(int);v=G.max(2);sat=v-G.min(2)
k=np.uint8(v<92);k[:int(.082*h0)]=0;k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)))
bg=np.uint8(G.min(2)>226);n,l,st,_=cv2.connectedComponentsWithStats(bg,connectivity=4);dis=np.isin(l,[i for i in range(1,n) if st[i,4]>1500]);R0=int(.27*h0);R1=int(.905*h0)
k[R0:R1]=np.uint8(~dis)[R0:R1];k[R1-90:]&=np.uint8((sat>25)|(v<110))[R1-90:];k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5),'u1'));k[R0:]=cv2.morphologyEx(k[R0:],cv2.MORPH_CLOSE,np.ones((7,7),'u1'));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax())
inv=np.uint8(k==0);n,l,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,0]>2 and st[i,1]>2 and st[i,0]+st[i,2]<w0-2 and st[i,1]+st[i,3]<h0-2 and st[i,4]<4000:k[l==i]=1
ys,xs=np.where(k);e=16;y0,y1,x0,x1=ys.min()-e,min(h0,ys.max()+e),xs.min()-e,xs.max()+e;q=a.copy();a=a[y0:y1,x0:x1];k=cv2.erode(k[y0:y1,x0:x1],np.ones((3,3)))
f=1640/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),3)>.5);print(h,w)
Y,X=np.mgrid[:h,:w].astype('f4');px,py=(W-w)//2,480
z.F[py:py+h,px:px+w]=np.dstack([a/255.,cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')).astype('f4'),(0,0),1.5)])
kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4'),(0,0),1.1);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std()
K=np.maximum(cv2.remap(kn,X+j*5+5,Y+j*3,1),cv2.remap(kn,X-j*4-3,Y+2,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('taş mozaik',130,90,230,rot=2,kal=700,koyu=1);z.cizgi([(140,370),(560,358),(900,338)],6,.95,tek=2);z.logo(lg,2010,170,370)
A,F_=z.bas();Image.fromarray(A).save('tex/k36.png');Image.fromarray(F_).save('tex/k36f.png')
# --- mozaik döşemesi
b=al(S,3);s=1484/1200;b=b[int(0*s):int(868*s),int((1186-900)*s):int((1670-900)*s)];hh,ww=b.shape[:2];print(ww,hh)
im=cv2.bilateralFilter(cv2.medianBlur(b,5),9,60,9).astype('f4');g=cv2.GaussianBlur(im,(0,0),2.2)
gx=np.stack([cv2.Sobel(g[...,i],5,1,0) for i in range(3)],-1);gy=np.stack([cv2.Sobel(g[...,i],5,0,1) for i in range(3)],-1)
Jxx,Jyy,Jxy=[cv2.GaussianBlur((p).sum(2),(0,0),7) for p in(gx*gx,gy*gy,gx*gy)];th=.5*np.arctan2(2*Jxy,Jxx-Jyy);det=np.sqrt(Jxx+Jyy);det=cv2.GaussianBlur(det,(0,0),5);dn=.55+1.6*np.clip(det/np.percentile(det,90),0,1.3)
# yüz çevresi daha ince
yy,xx=np.mgrid[:hh,:ww];fx,fy=(1452-1186)*s,555*s;dn+=3.0*np.exp(-(((xx-fx)/(48*s))**2+((yy-fy)/(56*s))**2))
N=8200;p=(dn/dn.sum()).ravel();P=np.c_[np.unravel_index(rng.choice(hh*ww,N,False,p=p),(hh,ww))][:, [0,1]] if False else np.array(np.unravel_index(rng.choice(hh*ww,N,False,p=p),(hh,ww))).T.astype('f4')
pix=np.c_[yy.ravel(),xx.ravel()].astype('f4');wt=dn.ravel()
for it in range(28):
    t=th[P[:,0].astype(int).clip(0,hh-1),P[:,1].astype(int).clip(0,ww-1)];c,s_=np.cos(t),np.sin(t);_,ix=cKDTree(P).query(pix,k=7,workers=4);D=pix[:,None]-P[ix];u=np.abs(D[...,1]*c[ix]+D[...,0]*s_[ix]);w_=np.abs(-D[...,1]*s_[ix]+D[...,0]*c[ix]);en=ix[np.arange(len(pix)),np.maximum(u,w_).argmin(1)]
    W_=np.bincount(en,wt,N)+1e-6;P=np.c_[np.bincount(en,wt*pix[:,0],N)/W_,np.bincount(en,wt*pix[:,1],N)/W_].astype('f4')
al_=np.bincount(en,minlength=N);t=th[P[:,0].astype(int).clip(0,hh-1),P[:,1].astype(int).clip(0,ww-1)];ren=np.stack([np.bincount(en,im[...,i].ravel(),N)/np.maximum(al_,1) for i in range(3)],1)
np.savez('tex/k36m.npz',P=P,t=t,al=al_,ren=ren,hh=hh,ww=ww);print(np.percentile(al_,[1,20,50,80,99]))
o=np.full((hh*2,ww*2,3),150,'u1')
for i in range(N):
    r=.46*al_[i]**.5*2;c,s_=np.cos(t[i])*r,np.sin(t[i])*r;x,y=P[i,1]*2,P[i,0]*2;cv2.fillPoly(o,[np.int32([[x+c-s_,y+s_+c],[x-c-s_,y-s_+c],[x-c+s_,y-s_-c],[x+c+s_,y+s_-c]])],tuple(float(q) for q in ren[i]))
O=Image.new('RGB',(1600,1200));O.paste(Image.fromarray(A).resize((830,1096)),(0,0));q=Image.fromarray(o);q.thumbnail((760,1200));O.paste(q,(840,0));O.save('t6.jpg')
