import cv2,numpy as np
from PIL import Image
R='/home/user/zaee-pins/duvar/gunluk/';F={'y1':'2027-01-05/6-pano-renk.jpg','y2':'2027-01-02/6-pano-koleksiyon.jpg','y3':'2027-01-04/6-celik-pano.jpg','y4':'2027-01-03/6-pano-renkler.jpg','y5':'2027-01-04/6-pano-renk-sirt.jpg'}
import os;O=Image.new('RGB',(5*520,650))
for j,(k,f) in enumerate(F.items()):
    d=cv2.imread(f'v4/{k}.png').astype('f4');g=cv2.GaussianBlur(np.random.default_rng(4).normal(0,1,d.shape[:2]).astype('f4'),(0,0),.8);d=np.uint8((d+(g/g.std()*1.6)[...,None]).clip(0,255))
    os.makedirs(os.path.dirname(R+f),exist_ok=True);cv2.imwrite(R+f,d,[1,94]);O.paste(Image.open(R+f).convert('RGB').resize((515,644),3),(j*520,0));print(f,d.shape)
O.save('yenipano.jpg')
