import cv2,numpy as np
a=cv2.imread('v4/paket.jpg').astype('f4');H,W=a.shape[:2]
D=np.array([[1470,2323],[1681,2371],[1598,2728],[1384,2676]],'f4')
t=cv2.imread('tex/k11e.png',-1);h,w=t.shape[:2];M=cv2.getPerspectiveTransform(np.array([[0,0],[w,0],[w,h],[0,h]],'f4'),D)
lg=cv2.GaussianBlur(np.clip((t[...,:3].astype('f4').mean(2)-17)/215,0,1),(0,0),1.1);lg[:200]=0
L=cv2.warpPerspective(lg,M,(W,H),flags=cv2.INTER_AREA)[...,None]
m=np.zeros((H,W),'u1');cv2.fillConvexPoly(m,np.int32(np.round(D+[[2,2],[-2,2],[-2,-2],[2,-2]])),255);m=cv2.GaussianBlur(m.astype('f4')/255,(0,0),.9)[...,None]
Y,X=np.mgrid[:H,:W].astype('f4');g=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(H,W)).astype('f4'),(0,0),.9)[...,None]
base=np.array([31,29,29],'f4')+(1-((X-1384)/300+(Y-2323)/405)/2)[...,None].clip(0,1)*13+g*2.2
c=base*(1-L)+np.array([212,221,225],'f4')*L
# ip ve delik aynen kalsın
ip=np.zeros((H,W),'u1');lum=a.mean(2);z=(slice(2300,2400),slice(1530,1612));ip[z]=(lum[z]>105);ip=cv2.dilate(ip,np.ones((3,3),'u1'));ip=cv2.GaussianBlur(ip.astype('f4'),(0,0),.7)[...,None]
k=m*(1-ip);b=np.uint8((a*(1-k)+c*k).clip(0,255));cv2.imwrite('v4/paket2.jpg',b,[1,95]);cv2.imwrite('t5.jpg',cv2.resize(b[2050:2850,1250:1850],None,fx=1.4,fy=1.4))
