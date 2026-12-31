# konsept 4 dokuları: A4 çıktılar, tablet ekranı, monitör
import sys;sys.path.insert(0,'.')
from kagit import *
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
Z='star-nakisli-premium-oversize-cropped-zipper';import kagit;kagit.GR=np.array([20,20,24],'f4')/255
P='blade-star-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti';T='star-nakisli-oversize-tisort';FN='CaveatBrush.ttf'
W,H=3508,2480
def yeni(w,h,s):return Kagit(w,h,seed=s,pp=np.array([250,250,249],'f4')/255)
def urun(z,s,i,w,cx,y):
    a,m,L,R=hazir(s,i,w,2,seed=1,**(dict(golge=8) if (s,i)==(Z,4) else {}));h=m.shape[0];x=int(cx-w/2);f=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)).astype('f4'),(0,0),.9);q=z.F[y:y+h,x:x+w];al_=f[...,None];q[...,:3]=q[...,:3]*(1-al_)+a/255.*al_;q[...,3]=np.maximum(q[...,3],f);return h
def yaz(z,t,x,y,b=130,r=0,**k):z.yazi(t,x,y,b,font=FN,rot=r,koyu=1.,kal=0,**k)
def ok(z,P,iki=False):
    z.cizgi(P,11,1.,ok=True)
    if iki:z.cizgi(P[::-1],11,1.,ok=True)
def kay(z,n):A,_=z.bas();Image.fromarray(A).save(f'tex/{n}.png');return A
O=[]
def kombin(z,zi,pi,cx,y,w):
    h=urun(z,Z,zi,w,cx,y);return urun(z,P,pi,int(w*.70),cx,y+int(h*.93))+int(h*.93)
# 1: siyah kombin ön + arka
z=yeni(W,H,1);kombin(z,0,4,1330,420,830);h=urun(z,Z,2,830,2280,420)
urun(z,'dragon-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti',3,581,2280,420+int(h*.93))
yaz(z,'STAR KIŞ',150,110,270,2);z.cizgi([(150,400),(560,392),(930,384)],14,1.,tek=2);z.logo(lg,2960,150,400,1.)
yaz(z,'göğüste\nnakış',200,640,140);ok(z,[(640,700),(1000,560),(1390,690)]);yaz(z,'arkası\nsade',2860,640,140,1);ok(z,[(2840,740),(2700,740),(2640,800)])
yaz(z,'bol paça',210,1700,150,-2);ok(z,[(640,1770),(800,1800),(1000,1790)]);yaz(z,'paça ipi\nayarlı',2830,1880,140);ok(z,[(2810,2000),(2720,2060),(2600,2080)]);O.append(kay(z,'n4a'))
# 2: üç renk
z=yeni(W,H,2)
for j,(a_,b__,n) in enumerate(((4,5,'gri'),(5,6,'lacivert'),(6,7,'bordo'))):
    cx=640+j*1100;kombin(z,a_,b__,cx,470,820);yaz(z,str(j+1),cx-25,170,170);u=np.linspace(0,2*math.pi+.4,50);
    for a,b in zip(u[:-1],u[1:]):z.cizgi([(cx+10+112*math.cos(a),265+112*math.sin(a)),(cx+10+112*math.cos(b),265+112*math.sin(b))],9,1.)
    yaz(z,n,cx+300,1960,140,-3)
O.append(kay(z,'n4b'))
# 3: göğüs deseni
z=yeni(H,W,3);a=al('starfang-premium-oversize-hoodie',0);c=a[560:790,300:775];g=cv2.cvtColor(c,cv2.COLOR_RGB2GRAY);g=cv2.resize(g,(1900,int(1900*g.shape[0]/g.shape[1])),interpolation=cv2.INTER_CUBIC);q=np.clip((cv2.GaussianBlur(g.astype('f4'),(0,0),5)-118)/14,0,1);h,w=q.shape
z.K[900:900+h,290:290+w]=np.maximum(z.K[900:900+h,290:290+w],q*.86*(1+gur(3,q.shape,1.)*.03));ok(z,[(330,780),(1240,770),(2150,780)],True);yaz(z,'göğüs boyu',960,590,140)
yaz(z,'starfang',170,150,260,2);z.cizgi([(170,430),(560,420),(900,414)],14,1.,tek=2);z.logo(lg,1930,190,390,1.)
a,m,L,R=hazir('starfang-premium-oversize-hoodie',0,900,2) if 0 else (None,)*4
for i,t in enumerate(('kumaştan aplike','kenarı dikişli','kolda alev','siyah üstüne kırık beyaz')):cv2.circle(z.K,(230,2210+i*230),17,1.,-1,cv2.LINE_AA);yaz(z,t,300,2125+i*230,160,0)
O.append(kay(z,'n4c'))
# 4: tişört
z=yeni(H,W,4);z.C[760:2300,360:2120]=1
t=Image.fromarray(al(T,5)).resize((1760,1760),3);q=np.array(t).astype('f4')/255;q=np.minimum(1,q/q[:20].mean());s_=cv2.GaussianBlur(q,(0,0),1);s3=cv2.GaussianBlur(q,(0,0),7);kd=(q.min(2,keepdims=True)>.84);s_=np.where(kd,s3,s_);z.C[640:2400,360:2120]*=np.clip(1-(1-s_)*1.7,0,1)
yaz(z,'star tişört',170,150,250,-1);z.cizgi([(170,430),(600,424),(1040,410)],14,1.,tek=2);yaz(z,'tek renk nakış',1330,560,140,2);ok(z,[(1700,730),(1740,860),(1640,1010)])
yaz(z,'kırık beyaz,\nsiyah nakış',330,2560,200,-2);O.append(kay(z,'n4d'))
# 5: etiket
z=yeni(H,W,5);yaz(z,'karton etiket',170,150,240,1);z.cizgi([(170,420),(620,412),(1160,404)],14,1.,tek=2)
for x,ko,n in((330,1,'ön'),(1350,0,'arka')):
    z.K[760:2160,x:x+800]=.90 if ko else 0;c=.0 if ko else .9
    if not ko:cv2.rectangle(z.K,(x,760),(x+800,2160),.8,5)
    cv2.circle(z.K,(x+400,850),30,0 if ko else .8,-1 if ko else 5,cv2.LINE_AA);w=520;l=1-np.array(lg.resize((w,int(lg.height*w/lg.width)),Image.LANCZOS)).astype('f4')/255;h=l.shape[0];yy=1400 if ko else 1120
    if ko:z.K[yy:yy+h,x+140:x+140+w]*=(1-l)
    else:
        z.K[yy:yy+h,x+140:x+140+w]=np.maximum(z.K[yy:yy+h,x+140:x+140+w],l*.9);im=Image.new('L',(800,900),0);d=ImageDraw.Draw(im);fo=ImageFont.truetype('fonts/Jost.ttf',46);fo.set_variation_by_axes([500])
        for i,t in enumerate(('STAR','Oversize','Beden  M','zaeegiyim.com.tr')):d.text((400,120+i*110),t,font=fo,fill=230,anchor='mm')
        z.K[1260:2160,x:x+800]=np.maximum(z.K[1260:2160,x:x+800],np.array(im)/255.)
    yaz(z,n,x+320,560,150)
ok(z,[(700,2230),(1240,2560),(1720,2230)],True);yaz(z,'kalın karton, mat siyah',330,2660,180,-1);yaz(z,'siyah ip',330,2900,180,0);O.append(kay(z,'n4e'))
# tablet
f=lambda s,w=500:(lambda q:(q.set_variation_by_axes([w]),q)[1])(ImageFont.truetype('fonts/Jost.ttf',s))
tw,th=2620,1848;im=Image.new('RGB',(tw,th),(255,255,255));d=ImageDraw.Draw(im);d.rectangle((0,0,tw,96),fill=(24,24,28));d.text((60,48),'STAR eşofman, beden tablosu',font=f(40),fill=(240,240,240),anchor='lm');d.rounded_rectangle((tw-260,22,tw-50,74),26,fill=(70,100,235));d.text((tw-155,48),'Paylaş',font=f(32),fill='white',anchor='mm')
b=Image.fromarray(al(P,4));k=1560/b.height;b=b.resize((int(b.width*k),1560),3);im.paste(b,(20,190));t=Image.fromarray(al(P,2));t=t.crop((0,int(.10*t.height),t.width,int(.98*t.height)));k=1480/t.width;t=t.resize((1480,int(t.height*k)),3);im.paste(t,(1110,150));im.save('tex/n4t.png')
# monitör: STAR işareti
a=al('kislik-star-nakisli-ayarlanabilir-paca-baggy-esofman-alti',2);M=cv2.getRotationMatrix2D((1472,983),27,1);c=cv2.warpAffine(a,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_CUBIC)[983-150:983+150,1472-150:1472+150].min(2);c=cv2.resize(c,(2400,2400),interpolation=cv2.INTER_CUBIC);c=np.uint8(cv2.GaussianBlur(c.astype('f4'),(0,0),9)>112)*255;C_,_=cv2.findContours(c,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);m_=Image.new('RGB',(7680,4320),(16,17,22));d=ImageDraw.Draw(m_)
for q in C_:
    if cv2.contourArea(q)<9000:continue
    p=cv2.approxPolyDP(q,16,True)[:,0].astype('f8');d.polygon([(int(3400+(x-1200)*1.25),int(3050+(y-1200)*1.25)) for x,y in p],fill=(236,236,238))
m_.resize((3840,2160),Image.LANCZOS).save('tex/n4m.png')
G=Image.new('RGB',(2000,1500),(90,90,90));x=0
for i,A in enumerate(O):q=Image.fromarray(A);q.thumbnail((660,660));G.paste(q,((i%3)*668,i//3*560 if i<3 else 660*0+480))
q=Image.open('tex/n4t.png');q.thumbnail((660,600));G.paste(q,(1336,480));q=Image.open('tex/n4m.png');q.thumbnail((500,400));G.paste(q,(1336,980));G.save('t7.jpg')
