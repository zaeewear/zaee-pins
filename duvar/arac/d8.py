# konsept 8 dokuları
from kagit import *
from PIL import ImageFilter
Z='star-nakisli-premium-oversize-cropped-zipper';B='blade-star-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');lg=lg.crop(lg.point(lambda v:255*(v<128)).getbbox())
J=lambda s,w=500:(lambda q:(q.set_variation_by_axes([w]),q)[1])(ImageFont.truetype('fonts/Jost.ttf',s))
H=lambda s:(lambda q:(q.set_variation_by_axes([620]),q)[1])(ImageFont.truetype('fonts/Caveat.ttf',s))
from functools import lru_cache
@lru_cache(None)
def ur(s,i):
    a=al(s,i)[...,:3];d=np.abs(a.astype(int)-255).max(2)>14;d=cv2.morphologyEx(np.uint8(d),cv2.MORPH_OPEN,np.ones((5,5)));ys,xs=np.where(d);return Image.fromarray(a[max(0,ys.min()-6):ys.max()+6,max(0,xs.min()-6):xs.max()+6])
def koy(im,s,i,cx,y,w):
    q=ur(s,i);q=q.resize((w,round(q.height*w/q.width)),3);x=cx-w//2;r=im.crop((x,y,x+w,y+q.height));im.paste(ImageChops.multiply(r,q),(x,y));return q.height
from PIL import ImageChops
def logo(im,x,y,w,c=(20,20,22)):
    l=lg.resize((w,round(lg.height*w/lg.width)),3);im.paste(c,(x,y),Image.eval(l,lambda v:255-v))
def sayfa(w,h,bas,no):
    im=Image.new('RGB',(w,h),(253,253,253));d=ImageDraw.Draw(im);logo(im,90,84,230);d.text((w-90,122),no,font=J(38),fill=(60,60,64),anchor='rm');d.line((90,196,w-90,196),fill=(40,40,44),width=4);d.text((90,262),bas,font=J(62,600),fill=(24,24,26),anchor='lm');return im,d
IN=(38,40,58)
def el(im,t,x,y,s,rot=0):
    f=H(s);b=f.getbbox(t);q=Image.new('L',(b[2]+40,s*2),0);ImageDraw.Draw(q).text((20,s//3),t,font=f,fill=235);q=q.rotate(rot,3,expand=True);im.paste(IN,(x,y),q)
def ok(d,P):d.line(P,fill=IN,width=6,joint='curve')
# ön: takım föyü
im,d=sayfa(1500,2121,'STAR takım, pembe','kış 26/27')
koy(im,Z,7,560,330,760);koy(im,B,0,440,1160,470);koy(im,B,3,1040,1160,470)
el(im,'göğüste STAR',1010,400,92,-3);ok(d,[(1090,520),(960,590),(745,600)])
el(im,'çift yönlü fermuar',950,770,84,2);ok(d,[(960,880),(800,900),(590,880)])
el(im,'arkada tek cep',930,1900,84,2);el(im,'paça ipi ayarlı',210,1900,84,-2)
im.save('tex/n8a.png')
# arka: eşofman föyü
im,d=sayfa(1500,2121,'STAR eşofman altı','kış 26/27');koy(im,B,0,560,360,860);el(im,'bol paça',1080,620,96,-5);el(im,'yan cepli',1060,900,90,4);im.save('tex/n8b.png')
# yatay: renk planı
im,d=sayfa(2121,1500,'STAR kış, renkler','5 renk')
for k,(z,b,n) in enumerate(((7,0,'pembe'),(4,5,'gri'),(5,6,'lacivert'),(6,7,'bordo'),(0,4,'siyah'))):
    x=250+k*405;koy(im,Z,z,x,370,370);koy(im,B,b,x,690,270);d.text((x,1165),n,font=J(48),fill=(40,40,44),anchor='mm')
el(im,'önce pembe dikilecek',560,1235,110,2);d.ellipse((40,320,460,1240),outline=IN,width=7);im.save('tex/n8c.png')
# karakalem
w,h=1500,2121;z=Kagit(w,h,seed=88,pp=np.array([.985,.985,.98],'f4'));q=ur(Z,7);w2=1060;q=q.resize((w2,round(q.height*w2/q.width)),3);g=np.array(q)[...,1].astype('f4');hh=g.shape[0]
D=lambda s1,s2,k,t:np.clip((cv2.GaussianBlur(g,(0,0),s2)-cv2.GaussianBlur(g,(0,0),s1))*k-t,0,1)
K=np.maximum(D(1.6,4,.16,.22),D(3,8,.13,.25)*.8);K=K*(.75+.35*np.clip(gur(4,K.shape,2)*.5+.5,0,1));md=np.uint8(g<244);md=cv2.morphologyEx(md,cv2.MORPH_CLOSE,np.ones((25,25)));Y,X=np.mgrid[:hh,:w2];tar=np.clip(np.sin((X+Y*.55)/3.6)*.5+.35,0,1)*np.clip((225-cv2.GaussianBlur(g,(0,0),5))/90,0,.55)*cv2.erode(md,np.ones((9,9)));K=np.maximum(K,tar*.55)
G=np.array(q);br=np.uint8(G.min(2)>222)*cv2.erode(md,np.ones((61,61)));br[:, :w2//2]=0;ys,xs=np.where(br);print('yildiz',xs.min(),xs.max(),ys.min(),ys.max())
c=Image.fromarray(al(Z,0)[...,:3]).convert('L');W_,H_=c.size;c=c.crop((int(.55*W_),int(.35*H_),int(.72*W_),int(.46*H_))).point(lambda v:255 if v>110 else 0);c=c.crop(c.getbbox());sw=120;c=np.array(c.resize((sw,round(sw*c.height/c.width)),3).filter(ImageFilter.GaussianBlur(2)));cn,_=cv2.findContours(np.uint8(c>128),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
cx,cy=int(.678*w2),int(.357*hh);K=K.astype('f4').copy();x_,y_=cx-sw//2,cy-c.shape[0]//2;fz=np.zeros_like(K);fz[y_:y_+c.shape[0],x_:x_+sw]=cv2.dilate(np.uint8(c>128),np.ones((7,7)));K*=1-fz;K[y_-4:y_+c.shape[0]+4,x_-4:x_+sw+4]=np.where(K[y_-4:y_+c.shape[0]+4,x_-4:x_+sw+4]>.45,.18,K[y_-4:y_+c.shape[0]+4,x_-4:x_+sw+4]);cv2.drawContours(K,cn,-1,.9,4,cv2.LINE_AA,offset=(x_,y_))
z.koy(np.clip(K,0,1),None,220,470)
z.logo(lg,90,84,230);z.yazi('star zip hoodie',90,240,130,rot=1,kal=700);z.yazi('kısa, bol kesim',500,470+hh-190,110,rot=-2);z.yazi('yıldız burada',960,390,100,rot=-3);z.cizgi([(1150,510),(1130,640),(1010,760)],6,.9,ok=True)
for i,c in enumerate(((243,160,186),(196,197,199),(24,30,66),(92,20,34),(24,24,26))):z.boya(150+i*250,1740,170,150,c,70+i)
z.yazi('nakış hep beyaz',150,1940,110,rot=-1);A,_=z.bas();Image.fromarray(A).save('tex/n8d.png')
# kapak: beyaz yazılı pembe katalog
from PIL import ImageFilter
st=al(Z,0)[...,:3]
im=Image.new('RGB',(1500,2121),(243,170,192));d=ImageDraw.Draw(im);logo(im,470,300,560,(255,255,255));d.text((750,1850),'STAR',font=J(120,600),fill=(255,255,255),anchor='mm');d.text((750,1960),'kış 26/27',font=J(58),fill=(255,255,255),anchor='mm')
c=Image.fromarray(al(Z,0)[...,:3]).convert('L');W_,H_=c.size;c=c.crop((int(.55*W_),int(.35*H_),int(.72*W_),int(.46*H_)));c=c.point(lambda v:255 if v>110 else 0);bb=c.getbbox();c=c.crop(bb);c=c.resize((760,round(760*c.height/c.width)),3).filter(ImageFilter.GaussianBlur(9)).point(lambda v:max(0,min(255,(v-128)*8+128)));im.paste((255,255,255),(370,760),c);im.save('tex/n8e.png')
# fotoğraf baskısı: bere
im=Image.new('RGB',(1000,1400),(253,253,253));koy(im,Z,9,500,330,800);d=ImageDraw.Draw(im);logo(im,400,90,200);d.text((500,1240),'STAR bere, pembe',font=J(52),fill=(40,40,44),anchor='mm');im.save('tex/n8f.png')
# ekran
im=Image.new('RGB',(2880,1800),(46,46,50));d=ImageDraw.Draw(im);d.rectangle((0,0,2880,70),fill=(30,30,33));[d.ellipse((34+i*46,22,60+i*46,48),fill=c) for i,c in enumerate(((236,95,86),(245,190,60),(100,196,85)))]
d.text((1440,36),'star takım, pembe',font=J(34),fill=(200,200,204),anchor='mm');d.rectangle((0,70,96,1800),fill=(36,36,40))
for i in range(9):
    y=150+i*92;d.rounded_rectangle((32,y-18,64,y+14),6,outline=(170,170,176),width=4) if i%2 else d.ellipse((32,y-18,64,y+14),outline=(170,170,176),width=4)
d.rectangle((2400,70,2880,1800),fill=(36,36,40));d.text((2450,140),'Renkler',font=J(40),fill=(210,210,214),anchor='lm')
for i,(c,n) in enumerate((((244,168,192),'Pembe'),((200,201,203),'Gri'),((22,28,64),'Lacivert'),((90,20,34),'Bordo'),((22,22,24),'Siyah'))):d.rounded_rectangle((2450,200+i*110,2530,280+i*110),10,fill=c,outline=(110,110,116),width=2);d.text((2560,240+i*110),n,font=J(38),fill=(200,200,204),anchor='lm')
d.rectangle((250,170,2250,1700),fill=(255,255,255));koy(im,Z,7,860,420,1050);koy(im,B,0,1790,330,700);logo(im,310,230,260);im.save('tex/n8g.png')
O=Image.new('RGB',(2600,560),(120,120,120));x=0
for n in 'abcdefg':q=Image.open(f'tex/n8{n}.png').convert('RGB');q.thumbnail((620,540));O.paste(q,(x,0));x+=q.width+10
O.save('p2.jpg')
