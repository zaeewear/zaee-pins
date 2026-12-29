import sys;sys.path.insert(0,'.')
from kagit import *
a=al('zaeestudio-logo-oversize-tisort',2)
# baskı bölgesi (fotoğraftan) : 06 + zaeestudio + alt yazı
x0,y0,x1,y1=690,1250,1660,2760;c=a[y0:y1,x0:x1].copy()
# baskı eğimini düzelt
f=2.2;c=cv2.resize(c,None,fx=f,fy=f,interpolation=cv2.INTER_LANCZOS4);h,w=c.shape[:2]
hsv=cv2.cvtColor(c,cv2.COLOR_RGB2HSV);dark=np.uint8(c.max(2)<105);pem=np.uint8((c[...,0].astype(int)-c[...,1]>38));ink=cv2.morphologyEx(dark|pem,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
n,l,s,_=cv2.connectedComponentsWithStats(ink);ink=np.isin(l,[i for i in range(1,n) if s[i,4]>150]).astype(np.uint8)
# iç beyazlar: kapalı alanlar
cl=cv2.morphologyEx(ink,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));ff=cl.copy();cv2.floodFill(ff,None,(0,0),2);ic=np.uint8(ff!=2);n,l,s,_=cv2.connectedComponentsWithStats(ic);ic=np.isin(l,[i for i in range(1,n) if s[i,4]>60000]).astype(np.uint8);M=np.maximum(ic,ink)
print(c.shape);o=np.full_like(c,150);o[M>0]=c[M>0];Image.fromarray(o).resize((w//2,h//2)).save('t5.jpg');np.savez('v4/k4.npz',c=c,M=M)
