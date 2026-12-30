import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='tribal-heart-tasli-oversize-tisort'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
a0=al(S,0);a=a0.copy();h0,w0=a.shape[:2];rng=np.random.default_rng(6)
G=cv2.GaussianBlur(a,(0,0),.8);bg=np.uint8(G.min(2)>225);n,l,st,_=cv2.connectedComponentsWithStats(bg,connectivity=4);k=np.uint8(l!=l[4,4]);k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5),'u1'));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax())
ys,xs=np.where(k);e=12;c_=slice(ys.min()-e,ys.max()+e),slice(xs.min()-e,xs.max()+e);a=a[c_];k=cv2.erode(k[c_],np.ones((3,3)))
W,H=2700,2900;z=Kagit(W,H,seed=381);f=2180/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),4)>.5);print(h,w);px,py=(W-w)//2,480
z.F[py:py+h,px:px+w]=np.dstack([a/255.,cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')).astype('f4'),(0,0),1.5)]);Y,X=np.mgrid[:h,:w].astype('f4')
kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4'),(0,0),1.1);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();K=np.maximum(cv2.remap(kn,X+j*4+7,Y+j*3+3,1),cv2.remap(kn,X-j*3-6,Y-4,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('neon',140,95,235,rot=2,kal=700,koyu=1);z.cizgi([(150,380),(300,370),(530,354)],6,.95,tek=2);z.logo(lg,2130,175,410)
A,F_=z.bas();Image.fromarray(A).save('tex/k38.png');Image.fromarray(F_).save('tex/k38f.png')
# --- neon hattı
h_,w_=a0.shape[:2];c=a0[int(.28*h_):int(.62*h_),int(.22*w_):int(.78*w_)];s=1250/c.shape[1]*2;c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC).astype('f4')
r=cv2.GaussianBlur(c[...,0]-.5*(c[...,1]+c[...,2]),(0,0),4);M=np.uint8(r>38);M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(19,19)));n,l,st,_=cv2.connectedComponentsWithStats(M)
for i in range(1,n):
    if st[i,4]<900:M[l==i]=0
xs=np.where(M)[1];ox=(xs.min()+xs.max())/2;ys=np.where(M)[0];oy=(ys.min()+ys.max())/2;F=cv2.GaussianBlur(M.astype('f4'),(0,0),3);T=np.float32([[-1,0,2*ox],[0,1,0]]);F=(F+cv2.warpAffine(F,T,(F.shape[1],F.shape[0])))/2;M=np.uint8(F>.42);M=cv2.dilate(M,cv2.getStructuringElement(2,(7,7)));M=np.uint8(cv2.GaussianBlur(M.astype('f4'),(0,0),4)>.5)
C,_=cv2.findContours(M,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);import pickle;L=[]
for q in C:
    q=q[:,0].astype('f8')
    if len(q)<140:continue
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([q,q[:1]]),axis=0),axis=1))];n=int(d[-1]/4);t=np.linspace(0,d[-1],n,endpoint=False);Q=np.c_[np.interp(t,d,np.r_[q[:,0],q[0,0]]),np.interp(t,d,np.r_[q[:,1],q[0,1]])]
    for k in range(2):Q[:,k]=nd.gaussian_filter1d(Q[:,k],3.2,mode='wrap')
    L.append((Q-[ox,oy])/2)
pickle.dump(L,open('tex/k38.pkl','wb'));print(len(L),[len(q) for q in L])
o=np.zeros((1200,1300,3),'u1')
for q in L:cv2.polylines(o,[np.int32(q*1.8+[650,600])],True,(255,60,60),7,cv2.LINE_AA)
O=Image.new('RGB',(2320,1200));O.paste(Image.fromarray(A).resize((1000,1074)),(0,0));O.paste(Image.fromarray(o),(1010,0));O.save('t6.jpg')
