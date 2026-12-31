from ins import *
I=np.array(Image.open('px2/o10474229.jpg').convert('RGB')).astype('f4')/255;S=.9283;T=lambda P:[(1432.4+x*S,601.3+y*S) for x,y in P]
hsv=cv2.cvtColor(np.uint8(bl(I,1.2)*255),cv2.COLOR_RGB2HSV);bol=np.zeros(I.shape[:2],np.uint8)
for p_ in([(100,-20),(238,95),(340,190),(396,238),(434,276),(441,318),(429,380),(416,430),(394,468),(334,489),(266,480),(225,440),(150,360),(100,260)],[(330,920),(385,700),(447,712),(452,850),(610,756),(640,753),(652,775),(690,785),(713,795),(708,845),(715,865),(712,905),(340,990)]):cv2.fillPoly(bol,[np.int32(T(p_))],1)
ten=np.uint8((hsv[...,1]>.40*255)&(hsv[...,0]<15)&(bol>0));ten=cv2.morphologyEx(ten,cv2.MORPH_OPEN,np.ones((5,5)));n,l,st,_=cv2.connectedComponentsWithStats(ten);ten=np.uint8(np.isin(l,1+np.where(st[1:,4]>3000)[0]));ten=cv2.morphologyEx(ten,cv2.MORPH_CLOSE,np.ones((15,15)));ten=cv2.dilate(ten,np.ones((3,3)))
kal=np.zeros(ten.shape,np.uint8);cv2.fillPoly(kal,[np.int32(T([(350,155),(395,160),(392,190),(330,385),(268,482),(250,476),(290,360),(300,330)]))],1);H1=np.maximum(ten,kal).astype('f4')
# üst sayfa: 2M zip ön ve arka
A=np.ones((1000,1480,3),'f4');yap(A,cizim('2m-motive-tasli-oversize-zip-hoodie',0,520,.36),150,300);yap(A,cizim('2m-motive-tasli-oversize-zip-hoodie',2,520,.42),800,300);yaz_(A,'2M zip',150,70,150);logo_(A,1050,110,280);yaz_(A,'ön',380,850,92);yaz_(A,'arka',960,850,92)
P2=[(698,166),(1143,287),(1012,953),(716,880),(712,800),(650,752),(600,775),(668,470),(722,205)]
P2=[(722,176),(1143,287),(1012,953),(712,884),(585,848),(590,775)]
# sol sayfa: ZAEE yazısı, bir kısmı mürekkepli
B=np.ones((1000,1480,3),'f4');w=1000;L=lg.resize((w,int(w*1.05*lg.height/lg.width*.85)),3);a=bl(1-np.array(L).astype('f4')/255,2.6)>.5;a=np.uint8(a);X=np.zeros((1000,1480),'f4');y0=125;x0=150
kn=bl(cv2.morphologyEx(a,cv2.MORPH_GRADIENT,np.ones((3,3))).astype('f4'),1.2);ince=bl(cv2.morphologyEx(a,cv2.MORPH_GRADIENT,np.ones((4,4))).astype('f4'),1.)*.55;r=np.clip((np.arange(w)-w*.45)/30,0,1)[None];X[y0:y0+a.shape[0],x0:x0+w]=(ince*(1-r)+kn*r);B*=(1-X*.88)[...,None]
Y=np.zeros((1000,1480),'f4');[cv2.line(Y,(140,y),(1400,y+4),.30,3,cv2.LINE_AA) for y in(y0+a.shape[0]+14,)];B*=(1-Y)[...,None];yaz_(B,'gümüş fermuar',930,470,92);yaz_(B,'bol kol',930,590,92);yaz_(B,'yıldız sırtta',930,710,92)
I=sayfa_(I,T(P2),T([(1145,285),(1010,955),(560,832),(695,165)]),A,H1)
P1=[(238,55),(668,170),(636,235),(485,770),(498,812),(440,798),(40,688)];P1=[(240,56),(648,161),(484,770),(500,823),(37,696)]
I=sayfa_(I,T(P1),T([(678,165),(500,822),(38,690),(238,52)]),B,H1)
Image.fromarray(np.uint8(H1*255)).save('h1.png');o=Image.fromarray(np.uint8(np.rot90(I,1).clip(0,1)*255+.5));print(o.size);o.save('d10a.png')
