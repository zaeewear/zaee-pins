from ins import *
I=np.array(Image.open('px2/o9052854.jpg').convert('RGB')).astype('f4')/255;H_,W_=I.shape[:2]
r=bl(I[...,0]-I[...,2],1.5)
el=np.zeros((H_,W_),np.uint8);cv2.fillPoly(el,[np.int32([(778,1330),(790,1240),(830,1190),(960,1200),(1060,1195),(1150,1230),(1160,1320),(1220,1400),(1700,1400),(1700,1720),(1400,1650),(1230,1585),(1130,1580),(1000,1530),(880,1470),(795,1430)])],1)
el=el&np.uint8((r>.05)|(I.max(2)<.45));el=cv2.morphologyEx(el,cv2.MORPH_OPEN,np.ones((5,5)));n,l,st,_=cv2.connectedComponentsWithStats(el);el=np.uint8(l==1+st[1:,4].argmax());el=cv2.morphologyEx(el,cv2.MORPH_CLOSE,np.ones((25,25)));cv2.fillPoly(el,[np.int32([(800,1385),(850,1335),(1085,1240),(1120,1225),(1136,1240),(1130,1285),(1095,1300),(870,1400)])],1);kr=cv2.dilate(np.uint8((I[...,0]-I[...,1]>.38)&(np.abs(I[...,1]-I[...,2])<.12)),np.ones((9,9)));el=el*(1-kr);el=cv2.dilate(el,np.ones((3,3)))
# arka takvim kâğıdı temizlenir
kap=np.zeros((H_,W_),np.uint8);cv2.fillPoly(kap,[np.int32([(318,528),(475,535),(535,548),(520,600),(480,640),(330,615)])],1)
T1=[(0,0),(585,0),(1138,515),(1078,592),(632,300),(600,380),(530,560),(445,710),(300,930),(240,1010),(130,1200),(0,1380)]
B=np.ones((1000,1200,3),'f4');yaz_(B,'Kış 26/27',330,20,130);pass
I=sayfa_(I,T1,[(-250,680),(560,-90),(1240,590),(430,1360)],B,np.maximum(kap,el),p=70)
A=np.ones((1290,1150,3),'f4');E_='eye-of-horus-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti'
yap(A,cizim(E_,0,440,.42),90,330);yap(A,cizim(E_,3,440,.42),590,330);yaz_(A,'Eye of Horus',90,60,130);yaz_(A,'ön',270,1010,84);yaz_(A,'arka',770,1010,84);yaz_(A,'gri şardon, bol paça' if 0 else 'gri, bol paça',90,200,84);logo_(A,840,95,230)
P=[(640,316),(1596,940),(976,2062),(955,2060),(0,1400),(0,1385),(130,1200),(240,1010),(300,930),(445,710),(530,560),(600,390)]
I=sayfa_(I,P,[(625,290),(1600,940),(980,2070),(0,1400)],A,el)
# klavye: ikinci alfabe harfleri ve ekrandaki yazı silinir
g=I.mean(2);k=np.uint8(cv2.morphologyEx(np.uint8(g<.27),cv2.MORPH_CLOSE,np.ones((9,9))));k[:,:925]=0;k[:,1190:]=0;k[:2100]=0;n,l,st,_=cv2.connectedComponentsWithStats(k);say=0;f=np.zeros((H_,W_),np.uint8)
for x,y,w,h,ar in st[1:]:
    if 60<w<95 and 60<h<95:say+=1;f[y+4:y+int(.57*h),x+int(.52*w):x+w-5]=1
f[2175:2210,1070:1092]=1
f=f&cv2.dilate(np.uint8(g>.17),np.ones((5,5)));I8=np.uint8(I.clip(0,1)*255);F=cv2.inpaint(I8,f,5,cv2.INPAINT_TELEA);I=np.where(f[...,None]>0,F/255.,I);print('tuş',say)
e=np.zeros((H_,W_),np.uint8);cv2.fillPoly(e,[np.int32([(0,2230),(596,2130),(585,3600),(0,3600)])],1);D=bl(I,60)*0+np.median(I[2400:3000,60:300].reshape(-1,3),0);w=bl(np.float32(e),2)[...,None];gr=bl(np.random.default_rng(4).normal(0,1,(H_,W_)).astype('f4'),1.);I=I*(1-w)+(D*(1+.25*(np.mgrid[:H_,:W_][1]/600.-.5))[...,None]+gr[...,None]*.006)*w
o=Image.fromarray(np.uint8(I[:3000].clip(0,1)*255+.5));o.save('d11b.png');o.resize((960,1200),3).save('p3.jpg');o.crop((600,1100,1600,2100)).save('p4.jpg')
