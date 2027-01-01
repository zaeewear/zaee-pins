import cv2,numpy as np,glob
from PIL import Image
O=[]
def t(p,i,x0,x1,y0,y1):
    f=glob.glob(f'prodb/{p}*-{i}.png')[0];a=np.array(Image.open(f).convert('RGB'));h,w=a.shape[:2];m=np.zeros((h,w),'f4');m[int(y0*h):,int(x0*w):int(x1*w)]=1;m[int(y1*h):]=1;M=cv2.GaussianBlur(m,(0,0),1.3)[...,None];a=np.uint8(a*(1-M)+255*M)
    v=np.uint8((255-a.min(2))>6);n,l,st,_=cv2.connectedComponentsWithStats(v);a[l!=1+st[1:,4].argmax()]=255;Image.fromarray(a).save(f);q=Image.fromarray(a);q.thumbnail((400,560));O.append(q)
for i in(100,105,106,107,108):t('scuba-oversize-double',i,.33,.72,.778,.892)
t('premium-nakisli-shadow',108,.30,.70,.826,.862);t('premium-nakisli-shadow',107,.30,.70,.84,.90)
K=Image.new('RGB',(2800,560),(120,160,200));[K.paste(q,(j*400,0)) for j,q in enumerate(O)];K.save('bb.jpg')
