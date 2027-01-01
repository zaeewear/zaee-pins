# bitmiş kareleri gün klasörüne jpg olarak koyar
import sys,os,subprocess as sp,cv2,numpy as np
from yaz7 import N,R,G
os.makedirs(R+G,exist_ok=True)
for n in N:
    k,fn,src=n[:3];h=R+G+fn
    if os.path.exists(h) and '-z' not in sys.argv:continue
    s='v4/'+src if src[0]=='h' else src;p=s.replace('.jpg','.png')
    if src[0]=='h' and not any(l.split()[0]==src[:-4] for l in open('bitti.txt')):print('bekliyor',src);continue
    if src[0]=='h':
        if k==1:sp.run(['python3','birlestir2.py',p,s],check=True)
        elif k in(3,4):sp.run(['python3','ekb.py',p,s],check=True,stderr=sp.DEVNULL)
        elif k==10:sp.run(['python3','b10f.py',p,s,{'h14.jpg':'A','h15.jpg':'B','h16.jpg':'C'}[src]],check=True,stderr=sp.DEVNULL)
        elif k in(5,6,9):
            d=cv2.imread(p).astype('f4');g=cv2.GaussianBlur(np.random.default_rng(4).normal(0,1,d.shape[:2]).astype('f4'),(0,0),.8);cv2.imwrite(s,np.uint8((d+(g/g.std()*1.6)[...,None]).clip(0,255)),[1,95])
    d=cv2.imread(s);m=max(d.shape[:2])
    if m>3000:d=cv2.resize(d,None,fx=3000/m,fy=3000/m,interpolation=cv2.INTER_AREA)
    cv2.imwrite(h,d,[1,94]);print(fn,d.shape,os.path.getsize(h)//1024,'KB')
