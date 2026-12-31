# render + özgün renkli ekran katmanı -> jpg
import sys,cv2,numpy as np
a,o=sys.argv[1:3];d=cv2.imread(a).astype('f4')/255;f=cv2.imread(a.replace('.png','-foto.png'),-1).astype('f4')/65535
al=f[...,3:];U=f[...,:3];r=d*(1-al)+U*.97*al if 1 else d
g=np.random.default_rng(4).normal(0,1,d.shape[:2]).astype('f4');g=cv2.GaussianBlur(g,(0,0),.8);r=r+(g/g.std()*.007)[...,None]*(1-al)
cv2.imwrite(o,np.uint8(np.clip(r,0,1)*255+.5),[cv2.IMWRITE_JPEG_QUALITY,95])
