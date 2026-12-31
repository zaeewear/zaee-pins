# pano çekimi + arkası dönük manken (kendi pikseli) + duvara düşen gölge
import sys,cv2,numpy as np
a,o=sys.argv[1:3];d=cv2.imread(a).astype('f4')/255;H,W=d.shape[:2];z=np.load('n6m.npz');F=z['F'][...,::-1].astype('f4')/255;A=z['A'].astype('f4')/255
Yy=np.mgrid[:A.shape[0],:A.shape[1]][0]/A.shape[0];e=cv2.GaussianBlur(cv2.erode(A,np.ones((9,9),np.uint8)),(0,0),1.6);q=np.clip((Yy-.27)/.03,0,1);A=A*(1-q)+np.minimum(A,e)*q
w=int(W*.80);k=w/F.shape[1];F=cv2.resize(F,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);A=cv2.resize(A,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);h=F.shape[0];x=int(W*.395);y=H-h
C=np.zeros_like(d);M=np.zeros((H,W),'f4');w2=min(w,W-x);C[y:,x:x+w2]=F[:,:w2];M[y:,x:x+w2]=A[:,:w2]
g=W/1920
def gl(dx,dy,s):
    m=np.pad(M,((0,400),(0,400)),'edge');m=cv2.GaussianBlur(m,(0,0),s*g);T=np.float32([[1,0,dx*g],[0,1,dy*g]]);return cv2.warpAffine(m,T,(m.shape[1],m.shape[0]),borderMode=cv2.BORDER_REPLICATE)[:H,:W]
d=cv2.GaussianBlur(d,(0,0),.7*g);d*=(1-.42*gl(70,60,60)-.12*gl(10,30,140))[...,None]
r=d*(1-M[...,None])+C*M[...,None];n=np.random.default_rng(3).normal(0,1,(H,W)).astype('f4');n=cv2.GaussianBlur(n,(0,0),.8);r+=(n/n.std()*.008*(1-M))[...,None]
cv2.imwrite(o,np.uint8(r.clip(0,1)*255+.5),[cv2.IMWRITE_JPEG_QUALITY,96])
