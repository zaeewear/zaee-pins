"""Günlük bere pini, büyük logolu düzen (2000x3000). python3 bere.py <foto.webp> <cikti.jpg> "<ad>" "<renk>" x,y,w x,y,w   (iki yakın çekim, fotoğraf pikseli, oran 4:3)"""
import sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import binary_fill_holes
import y
src,out,ad,renk,*yk=sys.argv[1:]; W,H=2000,3000; Z=y.Z; K=W/1080
im=Image.open(src).convert('RGB'); a=np.asarray(im).astype('f4')
f=(a.min(-1)<200).astype('u1'); l=cv2.connectedComponentsWithStats(f); f=l[1]==1+l[2][1:,4].argmax()
f=binary_fill_holes(cv2.morphologyEx(f.astype('u1'),cv2.MORPH_CLOSE,np.ones((9,9)))); f=cv2.erode(f.astype('u1'),np.ones((3,3)))
al=np.clip((cv2.GaussianBlur(f.astype('f4'),(0,0),1.)-.3)/.6,0,1); p=Image.fromarray(np.dstack([a,al*255]).astype('u1')); p=p.crop(Image.fromarray(f*255).getbbox())
yy,xx=np.mgrid[0:H,0:W].astype('f4'); u=xx/W; v=yy/H
L=222+13*np.exp(-(((u-.5)/.65)**2+((v-.42)/.42)**2))-9*(((u-.5)*2)**2*.5+((v-.5)*2)**2*.5)+np.random.default_rng(3).normal(0,.9,xx.shape).astype('f4')
B=Image.fromarray(np.clip(np.dstack([L+t for t in (3,1,-4)]),0,255).astype('u1')).convert('RGBA')
s=K/Z
def T(x,yv,t,f_,c,an): ImageDraw.Draw(B).text((x*K,yv*K),t,font=f_,fill=c,anchor=an)
y.logo(B,64*s,64*s,952*s)
w=round(800*K); q=p.resize((w,round(w*p.height/p.width)),Image.LANCZOS); X,Y=(W-w)//2,round(330*K)
for r,o,dy in((60,.30,46),(14,.25,10)):
    m=Image.new('L',(W,H),0); m.paste(q.getchannel('A').point(lambda t:int(t*o)),(X,Y+dy)); m=m.filter(ImageFilter.GaussianBlur(r)); B.paste(Image.new('RGBA',(W,H),(30,30,32,255)),(0,0),m)
B.alpha_composite(q,(X,Y)); print('bere alt',(Y+q.height)/K)
g=20; cw=(952-g)/2; ch=cw*3/4-30; cy=1535-62-ch
for i,t in enumerate(yk):
    x0,y0,ww=map(int,t.split(',')); c=im.crop((x0,y0,x0+ww,round(y0+ww*ch/cw))).resize((round(cw*K),round(ch*K)),Image.LANCZOS); B.paste(c,(round((64+i*(cw+g))*K),round(cy*K)))
print('yakin ust',cy)
T(64,1556,ad+', '+renk,y.F('i',30*s,100,600),y.INK,'ls'); T(1016,1556,y.SITE,y.F('i',27*s,100,400),y.SOFT,'rs')
B.convert('RGB').save(out,quality=93,subsampling=0)
