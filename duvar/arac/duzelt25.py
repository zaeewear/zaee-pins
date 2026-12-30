import numpy as np,cv2
from PIL import Image
a=np.asarray(Image.open('v4/defter.jpg')).copy();o=a.copy()
def kopya(x0,y0,x1,y1,dx,dy):
    m=np.zeros(a.shape[:2],'f4');m[y0:y1,x0:x1]=1;m=cv2.GaussianBlur(m,(0,0),4)[...,None];a[:]=np.uint8(a*(1-m)+np.roll(a,(-dy,-dx),(0,1))*m+.5)
kopya(885,2055,965,2098,0,75)
r=a[715:790,1790:1850];w=(r.min(2)>243);print(w.sum())
w=cv2.dilate(np.uint8(w),np.ones((7,7)));pap=np.median(a[720:800,1700:1770].reshape(-1,3),0);nz=a[715:790,1700:1760].astype('f4');k=cv2.GaussianBlur(w.astype('f4'),(0,0),1.2)[...,None];a[715:790,1790:1850]=np.uint8(r*(1-k)+nz*k)
Image.fromarray(a).save('v4/defter2.jpg',quality=95,subsampling=0)
W=Image.new('RGB',(1500,1500))
for q,s in enumerate((o,a)):
    im=Image.fromarray(s);W.paste(im.crop((1750,680,2000,930)).resize((750,750)),(q*750,0));W.paste(im.crop((750,1900,1050,2200)).resize((750,750)),(q*750,750))
W.save('t5.jpg')
