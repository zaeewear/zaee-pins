# fotoğraf tonu: hafif kontrast, ince sensör greni; keskinleştirme ve gölge açma yok
import sys,cv2,numpy as np
a=cv2.imread(sys.argv[1],-1)[...,:3].astype('f4');a/=65535. if a.max()>256 else 255.;h,w=a.shape[:2];k=float(sys.argv[3]) if len(sys.argv)>3 else .25
x=a*(1-k)+a*a*(3-2*a)*k;yy,xx=np.mgrid[:h,:w].astype('f4');r=((xx/w-.5)**2+(yy/h-.5)**2)*2;x*=(1-.10*r*r)[...,None]
g=np.random.default_rng(3);L=x.mean(2,keepdims=True);n=cv2.GaussianBlur(g.normal(0,1,(h,w,1)).astype('f4'),(0,0),.9)[...,None]*1.6+.35*g.normal(0,1,(h,w,3)).astype('f4');x=x+n*.0095*(.45+L*(1-L)*2.4)
cv2.imwrite(sys.argv[2],np.uint8(np.clip(x,0,1)*255+.5),[cv2.IMWRITE_JPEG_QUALITY,97,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
