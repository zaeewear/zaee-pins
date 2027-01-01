import yama5
from ins import *
I=np.array(Image.open('px3/o7148032.jpg').convert('RGB')).astype('f4')/255;H_,W_=I.shape[:2];q=lambda P:[(x*2.4,y*2.4) for x,y in P]
g=lambda p:[k for k in J if k.startswith(p)][0]
P=np.int32(q([(233,305),(560,309),(896,308),(891,480),(884,600),(830,650),(790,690),(790,770),(870,772),(877,930),(869,1081),(560,1087),(250,1094),(243,900),(240,722),(304,716),(310,670),(294,610),(238,590)]))
pg=np.zeros((H_,W_),np.uint8);cv2.fillPoly(pg,[P],1)
def sil(I,P_,s):
    P_=np.int32(q(P_));m=np.zeros((H_,W_),np.uint8);cv2.fillPoly(m,[P_],1);ok=(pg>0)&(cv2.dilate(m,np.ones((15,15)))==0);S=np.s_[650:2700,500:2250];w=ok[S].astype('f4');a=I[S];f=bl(a*w[...,None],s)/(bl(w,s)[...,None]+1e-7);n=bl(np.random.default_rng(8).normal(0,1,w.shape).astype('f4'),1.);n/=n.std();A_=bl(np.float32(m[S]),6)[...,None]*(pg[S][...,None]>0);I[S]=a*(1-A_)+(f+n[...,None]*.006)*A_
sil(I,[(525,311),(600,311),(612,420),(650,450),(705,760),(630,780),(612,1083),(512,1083),(505,870),(378,870),(378,765),(420,760),(400,745),(400,660),(468,450),(525,420)],115)
A=np.ones((2400,1980,3),'f4')
b=cizim(g('creation-premium'),5,735,.40,renk=True,sd=5);c=cizim(g('2m-motive-tasli-oversize-t'),105,790,.40,renk=True,sd=3)
b=b[int(.055*b.shape[0]):]
yap(A,b,1010-368,310+int(c.shape[0]*.91));x,y=1010-c.shape[1]//2,310;s=np.s_[y:y+c.shape[0],x:x+c.shape[1]]
m=np.uint8(nd.binary_fill_holes(cv2.morphologyEx(np.uint8(c.min(2)<.985),cv2.MORPH_CLOSE,np.ones((5,5)))));m=bl(m.astype('f4'),1.2)[...,None];A[s]=A[s]*(1-m)+c*m
yaz_(A,'2M taşlı tişört',130,90,170);logo_(A,1520,140,330);yaz_(A,'sırtta\ntaş yıldız',170,480,110);yaz_(A,'lacivert\neşofman',1500,1560,110)
Q=np.float32(q([(229,300),(900,303),(872,1086),(246,1100)]));M=cv2.getPerspectiveTransform(np.float32([(0,0),(1980,0),(1980,2400),(0,2400)]),Q);W=cv2.warpPerspective(bl(A,.5),M,(W_,H_),flags=cv2.INTER_CUBIC,borderValue=(1,1,1)).clip(0,1);a=bl(pg.astype('f4'),1.3)[...,None];I=I*(1-a)+I*bl(W,.9)*a
o=Image.fromarray(np.uint8(I.clip(0,1)*255+.5)).crop((0,330,2400,3330));o.save('d13b.png');o.resize((960,1200),3).save('p2.jpg')
