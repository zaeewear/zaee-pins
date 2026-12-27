# krom logo -> 2000x3000 pin. kullanım: poster.py logo.png cikti.jpg
import sys,numpy as np
from PIL import Image,ImageFilter
W,H=2000,3000;L=Image.open(sys.argv[1]).convert('RGBA').resize((2020,2020),Image.LANCZOS)
cy=1500;y,x=np.mgrid[:H,:W].astype('f4');r=np.hypot(x-W/2,y-cy);R=.93/4*2020
halo=np.exp(-np.abs(r-R)/150)*.20+np.exp(-(r/900)**2)*.05
rng=np.random.default_rng(1);g=rng.normal(0,.010,(H,W))
bg=np.clip(np.stack([halo*.80,halo*.90,halo*1.05],-1)+.012+g[...,None],0,1)
im=Image.fromarray((bg*255).astype('u1')).convert('RGBA');im.alpha_composite(L.crop((10,0,2010,2020)),(0,cy-1010))
a=np.asarray(im.convert('RGB')).astype('f4')/255
b=np.asarray(Image.fromarray((np.clip(a-.80,0,1)*5*255).clip(0,255).astype('u1')).filter(ImageFilter.GaussianBlur(14))).astype('f4')/255
a=1-(1-a)*(1-b*.35)
def glint(cx,cy_,s,k):
    global a
    dx,dy=np.abs(x-cx),np.abs(y-cy_)
    v=np.exp(-dx/(s*.55))*np.exp(-(dy/(2.2+s*.012))**1.2)+np.exp(-dy/s)*np.exp(-(dx/(2.2+s*.012))**1.2)+.8*np.exp(-((dx**2+dy**2)/(s*.13)**2))
    a=1-(1-a)*(1-np.clip(v*k,0,1)[...,None])
an=np.radians(38);glint(W/2+R*np.sin(an)*.95,cy-R*np.cos(an)*.95,120,1.0)   # tutulmanın "elmas yüzük" anı
glint(405,1290,48,.8);glint(1655,1660,40,.7)
Image.fromarray((np.clip(a,0,1)*255).astype('u1')).save(sys.argv[2],quality=93)
