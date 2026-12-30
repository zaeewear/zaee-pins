# ip kırmızısını üründeki kırmızıya yaklaştırır (eşofman fotoğrafına dokunmaz)
import numpy as np,cv2
from PIL import Image
a=np.asarray(Image.open('v4/kilim.jpg')).astype('f4');r,g,b=a[...,0],a[...,1],a[...,2]
w=np.clip((r-1.9*g)/40,0,1)*np.clip((r-1.6*b)/40,0,1);w[:2150,:1330]=0;w=cv2.GaussianBlur(w,(0,0),1)[...,None]
o=a*np.array([.80,.92,1.10]);a=a*(1-w)+o*w;o=Image.fromarray(np.uint8(a.clip(0,255)+.5));o.save('v4/kilim2.jpg',quality=95,subsampling=0);o.resize((1000,1250)).save('t5.jpg')
