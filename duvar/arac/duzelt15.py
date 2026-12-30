import cv2,numpy as np
a=cv2.imread('v4/hattat.jpg').astype('f4');H,W=a.shape[:2]
m=np.zeros((H,W),'u1');cv2.fillConvexPoly(m,np.int32([[330,240],[2730,310],[2725,1560],[230,1560]]),255);m=cv2.erode(m,np.ones((15,15),'u1')).astype('f4')/255
s=np.zeros((H,W),'f4')
def ciz(P,k):
    for (p,k0),(q,k1) in zip(zip(P,k),list(zip(P,k))[1:]):
        n=30
        for i in range(n+1):t=i/n;cv2.circle(s,(int((p[0]*(1-t)+q[0]*t)*8),int((p[1]*(1-t)+q[1]*t)*8)),int((k0*(1-t)+k1*t)*8),1,-1,cv2.LINE_AA,3)
ciz([(1008,541),(1056,524)],(4.5,5));ciz([(960,840),(996,842)],(5,5.5))
ciz([(2076,683),(2104,698)],(4.5,4.5))
lum=a.mean(2);pp=cv2.resize(cv2.dilate(cv2.resize(lum,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),np.ones((31,31))),(W,H));pp=cv2.GaussianBlur(pp,(0,0),30)
t=np.clip((pp-14-lum)/(pp-14-95),0,1)*m;t=np.maximum(t,cv2.GaussianBlur(s,(0,0),1.)*m)[...,None]
b=a*(1-t)+np.array([34,30,29],'f4')*t;b=np.uint8(b.clip(0,255));cv2.imwrite('v4/hattat2.jpg',b,[1,95])
cv2.imwrite('t5.jpg',np.hstack([b[400:1500,350:1450],b[400:1500,1500:2600]]))
