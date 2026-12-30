import sys;sys.path.insert(0,'.')
from kagit import *
S='hrs-sanatsal-sarmasik-premium-tisort';rng=np.random.default_rng(49)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3500,1850;z=Kagit(W,H,seed=491);w,h=1000,1270
for j,(i,cx,cy,g) in enumerate(((2,.485,.47,.92),(0,.49,.475,.83),(5,.50,.485,.86))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,H0-ch));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_AREA);px,py=130+j*1120,470;print(i,ch/H0)
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-14,py-10),(px+w+18,py-13)),((px+w+13,py-16),(px+w+11,py+h+15)),((px+w+16,py+h+12),(px-16,py+h+14)),((px-12,py+h+18),(px-14,py-18))):z.cizgi(P,4,.8,tek=2)
z.yazi('mermer',150,75,235,rot=2,kal=700,koyu=1);z.cizgi([(160,350),(480,338),(800,322)],6,.95,tek=2);z.logo(lg,2920,160,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k49.png');Image.fromarray(F_).save('tex/k49f.png')
# --- kazınacak yazı: harfler sık dizili
from PIL import ImageFont,ImageDraw
BW,BH=3000,1180;f=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',478);im=Image.new('L',(BW,BH),0);d=ImageDraw.Draw(im);t='HARDSTONE';sik=-20;ws=[d.textlength(c,font=f)+sik for c in t];x=(BW-sum(ws)+sik*-1)/2-10
for c,w_ in zip(t,ws):d.text((x,BH/2),c,font=f,fill=255,anchor='lm',stroke_width=11,stroke_fill=255);x+=w_
T=np.uint8(np.array(im)>127);D=cv2.distanceTransform(T,cv2.DIST_L2,5);print('en',D.max());np.save('tex/k49d.npy',D.astype('f4'));m=cv2.GaussianBlur(T.astype('f4'),(0,0),1.5);Image.fromarray(np.uint8(m*255)).save('tex/k49t.png')
O=Image.new('RGB',(2100,1500));O.paste(Image.fromarray(A).resize((1500,793)),(0,0));O.paste(im.resize((1500,590)),(0,810));O.save('t6.jpg')
