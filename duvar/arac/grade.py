import sys,numpy as np,cv2
a=cv2.imread(sys.argv[1]).astype('f4')/255;h,w=a.shape[:2]
a=a**float(sys.argv[3] if len(sys.argv)>3 else 1)  # 1'den küçük: gölgeleri açar
x=np.clip((a-.045)/.90,0,1);x=x*.55+(x*x*(3-2*x))*.45
yy,xx=np.mgrid[:h,:w];r=((xx/w-.42)**2+(yy/h-.45)**2)/.5;x*=(1-.20*r)[...,None]
b=cv2.GaussianBlur(np.clip(x-.8,0,1),(0,0),14);x=x+b*.25
x*=np.array([.975,1,1.012]);x=x+(cv2.GaussianBlur(x,(0,0),1)-x)*-.35
n=np.random.default_rng(1).normal(0,1,(h,w,3)).astype('f4');n=cv2.GaussianBlur(n,(0,0),.7);x+=n*.014
cv2.imwrite(sys.argv[2],np.uint8(np.clip(x,0,1)*255),[cv2.IMWRITE_JPEG_QUALITY,94])
