import cv2,numpy as np
from scipy import ndimage as nd
a=cv2.imread('v4/taki.jpg').astype('f4');H,W=a.shape[:2];M=cv2.imread('v4/taki-maske.png',0);print(M.shape,M.max());m=np.uint8(M>128)
r=np.random.default_rng(2);g=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype('f4'),(0,0),.9)[...,None]*2.
# koyu kadife zemini, çevreden taşınmış
lum=a.mean(2);kad=np.uint8((lum<45)&(cv2.dilate(m,np.ones((25,25),'u1'))==0));k=kad[...,None].astype('f4');s=35
z=cv2.GaussianBlur(a*k,(0,0),s)/np.maximum(cv2.GaussianBlur(k,(0,0),s)[...,None],1e-3);z=np.minimum(z,30)*.72+g
d=cv2.dilate(m,cv2.getStructuringElement(2,(17,17)));hal=np.uint8((d>0)&(m==0)&(lum>30));ys,xs=np.where(m)
ma=cv2.GaussianBlur((m).astype('f4'),(0,0),1.1)
# konturun kendisi: maske 2 px içeri, çevresi kadife
mi=cv2.GaussianBlur(cv2.erode(m,cv2.getStructuringElement(2,(5,5))).astype('f4'),(0,0),1.0)
ring=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(2,(19,19))).astype('f4'),(0,0),2)*(1-mi)
# cımbız ve lup korunur
R=np.zeros((H,W),'f4');R[1420:3380,600:2360]=1;kor=np.zeros((H,W),'u1');cv2.fillConvexPoly(kor,np.int32([[1415,1810],[1450,1810],[1830,2640],[1700,2700]]),1);R*=1-kor
k=(ring*R)[...,None];b=a*(1-k)+z*k
b=np.uint8(b.clip(0,255));cv2.imwrite('v4/taki2.jpg',b,[1,95]);cv2.imwrite('t5.jpg',np.hstack([b[1400:2650,650:1350],b[2350:3600,1150:1850],b[1350:2600,1700:2400]]))

W=np.full((1250,1000,3),0,'u1');W[:]=cv2.resize(b,(1000,1250),interpolation=cv2.INTER_AREA);cv2.imwrite('t5.jpg',np.hstack([W,b[2350:3600,1150:1850],b[1350:2600,1700:2400]]))
