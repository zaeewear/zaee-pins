"""Beyaz ayakkabidaki ince koyu marka cizgilerini temizler: marka_sil.py <kare> <ust sinir orani>"""
import sys,cv2,numpy as np
f,y0=sys.argv[1],float(sys.argv[2])
i=cv2.imread(f'src/{f}.webp');m=cv2.imread(f'm/{f}.png',0);H,W=i.shape[:2];s=4
j=cv2.resize(i,(W//s,H//s),interpolation=cv2.INTER_AREA);mm=cv2.resize(m,(W//s,H//s))
g=cv2.cvtColor(j,cv2.COLOR_BGR2GRAY);c=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((17,17)))
k=((c.astype(int)-g>45)&(mm>200)&(g<130)).astype('u1');k[:int(y0*H/s)]=0
k=cv2.dilate(k,np.ones((5,5)));r=cv2.inpaint(j,k,5,cv2.INPAINT_TELEA)
a=cv2.GaussianBlur(cv2.resize(k.astype('f4'),(W,H)),(0,0),3)[...,None]
o=i*(1-a)+cv2.resize(r,(W,H),interpolation=cv2.INTER_CUBIC)*a
cv2.imwrite(f'src/{f}.webp',o.astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,97]);print(f,k.sum())
