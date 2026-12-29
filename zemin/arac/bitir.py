# kamera izi: hafif kenar kararmasi, optik yumusaklik, sensor kumu
import cv2,numpy as np,sys
a=cv2.imread(sys.argv[1]).astype(np.float32)/255;h,w=a.shape[:2];a=cv2.GaussianBlur(a,(0,0),.7)
y,x=np.mgrid[0:h,0:w];r=np.hypot((x-w/2)/(w/2),(y-h/2)/(h/2));a*=(1-.07*np.clip(r-.35,0,1)**2)[...,None]
g=np.random.default_rng(4);n=cv2.GaussianBlur(g.normal(0,1,(h,w,1)).astype(np.float32),(0,0),.8)[...,None]+.35*cv2.GaussianBlur(g.normal(0,1,(h,w,3)).astype(np.float32),(0,0),1.1)
a+=n*.014*(1.15-a.mean(2,keepdims=True));cv2.imwrite(sys.argv[2],(a.clip(0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,94])
