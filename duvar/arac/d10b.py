from ins import *
G=np.array(Image.open('px2/o9849312.jpg').convert('RGB').crop((0,0,3814,3775))).astype('f4')/255;I=G;S=3814/1500;T=lambda P:[(x*S,y*S) for x,y in P];H_,W_=I.shape[:2]
def pl(*P):m=np.zeros((H_,W_),'f4');[cv2.fillPoly(m,[np.int32(T(p))],1) for p in P];return m
el=np.zeros((H_,W_),np.uint8);el[:]=(I.max(2)<.50);el&=np.uint8(pl([(200,760),(345,760),(345,1200),(200,1200)]));el=cv2.dilate(cv2.morphologyEx(el,cv2.MORPH_OPEN,np.ones((7,7))),np.ones((9,9)))
# sol kâğıt: eşofman, kurşun kalem
Z=np.ones((1414,1000,3),'f4')
A=Z.copy();yap(A,cizim('dragon-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti',4,560,.24),210,250);yaz_(A,'eşofman',120,1230,130)
I=sayfa_(I,T([(0,0),(447,0),(612,250),(634,268),(642,413),(512,508),(468,524),(430,540),(238,617),(0,214)]),T([(-51,49),(354,-156),(643,415),(238,620)]),A,pl([(452,0),(470,0),(632,250),(618,256)]))
# orta kâğıt: Desert Soul, kuru boya
A=np.ones((1411,1000,3),'f4');yap(A,cizim('desert-soul-premium-double-zip-hoodie',3,640,renk=True),90,330);yaz_(A,'Desert Soul',90,1080,135);yaz_(A,'sırt nakışı',90,1215,110)
hx=pl([(1015,284),(1092,276),(1146,266),(1178,462),(1122,472),(1036,476)])
I=sayfa_(I,T([(627,0),(1139,0),(1186,597),(661,628)]),T([(618,-125),(1130,-125),(1188,598),(660,630)]),A,hx,doy=.13)
# altlık: hoodie karakalem
A=np.ones((1500,1040,3),'f4');yap(A,cizim('zs-sirt-baskili-premium-oversize-hoodie',0,780,.36),130,430);yaz_(A,'kapüşonlu, sırtı yazılı',150,1270,100)
cl=pl([(355,600),(480,525),(650,500),(650,590),(620,604),(405,664),(360,645)])
I=sayfa_(I,T([(238,672),(400,630),(655,575),(662,634),(806,628),(989,1231),(471,1418)]),T([(235,670),(772,490),(992,1235),(470,1422)]),A,np.maximum(el,np.maximum(cl,pl([(270,860),(290,842),(305,836),(328,838),(337,860),(336,900),(333,960),(330,1000),(270,1000)],[(900,1012),(922,994),(965,980),(965,1050),(925,1042),(905,1032)]))))
o=Image.fromarray(np.uint8(I.clip(0,1)*255+.5));o=o.crop((int(95*S),0,int(1332*S),H_));o.save('d10b.png')
