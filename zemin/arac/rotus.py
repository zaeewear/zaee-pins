# yalniz elle verilen noktalardaki minik siyah koseler: python3 rotus.py giris.png cikis.jpg x,y ...
import cv2,numpy as np,sys
r=cv2.imread(sys.argv[1]);h=r.max(2).astype(int);z=np.zeros(h.shape,np.uint8)
for a in sys.argv[3:]:
    x,y=map(int,a.split(','));g=np.zeros_like(z);cv2.circle(g,(x,y),17,1,-1);z|=((h<66)&(h-r.min(2)<24)&(g>0)).astype(np.uint8)
z=cv2.dilate(z,np.ones((5,5),np.uint8));cv2.imwrite(sys.argv[2],cv2.inpaint(r,z,4,cv2.INPAINT_TELEA),[1,95])
