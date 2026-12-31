from ins import *
I=np.array(Image.open('px2/o4219150.jpg').convert('RGB')).astype('f4')/255;H_,W_=I.shape[:2]
q=[(1213,1275),(2253,1747),(1573,3208),(360,2540)]
P=np.zeros((H_,W_),np.uint8);cv2.fillPoly(P,[np.int32([(1213,1275),(2253,1755),(1880,2560),(1560,3180),(362,2540)])],1)
b=np.zeros((H_,W_),np.uint8)
for p in([(1060,1500),(1440,1650),(1300,1840),(1000,1700)],[(960,1710),(1270,1850),(1140,2080),(850,1950)],[(800,2020),(1090,2130),(960,2350),(660,2220)],[(620,2280),(870,2380),(750,2590),(490,2470)]):cv2.fillPoly(b,[np.int32(p)],1)
b=b&P;s=I.max(2)-I.min(2);r=I[...,0]-I[...,2]
el=np.zeros((H_,W_),np.uint8);cv2.fillPoly(el,[np.int32([(1150,1200),(2400,1200),(2400,1900),(1800,1575),(1480,1570),(1445,1620),(1390,1600),(1370,1580),(1260,1560),(1210,1600),(1160,1625),(1135,1605),(1190,1540),(1250,1480),(1215,1380)])],1)
el=el&np.uint8((bl(r,1.5)>.015)|(I.max(2)<.72));el=cv2.morphologyEx(el,cv2.MORPH_CLOSE,np.ones((25,25)));cv2.fillPoly(el,[np.int32([(1134,1612),(1150,1580),(1190,1530),(1255,1478),(1330,1530),(1215,1582),(1170,1612)])],1)
el2=np.zeros((H_,W_),np.uint8);cv2.fillPoly(el2,[np.int32([(1230,3300),(1230,2690),(1330,2640),(1370,2540),(1470,2540),(1490,2470),(1620,2470),(1700,2600),(1740,2400),(1830,2380),(1880,2420),(1880,3300)])],1)
h=np.maximum(cv2.dilate(el,np.ones((3,3))),el2)
C=temiz(I,(P>0)&(h==0),win=21);w=bl(np.float32(b),9)[...,None]*(1-bl(np.float32(cv2.dilate(el,np.ones((5,5)))),1.5)[...,None]);J=I*(1-w)+C*w
A=np.ones((1600,1200,3),'f4');yap(A,cizim('on-siparis-london-tasli-oversize-hoodie',2,690,.40,renk=True,e=60),70,235)
yaz_(A,'London hoodie',60,1040,110);yaz_(A,'kırmızı, beyaz\ntaş işleme',60,1175,84);logo_(A,60,1390,230)
M=cv2.getPerspectiveTransform(np.float32([(0,0),(1200,0),(1200,1600),(0,1600)]),np.float32(q));A=cv2.warpPerspective(A,M,(W_,H_),flags=cv2.INTER_CUBIC,borderValue=(1,1,1));A=bl(A,1.0)
a=(bl(np.float32(P),1.)*(1-bl(np.float32(h),1.3)))[...,None];J=J*(1-a)+J*A.clip(0,1)*a
o=Image.fromarray(np.uint8(J[600:3600].clip(0,1)*255+.5));o.save('d11a.png');o.resize((960,1200),3).save('p1.jpg');o.crop((500,700,1500,1700)).save('p2.jpg')
