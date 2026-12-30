"""Sade bere karesi: gercek urun fotografi, temiz fon, tek urun. python3 sadebere.py kaynak cikti"""
import cv2,numpy as np,sys,txt
from PIL import Image,ImageDraw
I=np.asarray(Image.open(sys.argv[1]).convert('RGB'));m=(I.min(2)<236).astype('u1');_,lb,st,_=cv2.connectedComponentsWithStats(m);j=1+np.argmax(st[1:,4]);x,y,w,h=st[j][:4]
z=(lb==j).astype('u1');cn,_=cv2.findContours(z,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);z[:]=0;cv2.drawContours(z,cn,-1,1,-1);z=cv2.GaussianBlur(cv2.erode(z,np.ones((5,5))).astype('f4'),(0,0),1)
W,H,ww=2000,3000,1500;hh=int(h*ww/w);P=cv2.resize(I[y:y+h,x:x+w].astype('f4')/255,(ww,hh),interpolation=cv2.INTER_LANCZOS4);Z=cv2.resize(z[y:y+h,x:x+w],(ww,hh))
P=np.clip(P+.5*(P-cv2.GaussianBlur(P,(0,0),1.4)),0,1);yy,xx=np.mgrid[0:H,0:W].astype('f4')
C=np.array((236,232,227),'f4')/255*(1.03-.10*np.hypot((xx-900)/2000,(yy-1200)/3000))[...,None]
X,Y=(W-ww)//2,(H-hh)//2;A=np.zeros((H,W),'f4');A[Y:Y+hh,X:X+ww]=Z
for dy,b,o in((10,10,.22),(50,55,.24)): C=C*(1-o*cv2.GaussianBlur(np.roll(A,dy,0),(0,0),b))[...,None]
R=C.copy();R[Y:Y+hh,X:X+ww]=P;C=C*(1-A[...,None])+R*A[...,None];C+=np.random.default_rng(3).normal(0,.004,(H,W,1))
im=Image.fromarray((np.clip(C,0,1)*255).astype('u1'));f=txt.F('SemiBold',30)
for x_,t,a,tr in((80,'ZAEE','l',15),(1920,'zaeegiyim.com.tr','r',3)):
    q=Image.new('L',im.size,0);txt.line(ImageDraw.Draw(q),x_,116,t,f,tr,a);im.paste((38,36,34),(0,0),q)
im.save(sys.argv[2],quality=94,subsampling=0)
