# python3 yama.py eski.png bolge.png x0,x1,y0,y1 cikti.png
import sys,cv2,numpy as np
a=cv2.imread(sys.argv[1]);b=cv2.imread(sys.argv[2]);h,w=a.shape[:2];x0,x1,y0,y1=map(float,sys.argv[3].split(','))
m=np.zeros((h,w),'f4');p=14;m[int((1-y1)*h)+p:int((1-y0)*h)-p,int(x0*w)+(p if x0>0 else 0):int(x1*w)-p]=1;m=cv2.GaussianBlur(m,(0,0),5)[...,None]
cv2.imwrite(sys.argv[4],np.uint8(a*(1-m)+b*m+.5))
