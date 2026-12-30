# karton üstündeki taşların odadan aldığı sıcak rengi nötr gümüşe çeker
import numpy as np,cv2
from PIL import Image
a=np.asarray(Image.open('v4/kanat.jpg')).astype('f4');m=np.zeros(a.shape[:2],'u1')
cv2.fillPoly(m,[np.int32(np.array([(369,748),(945,773),(942,1230),(342,1202)])*2.88)],1)
w=np.clip((a[...,0]-a[...,2]+2)/8,0,1)*m;y=a@np.array([.3,.59,.11],'f4');s=np.stack([y*1.0,y*1.01,y*1.03],2)
a=a*(1-w[...,None])+s*w[...,None];o=Image.fromarray(np.uint8(a.clip(0,255)));o.save('v4/kanat2.jpg',quality=95,subsampling=0);o.crop((1300,2300,2300,3300)).save('t5.jpg')
