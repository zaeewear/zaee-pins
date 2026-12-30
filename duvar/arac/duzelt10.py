import cv2,numpy as np
a=cv2.imread('v4/boya.jpg').astype('f4');b=a.copy()
for (cx,cy),(u,v) in zip([(590,1147),(1455,1140),(2320,1140),(505,2800),(1435,2800),(2390,2800)],[(185,243),(255,259),(240,257),(245,256),(252,256),(258,255)]):
    x,y=cx-125+u//2,cy-125+v//2;w,h=36,6
    m=np.zeros((60,120),'f4');m[30-h:30+h+1,60-w:60+w]=1;m=cv2.GaussianBlur(m,(0,0),1.5)[...,None]
    s=slice(y-30,y+30),slice(x-60,x+60);src=a[y-30-16:y+30-16,x-60:x+60];lo=cv2.GaussianBlur(a,(0,0),1) if 0 else src
    b[s]=b[s]*(1-m)+src*m
# etiket: yazıyı kenardan içeri al
X0,Y0=2040,220;c=a[Y0:Y0+180,X0:X0+420].copy();p=np.median(c[45:55,60:360].reshape(-1,3),0);y0,y1=58,126

from PIL import Image,ImageDraw,ImageFont
r=np.random.default_rng(1);yy=np.arange(66,126)
pt=c[52:66,376:397].copy();til=np.concatenate([pt,pt[::-1]]*3)[:60];wx=np.zeros(21,'f4');wx[4:20]=1;wx=cv2.GaussianBlur(wx[None],(0,0),1.2)[0][None,:,None];c[66:126,376:397]=c[66:126,376:397]*(1-wx)+til*wx
sh=np.zeros((180,420),'f4');sh[56:127,50:383]=1;sh=cv2.GaussianBlur(sh,(0,0),1.5)[...,None]
top_=c[44:54,50:383].mean(0).mean(0);bot=c[128:136,60:280].mean(0).mean(0);t=np.clip((np.arange(180)-50)/80,0,1)[:,None,None]
g=cv2.GaussianBlur(r.normal(0,1,(180,420)).astype('f4'),(0,0),1.1)[...,None]*4.5
pap=top_*(1-t)+bot*t+g;c=c*(1-sh)+pap*sh
im=Image.new('L',(1680,720),0);f=ImageFont.truetype('fonts/Caveat.ttf',300);f.set_variation_by_axes([600]);d=ImageDraw.Draw(im);d.text((240,360),'buz mavisi',font=f,fill=255,anchor='lm');print(d.textbbox((240,360),'buz mavisi',font=f,anchor='lm'))
im=im.rotate(-1.2,Image.BICUBIC,center=(240,360));k=np.asarray(im.resize((420,180),Image.LANCZOS)).astype('f4')/255;k*=np.clip(.86+cv2.GaussianBlur(r.normal(0,1,k.shape).astype('f4'),(0,0),1.2)*.45,0,1)
k=k[...,None];c=c*(1-k)+np.array([84,76,74],'f4')*k;b[Y0:Y0+180,X0:X0+420]=c
b=np.uint8(b.clip(0,255));cv2.imwrite('v4/boya2.jpg',b,[1,95])
W=np.zeros((800,1500,3),'u1')
for i,(x,y) in enumerate([(590,1147),(1455,1140),(2320,1140),(505,2800),(1435,2800),(2390,2800)]):W[i//3*250:i//3*250+250,i%3*250:i%3*250+250]=b[y-125:y+125,x-125:x+125]
W[0:300,770:1470]=cv2.resize(b[220:400,2040:2460],(700,300));cv2.imwrite('t5.jpg',W)
