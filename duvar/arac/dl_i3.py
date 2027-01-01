# konsept 3 dokuları: defter sayfaları ve ekran
import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
import kagit as _k
_eski=_k.urunmaske
def _m(a,*q,**k):
    v=(255-a.min(2).astype(int))
    if np.median(v[:20])>0:return _eski(a,*q,**k)
    f=cv2.morphologyEx(np.uint8(v>5),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8));n,l,st,_=cv2.connectedComponentsWithStats(f);return np.uint8(nd.binary_fill_holes(l==1+st[1:,4].argmax()))
_k.urunmaske=_m
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
S='zaee-kapuson-nakisli-oversize-hoodie';W,H=5280,3750;z=Kagit(W,H,seed=741,pp=np.array([249,248,244],'f4')/255)
# çizgili sayfa
r=np.random.default_rng(4)
for y in range(150,H-60,118):
    for x in range(90,W-60,118):z.C[y-3:y+3,x-3:x+3]*=np.array([.72,.75,.80])
for x in(W//2-300,W//2+330):pass
a,m,L,R=hazir(S,105,2150,2,seed=3);m=np.uint8(nd.binary_fill_holes(m));a0=a;a=cv2.bilateralFilter(cv2.medianBlur(a,13),15,18,15);a=np.where(cv2.dilate(np.uint8(a0.max(2)>75),np.ones((9,9)))[...,None]>0,a0,a) if 0 else a;t=np.clip(a/255.,0,1).max(2)
ak=np.uint8(cv2.GaussianBlur(np.float32(a0.max(2)>75),(0,0),1.5)>.5)*m;L=np.where(m>0,ak,255).astype(np.uint8)
g=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype('f4');gg=np.clip((g/ max(1,np.percentile(g[(m>0)&(ak==0)],92)))**.8,0,1)*.52+.42;gg=np.where(ak>0,1,gg);gg=np.where(m>0,gg,1);t=np.uint8(np.dstack([gg]*3).clip(0,1)*255)
lo=np.log(g/255+.03);mf=(m*(1-cv2.dilate(ak,np.ones((9,9),np.uint8)))).astype('f4');wb=lambda x,s_:cv2.GaussianBlur(x*mf,(0,0),s_)/(cv2.GaussianBlur(mf,(0,0),s_)+1e-3)
dx=np.maximum(np.clip(-(wb(lo,3)-wb(lo,6))*9-.16,0,1),np.clip(-(wb(lo,7)-wb(lo,14))*5-.16,0,1))*cv2.erode(m,np.ones((15,15),np.uint8))
K=kalem(t,m,L,5,tone=.95);K=np.maximum(K,eg(np.float32(dx),17,140,2.5)*.85);h,w=K.shape;print(h,w)
# nakış çizgileri ince olsun: kendi kenarından
e=cv2.morphologyEx(ak*255,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)).astype('f4')/255;K=np.maximum(K,eg(np.clip(cv2.GaussianBlur(e,(0,0),1.1)*2,0,1),9,130,2.2)*.9)
x0=W//2+(W//2-w)//2+10;y0=(H-h)//2+60;z.koy(np.clip(K**.72*1.15,0,1),None,x0,y0)
z.yazi('kapüşon nakışı',W//2+300,190,220,rot=1.5,kal=700,koyu=1.);z.cizgi([(W//2+300,440),(W//2+800,430),(W//2+1330,415)],7,.95,tek=2);z.logo(lg,W-640,250,400)
z.yazi('düşük\nomuz',W-640,820,125,rot=3);z.cizgi([(W-560,1110),(W-640,1230),(W-900,1330)],6,.85,ok=True)
z.yazi('ZAEÉ nakışı',W//2+230,760,125,rot=-3);z.cizgi([(W//2+520,900),(W//2+640,1000),(W//2+840,1010)],6,.85,ok=True)
z.cizgi([(x0+330,y0+h+110),(x0+w//2,y0+h+128),(x0+w-330,y0+h+100)],6,.8,ok=True);z.cizgi([(x0+w-330,y0+h+100),(x0+w-300,y0+h+100),(x0+335,y0+h+112)],2,.01)
z.yazi('oversize kalıp',W//2+950,y0+h+165,140,rot=1)
# sol sayfa: renk ve notlar
z.yazi('renkler',330,240,190,rot=-1.5,kal=700)
for i,(c,n) in enumerate((((24, 24, 26), 'siyah'), ((190, 191, 194), 'gümüş gri'), ((240, 239, 236), 'beyaz'), ((226, 160, 178), 'pembe'))):z.boya(360,500+i*290,620,190,c,90+i);z.yazi(n,1100,505+i*290,150,rot=1)
z.yazi('yapılacak',330,1700,190,rot=1,kal=700)
for i,n in enumerate(('nakış yeri', 'dikiş sırası', 'kapüşon', 'etiket')):
    y=2020+i*236;z.cizgi([(370,y+30),(480,y+26)],6,.85);z.cizgi([(480,y+26),(484,y+136)],6,.85);z.cizgi([(484,y+136),(372,y+140)],6,.85);z.cizgi([(372,y+140),(370,y+30)],6,.85);z.yazi(n,570,y,150,rot=.5)
    if i<3:z.cizgi([(385,y+80),(430,y+126),(560,y-20)],10,.95)
a2,m2,L2,R2=hazir('zaee-kapuson-nakisli-oversize-hoodie',105,760,2,seed=6);m2=np.uint8(nd.binary_fill_holes(m2));ak2=np.uint8(a2.max(2)>95)*m2;K2=kalem(np.uint8(200+a2*.2),m2,np.where(m2>0,ak2,255).astype(np.uint8),8,tone=.4);z.koy(K2,None,1640,2360)
z.yazi('ilk eskiz',1780,3300,120,rot=2)
import kagit;kagit.GR=np.array([22,22,27],'f4')/255;z.K=np.clip(z.K*1.08,0,1);A,_=z.bas();Image.fromarray(A).save('tex/i3def.png');Image.fromarray(A).resize((1320,937),3).save('i3_1.jpg')
# ekran 2880x1864
im=Image.new('RGB',(2880,1864),(255,255,255));d=ImageDraw.Draw(im);f=lambda s,w=500:(lambda q:(q.set_variation_by_axes([w]),q)[1])(ImageFont.truetype('fonts/Jost.ttf',s))
b=Image.fromarray(al(S,5));b=b.crop((0,int(.10*b.height),b.width,int(.87*b.height)));k=1760/b.height;b=b.resize((int(b.width*k),1760),3);im.paste(b,(1200-b.width//2,96))
d.rectangle((0,0,2880,84),fill=(238,238,240));[d.ellipse((34+i*46,30,58+i*46,54),fill=c) for i,c in enumerate(((236,95,86),(245,190,60),(100,196,85)))]
d.text((1440,42),'kapüşon nakışlı hoodie',font=f(34),fill=(70,70,74),anchor='mm')
d.rounded_rectangle((34,330,124,1160),24,fill=(243,243,245))
for i in range(7):
    y=390+i*110;d.rounded_rectangle((60,y-20,98,y+18),8,outline=(90,90,96),width=4) if i%3==0 else d.ellipse((60,y-20,98,y+18),outline=(90,90,96),width=4) if i%3==1 else d.line((60,y+18,98,y-20),fill=(90,90,96),width=5)
l2=lg.resize((300,int(300*lg.height/lg.width)));im.paste((20,20,22),(2290,190),Image.eval(l2,lambda v:255-v))
for i,(c,n) in enumerate((((24, 24, 26), 'Siyah'), ((190, 191, 194), 'Gümüş gri'), ((240, 239, 236), 'Beyaz'), ((226, 160, 178), 'Pembe'))):d.ellipse((2300,560+i*170,2410,670+i*170),fill=c);d.text((2440,615+i*170),n,font=f(44),fill=(50,50,54),anchor='lm')
im.save('tex/i3ekran.png');im.resize((1320,854),3).save('i3_2.jpg')
