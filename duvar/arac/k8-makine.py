import sys;sys.path.insert(0,'.')
from kagit import *
im=Image.open('t5.png') if 0 else None
a=al('heritage-patch-oversize-premium-tisort',4);a=np.asarray(a)[...,:3].astype('uint8');H0,W0=a.shape[:2]
a=a[int(H0*.28):int(H0*.75),int(W0*.2):int(W0*.8)];k=a.shape[1]/1186
a=a[int(120*k):int(1130*k),int(265*k):int(1000*k)]          # yalnız sırt işlemesi
f=a.astype('f4');b=cv2.GaussianBlur(f,(0,0),2.2);sat=b.max(2)-b.min(2);g=np.uint8((sat>15)&(b.max(2)>46)|(sat>26)|(b.max(2)>74))
g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))
n,l,s,_=cv2.connectedComponentsWithStats(g);print(n,sorted(s[1:,4])[-30:],a.shape)
for i in range(1,n):
    if s[i,4]<1500*k*k:g[l==i]=0
ff=cv2.copyMakeBorder(1-g,0,0,0,0,cv2.BORDER_CONSTANT);n,l,s,_=cv2.connectedComponentsWithStats(ff)
for i in range(1,n):
    if s[i,4]<900*k*k:g[l==i]=1
al_=cv2.GaussianBlur(cv2.erode(g,np.ones((3,3),np.uint8)).astype('f4'),(0,0),1.4)
h,w=g.shape;S=2;h2,w2=h*S,w*S;P=np.zeros((h2+1600,w2+2000,4),np.uint8);HH,WW=P.shape[:2];x0,y0=1000,700
r=np.random.default_rng(4);nz=cv2.GaussianBlur(r.normal(0,1,(HH,WW)).astype('f4'),(0,0),1.2)*3
base=np.stack([15+nz,15+nz,17+nz],2)
F=cv2.resize(a,(w2,h2),interpolation=cv2.INTER_CUBIC).astype('f4');A=cv2.resize(al_,(w2,h2),interpolation=cv2.INTER_LINEAR)[...,None]
Z=base.copy();Z[y0:y0+h2,x0:x0+w2]=Z[y0:y0+h2,x0:x0+w2]*(1-A)+F*A;Z=np.uint8(np.clip(Z,0,255));AA=np.zeros((HH,WW),np.uint8);AA[y0:y0+h2,x0:x0+w2]=np.uint8(A[...,0]*255)
Image.fromarray(Z).save('tex/k8.png');Image.fromarray(np.dstack([Z,AA])).save('tex/k8f.png')
hg=cv2.GaussianBlur(AA,(0,0),5);Image.fromarray(hg).save('tex/k8h.png');print(WW,HH,x0/WW,y0/HH,w2/WW,h2/HH)
t=Image.fromarray(Z);t.thumbnail((1300,1300));t.save('t5.jpg',quality=92)
