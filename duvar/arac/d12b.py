import yama5
from ins import *
I=np.array(Image.open('px2/o5186355.jpg').convert('RGB'))[::-1,::-1].astype('f4')/255;H_,W_=I.shape[:2]
T=lambda P:[(W_-1-(820+2*x),H_-1-(1640+2*y)) for x,y in P] # c2 koordinatından dönük kareye
yok=np.zeros((H_,W_),np.float32);S=[k for k in J if k.startswith('cherie-coffee')][0]
# defter: el ve kalem dışında kalan boş sayfa
pg=np.zeros((H_,W_),np.uint8);cv2.fillPoly(pg,[np.int32(T([(212,262),(440,335),(446,440),(330,560),(268,566),(272,590),(318,640),(338,735),(430,775),(486,770),(510,720),(545,560),(560,378),(688,412),(672,560),(668,660),(672,700),(612,866),(590,866),(66,668),(70,640)]))],1)
r=I[...,0]-I[...,2];el=np.zeros((H_,W_),np.uint8);cv2.fillPoly(el,[np.int32(T([(440,300),(570,350),(560,560),(530,720),(500,785),(420,790),(325,740),(300,640),(320,550),(430,440)]))],1)
ten=np.uint8(bl(r,2)>.06)&el;ten=cv2.morphologyEx(ten,cv2.MORPH_CLOSE,np.ones((41,41)));ka=np.zeros((H_,W_),np.uint8);cv2.fillPoly(ka,[np.int32(T([(262,565),(290,562),(492,762),(480,775),(262,590)]))],1)
h=cv2.dilate(np.maximum(ten,ka),np.ones((9,9)))
A=np.ones((1400,1000,3),'f4');c=cizim(S,106,390,.40,renk=True,sd=4);print(c.shape);yap(A,c,575,610);yaz_(A,'sırt baskısı',640,1150,74);logo_(A,720,95,200);yaz_(A,'Chérie',690,475,100)
Q=T([(676,874-0),(52,668),(206,248),(696,404)]);Q=[Q[0],Q[1],Q[2],Q[3]]
I=sayfa_(I,T([(212,262),(436,334),(446,440),(330,548),(262,545),(300,640),(322,740),(66,672)]),Q,A,h,p=70)
# ekran: ürün fotoğrafı
a=al(S,5)[...,:3];H,W=a.shape[:2];sw,sh=1600,1000;E=Image.new('RGB',(sw,sh),(246,246,246));d=ImageDraw.Draw(E);k=880/W;q=Image.fromarray(a).resize((880,int(H*k)),3);E.paste(q.crop((0,40,880,1040)),(720,0));f=ImageFont.truetype('fonts/Jost.ttf',58);f.set_variation_by_axes([500]);d.text((90,300),'Chérie Coffee Club',font=f,fill=(30,30,34));f2=ImageFont.truetype('fonts/Jost.ttf',42);d.text((90,390),'Oversize tişört',font=f2,fill=(80,80,86))
E=np.array(E).astype('f4')/255;qs=[(x*4,y*4) for x,y in((335,321),(700,204),(737,346),(417,446))]
M=cv2.getPerspectiveTransform(np.float32([(0,0),(sw,0),(sw,sh),(0,sh)]),np.float32(qs));P_=cv2.warpPerspective(bl(E,.6),M,(W_,H_),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);m=np.zeros((H_,W_),np.uint8);cv2.fillPoly(m,[np.int32(qs)],1);m=bl(np.float32(m),1.6)[...,None]
n=bl(np.random.default_rng(3).normal(0,1,(H_,W_)).astype('f4'),.8);n/=n.std();yy,xx=np.mgrid[:H_,:W_].astype('f4');g=(.90-.05*((xx-1340)/1600)+.03*((yy-1300)/900))[...,None]
I=I*(1-m)+(np.clip(P_*g+.02+n[...,None]*.007,0,1)*np.array([.985,1.,1.01],'f4'))*m
# tuşlardaki ikinci alfabe silinir
K4=np.float32([(428*4,486*4),(764*4,378*4),(800*4,508*4),(470*4,612*4)]);KW,KH=1500,600;MK=cv2.getPerspectiveTransform(K4,np.float32([(0,0),(KW,0),(KW,KH),(0,KH)]));R=cv2.warpPerspective(np.float32(I),MK,(KW,KH),flags=cv2.INTER_CUBIC);Image.fromarray(np.uint8(R.clip(0,1)*255)).save('tus.png')
o=Image.fromarray(np.uint8(I.clip(0,1)*255+.5));o.resize((1560,1040),3).save('p3.jpg');o.crop((1200,600,5400,2100)).resize((1560,557),3).save('p4.jpg');np.save('d12b_I.npy',I.astype('f2'))

q=o.crop((2060,0,5388,4160)).resize((2400,3000),3);q.save('d12b.png');q.resize((960,1200),3).save('p1.jpg');q.crop((0,300,2400,1500)).resize((1200,600),3).save('p2.jpg')
