# python3 iki.py sonuc.jpg ikinci.png : ikinci kâğıttaki gerçek ürünü birebir renginde yerine koyar
import sys,cv2,numpy as np
o,a=sys.argv[1:3];f=cv2.imread(a.replace('.png','-foto.png'),-1).astype('f4')/65535;m=cv2.imread(a.replace('.png','-maske.png'),-1).astype('f4')/65535;d=cv2.imread(o).astype('f4')/255
M=np.clip(m[...,1:2]/np.maximum(m[...,3:],1e-3),0,1)*f[...,3:];cv2.imwrite(o,np.uint8(np.clip(d*(1-M)+f[...,:3]*M,0,1)*255+.5),[1,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
