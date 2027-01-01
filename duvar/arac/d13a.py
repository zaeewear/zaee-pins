import yama5
from ins import *
I=np.array(Image.open('px3/o7592171.jpg').convert('RGB')).astype('f4')/255;H_,W_=I.shape[:2]
T=lambda P:np.int32([(900+x,300+y) for x,y in P])
def pol(P,s=0):
    m=np.zeros((H_,W_),np.uint8);cv2.fillPoly(m,[T(P)],1);return bl(np.float32(m),s) if s else m
sayfa=[(420,268),(700,195),(960,115),(1150,86),(1235,215),(1320,400),(1395,560),(1455,700),(1430,800),(1350,868),(1250,940),(1180,1040),(1110,1130),(1030,1165),(1010,1235),(1120,1262),(1195,1275),(1160,1350),(1120,1424),(960,1462),(700,1480),(560,1440),(482,1500),(440,1350),(350,1100),(290,905),(256,815),(390,820),(480,800),(575,715),(600,690),(690,790),(750,842),(778,826),(740,765),(660,672),(680,650),(675,560),(662,470),(610,395),(505,325)]
pg=pol(sayfa)
def sil(I,P,cev,s,tuy=5):
    m=pol(P);ok=(cev>0)&(cv2.dilate(m,np.ones((25,25)))==0);x0,y0=T(P).min(0)-300;x1,y1=T(P).max(0)+300;y0=max(0,y0);S=np.s_[y0:y1,x0:x1];w=ok[S].astype('f4');a=I[S];q=bl(a*w[...,None],s)/(bl(w,s)[...,None]+1e-4);n=bl(np.random.default_rng(8).normal(0,1,w.shape).astype('f4'),1.1);n/=n.std();al_=bl(np.float32(m[S]),tuy)[...,None]*(cev[S][...,None]>0);I[S]=a*(1-al_)+(q+n[...,None]*.012)*al_
ciz=[(505,330),(640,315),(800,330),(960,500),(950,700),(920,790),(1010,930),(1000,1010),(890,1020),(800,920),(752,845),(780,828),(740,765),(660,672),(680,650),(675,560),(662,470),(610,395)]
sil(I,ciz,pg,55)
sag=[(1240,40),(1800,20),(1745,160),(1700,300),(1660,420),(1640,560),(1530,690),(1300,250)]
sil(I,[(1560,110),(1775,100),(1738,290),(1580,300)],pol(sag),110,26)
g=lambda p:[k for k in J if k.startswith(p)][0]
A=np.ones((1500,1290,3),'f4');c=cizim(g('oversize-premium-triko'),102,560,.44,renk=False);print(c.shape);yap(A,c,115,470);yaz_(A,'pano desen',640,170,112);yaz_(A,'triko kazak',130,1180,84);logo_(A,140,1310,215)
d=lambda P:np.float32([(900+x,300+y) for x,y in P]);Q=d([(1560,1290),(478,1560),(60,395),(1175,62)])
M=cv2.getPerspectiveTransform(np.float32([(0,0),(1290,0),(1290,1500),(0,1500)]),Q);W=cv2.warpPerspective(bl(A,.6),M,(W_,H_),flags=cv2.INTER_CUBIC,borderValue=(1,1,1)).clip(0,1);W=bl(W,1.1);a=bl(pg.astype('f4'),1.3)[...,None];I=I*(1-a)+I*(W*.96+.04*(W>.98))*a
o=Image.fromarray(np.uint8(I.clip(0,1)*255+.5)).transpose(Image.ROTATE_180)
# kadraj
X0=3600-2840;o=o.crop((X0,0,X0+1920,2400));o=o.resize((2400,3000),3);o.save('d13a.png');o.resize((960,1200),3).save('p1.jpg')
