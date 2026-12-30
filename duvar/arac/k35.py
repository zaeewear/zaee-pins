import sys;sys.path.insert(0,'.')
from kagit import *
S='kelebek-pullu-oversize-zip-hoodie'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
a=al(S,4).copy();h0,w0=a.shape[:2];rng=np.random.default_rng(6)
G=cv2.GaussianBlur(a,(0,0),.8).astype('f4');bg0=np.median(G[:60,:].reshape(-1,3),0);yy,xx=np.mgrid[:h0,:w0]
ka=np.r_[G[:, :40].reshape(-1,3),G[:,-40:].reshape(-1,3)];kx=np.r_[xx[:,:40].ravel(),xx[:,-40:].ravel()]/w0;ky=np.r_[yy[:,:40].ravel(),yy[:,-40:].ravel()]/h0
B=np.c_[np.ones_like(kx),kx,ky,ky**2];co=np.linalg.lstsq(B[::7],ka[::7],rcond=None)[0];X=xx/w0;Y=yy/h0;arka=np.stack([co[0,i]+co[1,i]*X+co[2,i]*Y+co[3,i]*Y**2 for i in range(3)],-1)
d=np.abs(G-arka).max(2);bg=np.uint8(d<22);n,l,st,_=cv2.connectedComponentsWithStats(bg,connectivity=4)
k=np.ones((h0,w0),'u1')
for i in range(1,n):
    x,y,w,h,ar=st[i]
    if (x==0 or y==0 or x+w==w0 or y+h==h0) and ar>150:k[l==i]=0
k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3),'u1'));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());k=cv2.erode(k,np.ones((3,3)),borderValue=1)
W,H=2700,3250;z=Kagit(W,H,seed=351);f=1.83;a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),2.2)>.5);px,py=(W-w)//2,H-h;print(h,w,py)
z.F[py:py+h,px:px+w]=np.dstack([a/255.,cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),'u1'),borderValue=1).astype('f4'),(0,0),1.2)]);Y,X=np.mgrid[:h,:w].astype('f4')
kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4'),(0,0),1.1);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();K=np.maximum(cv2.remap(kn,X+j*4+7,Y+j*3+3,1),cv2.remap(kn,X-j*3-6,Y-4,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('telkâri',140,95,235,rot=2,kal=700,koyu=1);z.cizgi([(150,380),(360,369),(690,351)],6,.95,tek=2);z.logo(lg,2130,175,410)
A,F_=z.bas();Image.fromarray(A).save('tex/k35.png');Image.fromarray(F_).save('tex/k35f.png')
o=Image.new('RGB',(1000,1204));o.paste(Image.fromarray(A).resize((1000,1204)),(0,0));o.save('t6.jpg')
