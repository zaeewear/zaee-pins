import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.interpolate import PchipInterpolator
N='/tmp/claude-0/s/897023815289/scratchpad/n/'
def load(n,k):
    im=np.asarray(Image.open(N+n+'.png')).copy(); a=im[...,3]
    c=cv2.morphologyEx(a,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))
    inner=cv2.erode((c>200).astype('u1'),np.ones((5,5)))
    a=np.where(inner>0,np.maximum(a,c),a)
    a=np.clip((a.astype(float)-40)/(215-40),0,1)
    # kenar açık fon sızıntısını al
    return im[...,:3].astype(float),a
def poly(shape,pts):
    m=Image.new('L',(shape[1],shape[0]),0); ImageDraw.Draw(m).polygon([tuple(p) for p in pts],fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(1.3)),float)/255
def T(pts,x0,y0,oy,k): return [(x0+x/k,y0+(y-oy)/k) for x,y in pts]
def smooth(p):
    x=[q[0] for q in p]; f=PchipInterpolator(x,[q[1] for q in p]); xs=np.linspace(x[0],x[-1],200); return list(zip(xs,f(xs)))
def garment(n,neck,hem,sag):
    rgb,a=load(n,31); H,W=a.shape
    nk=[(x,y+(5 if sag else 2)) for x,y in smooth(neck)]
    m=poly((H,W),[(0,H),(0,nk[0][1]-2)]+nk+[(W,nk[-1][1]-2),(W,H)])
    m=m*poly((H,W),[(0,0),(0,hem[0][1])]+hem+[(W,hem[-1][1]),(W,0)])
    g=rgb.mean(-1,keepdims=True); rgb=rgb*.25+g*.75
    al=a*m
    if sag:  # iç ense bandı: gerçek yakanın kendi dokusundan koyu iç yüz
        x0,y0=nk[0]; x1,y1=nk[-1]; xs=np.linspace(x0,x1,200); t=(xs-x0)/(x1-x0)
        top=(1-t)*y0+t*y1+sag*4*t*(1-t)
        ab=np.clip(1-al,0,1)
        b=poly((H,W),list(zip(xs,top))+[(x,y+7) for x,y in nk[::-1]])
        yy=np.arange(H)[:,None]; topf=np.interp(np.arange(W),xs,top)[None]
        d=np.clip((yy-topf)/42,0,1); col=np.where(d<1,31-6*d,19)-9*np.clip((yy-topf-42)/60,0,1)*0
        o=al+b*(1-al); C=np.repeat(col[...,None],3,2); rgb=(rgb*al[...,None]+C*(b*(1-al))[...,None])/np.maximum(o,1e-3)[...,None]; al=o
    out=np.dstack([np.clip(rgb,0,255),al*255]).astype('u1'); im=Image.fromarray(out); return im.crop(Image.fromarray((al>.3).astype('u1')*255).getbbox())
on=garment('on',T([(325,165),(345,215),(390,265),(460,315),(560,352),(660,371),(760,373),(880,357),(980,335),(1080,297),(1150,258),(1200,215),(1222,172)],740,680,0,2.679),
 T([(10,884),(20,885),(75,907),(150,916),(225,914),(293,901),(299,850),(296,740),(300,713),(340,712),(410,720),(470,731),(550,740),(650,728),(740,720),(800,718),(850,706),(920,701),(975,706),(1010,733),(1060,746),(1125,749),(1144,735),(1138,770),(1130,850),(1137,866),(1200,888),(1280,900),(1360,896),(1450,882)],340,2250,599,1.136),22)
ar=garment('arka',T([(205,1360),(265,1367),(320,1389),(400,1416),(500,1434),(620,1438),(740,1430),(880,1414),(980,1395),(1060,1378),(1135,1366)],540,480,1063,3.409),
 T([(95,1784),(125,1786),(170,1787),(210,1767),(235,1744),(268,1737),(310,1770),(360,1803),(430,1838),(520,1860),(600,1866),(720,1864),(830,1860),(920,1850),(1000,1836),(1080,1818),(1150,1791),(1220,1743),(1280,1688),(1296,1678),(1310,1760),(1318,1785),(1370,1799),(1415,1790)],260,1680,1618,1.531),0)
rgb,a=load('tam',1)
from scipy.ndimage import binary_fill_holes,binary_closing
b=a>.3; H0=a.shape[0]
f=binary_fill_holes(binary_closing(b,np.ones((3,3)),iterations=5)); f[int(H0*.42):int(H0*.90)]=b[int(H0*.42):int(H0*.90)]
f=cv2.erode(f.astype('u1'),np.ones((5,5))); a=np.maximum(a,cv2.GaussianBlur(f.astype(float),(0,0),1.2)*(f>0))
tam=Image.fromarray(np.dstack([rgb,a*255]).astype('u1')); tam=tam.crop(Image.fromarray((a>.3).astype('u1')*255).getbbox())
Z=1.5; W,H=1620,2880
yy,xx=np.mgrid[0:H,0:W].astype(float); u=xx/W; v=yy/H
hor=.775; e=1/(1+np.exp(-(v-hor)/.012))
wall=232+10*np.exp(-(((u-.45)/.6)**2+((v-.38)/.4)**2))-10*v; fl=221+10*np.clip((v-hor)/.22,0,1)
L=wall*(1-e)+fl*e; L+=np.random.default_rng(3).normal(0,1.1,L.shape)
bg=Image.fromarray(np.clip(np.dstack([L+1,L,L-3]),0,255).astype('u1')).convert('RGBA')
def put(im,x,y,h=None,w=None,sh=True):
    s=(h*Z/im.height) if h else (w*Z/im.width); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS); X,Y=round(x*Z),round(y*Z)
    if sh:
        for r,o,dx,dy in((34,.20,16,30),(8,.20,4,7)):
            m=Image.new('L',(W,H),0); m.paste(im.getchannel('A').point(lambda q:int(q*o)),(X+dx,Y+dy)); m=m.filter(ImageFilter.GaussianBlur(r)); bg.paste(Image.new('RGBA',(W,H),(40,38,36,255)),(0,0),m)
    bg.alpha_composite(im,(X,Y)); print(im.size,X/Z,Y/Z,(X+im.width)/Z,(Y+im.height)/Z)
top,bot=235,1560
put(on,50,top,w=470); put(ar,50,bot-632-20,h=652) if False else put(ar,50,925,w=470)
mh=1345; mw=mh*tam.width/tam.height; mx=1080-55-mw; my=1610-mh
m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
for bx,r,o in(((mx-20,1580,mx+mw+20,1622),24,75),((mx+28,1590,mx+mw*.275,1609),6,170),((mx+mw*.50,1591,mx+mw*.70,1611),6,170)):
    q=Image.new('L',(W,H),0); ImageDraw.Draw(q).ellipse([b*Z for b in bx],fill=o); m=Image.fromarray(np.maximum(np.asarray(m),np.asarray(q.filter(ImageFilter.GaussianBlur(r)))))
bg.paste(Image.new('RGBA',(W,H),(38,36,34,255)),(0,0),m); put(tam,mx,my,h=mh,sh=False)
bg.convert('RGB').save(N+'numune.png'); bg.convert('RGB').resize((1080,1920),3).save(N+'numune_k.jpg',quality=95)

q=Image.open(N+'numune.png'); c=Image.new('RGB',(1500,1500))
for i,b in enumerate([(300,320,600,470),(880,2050,1480,2450),(1080,1450,1280,2250),(880,800,1560,1400)]):
    t=q.crop(b); t.thumbnail((750,750)); t=t.resize((int(t.width*min(750/t.width,750/t.height)),int(t.height*min(750/t.width,750/t.height)))); c.paste(t,(i%2*750,i//2*750))
c.save(N+'z.png')
