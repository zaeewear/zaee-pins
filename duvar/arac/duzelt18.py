import cv2,numpy as np
a=cv2.imread('v4/canta.jpg').astype('f4');H,W=a.shape[:2]
# pembe kâğıdın sağ kenarı: kusurun üstünde ve altında ölçülür
g=a.mean(2);E=[]
for y in list(range(1240,1420,12))+list(range(1720,2350,12)):
    r=cv2.GaussianBlur(a[y-3:y+4].mean(0)[None],(5,1),0)[0];
    if y>1700:x=1800+np.abs(np.diff(r[1800:1900].mean(1))).argmax();E.append((y,x))
p=np.polyfit(*np.array(E,'f4').T,2);print(p,np.polyval(p,[1500,1700,2000]))
cv2.imwrite('t6.jpg',a[1380:1760,1600:2000])
Y0,Y1=1455,1690;dy=250;b=a.copy()
yy,xx=np.mgrid[Y0:Y1,1640:1860].astype('f4');ed=np.polyval(p,yy);sx=xx+(np.polyval(p,yy+dy)-ed);src=cv2.remap(a,sx.astype('f4'),(yy+dy).astype('f4'),cv2.INTER_LINEAR)
m=np.clip(ed-xx+.5,0,1)*np.clip((xx-1645)/25,0,1)*np.clip((yy-Y0)/12,0,1)*np.clip((Y1-yy)/12,0,1);m=m[...,None]
ref=a[Y0:Y1,1600:1640].reshape(-1,3).mean(0)-a[Y0+dy:Y1+dy,1600:1640].reshape(-1,3).mean(0);src+=ref
b[Y0:Y1,1640:1860]=b[Y0:Y1,1640:1860]*(1-m)+src*m
cv2.imwrite('v4/canta2.jpg',np.uint8(b.clip(0,255)),[1,96]);cv2.imwrite('t5.jpg',np.hstack([a[1380:1760,1600:2000],b[1380:1760,1600:2000]]))
