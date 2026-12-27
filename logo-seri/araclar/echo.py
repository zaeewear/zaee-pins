# ZAEECHO v2: yazı ayrı bir renk değil; ses dalgası gibi akan ince çizgilerin kalınlaşmasıyla okunuyor.
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
W,H=2000,3000;K=2;w,h=W*K,H*K;D=os.path.dirname(os.path.abspath(__file__))
F=ImageFont.truetype(D+'/../fontlar/dela-gothic-one.ttf',900)
m=Image.new('L',(w,h))
def put(s,x0,x1,y0,y1):
    b=F.getbbox(s);t=Image.new('L',(b[2]-b[0],b[3]-b[1]));ImageDraw.Draw(t).text((-b[0],-b[1]),s,font=F,fill=255)
    m.paste(t.resize((int((x1-x0)*w),int((y1-y0)*h)),Image.LANCZOS),(int(x0*w),int(y0*h)))
put('ZAEE',.10,.90,.15,.485);put('CHO',.10,.90,.515,.85)
import cv2
yy,xx=np.mgrid[:h,:w].astype('f4')
def wave(X,Y):return 62*np.sin(X/W*6.6+Y/H*3.2)*np.sin(np.clip(Y/H,0,1)*3.14)**.7     # ses dalgası
sx=46*np.sin(yy/h*9.2+.4)*np.sin(yy/h*3.14)                                             # harfler yana salınır
M=cv2.remap(np.asarray(m),xx+sx*K,yy+wave(xx/K,yy/K)*K,cv2.INTER_LINEAR)>127
d=((edt(M)-edt(~M))/K).astype('f4');d=gf(d,5)
y,x=np.mgrid[:h,:w].astype('f4');X=x/K;Y=y/K
hgt=np.clip(d/58,0,1);hgt=hgt*hgt*(3-2*hgt)                     # harfler kabartma gibi yükselir
P=23.
ph=(Y-hgt*30+wave(X,Y))/P
tri=np.abs((ph%1)-.5)*2                                           # 0 = çizgi merkezi
th=.15+.60*np.clip((d+5)/12,0,1)
gy=np.abs(np.gradient(ph,axis=0))*K*P;
ink=tri<th
a=np.asarray(Image.fromarray((ink*255).astype('u1')).resize((W,H),Image.LANCZOS)).astype('f4')[...,None]/255
bg=np.array([232,228,218.]);c=np.array([22,20,24.])
o=bg*(1-a)+c*a;o+=np.random.default_rng(2).normal(0,2.,(H,W,1))
Image.fromarray(o.clip(0,255).astype('u1')).save(sys.argv[1],quality=93)
