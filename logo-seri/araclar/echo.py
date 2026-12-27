# 02 ZAEECHO: harflerden yayılan kontur yankısı. kullanım: echo.py cikti.jpg
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
W,H=2000,3000;K=2;w,h=W*K,H*K;D=os.path.dirname(__file__)
F=ImageFont.truetype(D+'/../fontlar/climate-crisis.ttf',600)
b=F.getbbox('ZAEECHO');t=Image.new('L',(b[2]-b[0],b[3]-b[1]));ImageDraw.Draw(t).text((-b[0],-b[1]),'ZAEECHO',font=F,fill=255)
tw=int(w*.80);t=t.resize((tw,int(tw*.30)),Image.LANCZOS)
m=Image.new('L',(w,h));m.paste(t,((w-tw)//2,h//2-t.height//2));m=np.asarray(m)>127
d=edt(~m,sampling=(.62,1)).astype('f4')/K
y,x=np.mgrid[:h,:w].astype('f4');u=(x/w-.5)*2;v=(y/h-.5)*2
d=gf(d,2)+ (1-np.exp(-d/260))*26*np.sin(u*4.2+np.sign(v)*v*v*3)      # dışa doğru dalgalanma
p=np.clip(d,0,None);f=p/(17+p*.034);ph=f%1                            # çizgi aralığı uzaklaştıkça açılır
duty=np.clip(.56-.30*(p/900),.16,.56)
line=(ph>1-duty)&(d>4)
ink=m|line
a=np.asarray(Image.fromarray((ink*255).astype('u1')).resize((W,H),Image.LANCZOS)).astype('f4')[...,None]/255
wm=np.asarray(Image.fromarray((m*255).astype('u1')).resize((W,H),Image.LANCZOS)).astype('f4')[...,None]/255
bg=np.array([241,234,219.]);blue=np.array([28,40,214.]);red=np.array([255,72,28.])
o=bg*(1-a)+blue*a;o=o*(1-wm)+red*wm
o+=np.random.default_rng(2).normal(0,2.2,(H,W,1));Image.fromarray(o.clip(0,255).astype('u1')).save(sys.argv[1],quality=93)
