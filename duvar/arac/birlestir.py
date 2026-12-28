# python3 birlestir.py x.png x.jpg : duvar tonlanır, fotoğraflar olduğu gibi üstüne konur
import sys,subprocess,cv2,numpy as np
a,o=sys.argv[1:3];subprocess.run([sys.executable,'ton.py',a,a.replace('.png','-duvar.png')],check=True)
d=cv2.imread(a.replace('.png','-duvar.png')).astype('f4');f=cv2.imread(a.replace('.png','-foto.png'),-1).astype('f4')/65535
al=f[...,3:];r=d*(1-al)+f[...,:3]*255*al
cv2.imwrite(o,np.uint8(np.clip(r,0,255)+.5),[cv2.IMWRITE_JPEG_QUALITY,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
