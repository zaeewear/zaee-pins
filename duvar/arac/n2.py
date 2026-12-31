import sys;sys.path.insert(0,'.')
from kagit import *
W,H=2160,3840
HD=al('starfang-premium-oversize-hoodie',0);PT=al('kislik-star-nakisli-ayarlanabilir-paca-baggy-esofman-alti',0);DT=al('kislik-star-nakisli-ayarlanabilir-paca-baggy-esofman-alti',2)
bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
NAK=(1472,983)
def buyut(a,s):return cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4 if s>1 else cv2.INTER_AREA)
h=buyut(HD,1.36);p=buyut(PT,.52);k=2018/1190;q=1739/1190
def poly(sh,P,s):m=np.zeros(sh[:2],np.uint8);cv2.fillPoly(m,[np.int32(np.array(P)*s)],1);return m>0
def yum(m,s=3):return bl(np.float32(m),s)>.5
# hoodie maskesi
g=h.max(2);dk=cv2.morphologyEx(np.uint8(g<62),cv2.MORPH_CLOSE,np.ones((9,9)))>0
GC=np.full(g.shape,cv2.GC_BGD,np.uint8);kol=poly(h.shape,[(104,625),(135,615),(232,900),(200,915),(104,905)],k)|poly(h.shape,[(752,625),(720,615),(610,900),(650,915),(752,905)],k)
GC[cv2.dilate(np.uint8(kol),np.ones((9,9)))>0]=cv2.GC_PR_BGD;GC[(g>216)&kol]=cv2.GC_PR_FGD;GC[dk]=cv2.GC_FGD
cv2.grabCut(cv2.cvtColor(h,cv2.COLOR_RGB2BGR),GC,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);m=(GC==1)|(GC==3)
# kolun dış çizgisi: içbükey kırılma kalmasın
def dis(m,y0,y1,sol):
    ys=np.arange(int(y0*k),int(y1*k));mid=int(424*k);e=[]
    for y in ys:
        x=np.flatnonzero(m[y,:mid] if sol else m[y,mid:]);e.append(x.min() if sol else x.max()+mid)
    e=np.array(e,'f4');pts=np.stack([e,ys],1).astype(np.int32);hu=np.zeros_like(np.uint8(m));cv2.fillPoly(hu,[cv2.convexHull(pts)],1);return hu>0
m|=dis(m,560,880,True)|dis(m,560,880,False)
m&=~poly(h.shape,[(300,30),(520,30),(500,300),(470,345),(415,372),(372,335),(368,300),(300,270)],k)
m[int(1015*k):, int(270*k):int(585*k)]=0
i=np.uint8(~m);n,l,st,_=cv2.connectedComponentsWithStats(i);neck=np.zeros_like(m)
for j in range(1,n):
    if j!=l[0,0] and st[j,4]<60000 and st[j,1]>400*k*.98:m|=l==j
n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(m));m=yum(l==1+st[1:,4].argmax(),2.5)
f=h.astype('f4');el=((f[...,0]-f[...,2])>22)&(f.max(2)>90);el&=poly(h.shape,[(160,1005),(285,1015),(285,1120),(160,1120)],k)|poly(h.shape,[(540,1015),(690,1005),(690,1120),(540,1120)],k);el=cv2.morphologyEx(np.uint8(el&~m),cv2.MORPH_CLOSE,np.ones((15,15)));el=cv2.morphologyEx(el,cv2.MORPH_OPEN,np.ones((7,7)));n,l,st,_=cv2.connectedComponentsWithStats(el);el=yum(np.isin(l,1+np.argsort(-st[1:,4])[:2]),3)
# pantolon
gp=p.max(2);mp=cv2.morphologyEx(np.uint8(gp<74),cv2.MORPH_CLOSE,np.ones((9,9)))>0
P=lambda L:poly(p.shape,[(x-850,y) for x,y in L],q)
mp|=P([(1072,120),(1505,120),(1516,290),(1522,345),(1044,345),(1056,290)]);mp&=~P([(1000,100),(1068,100),(1054,290),(1042,345),(1000,345)]);mp&=~P([(1560,100),(1508,100),(1519,290),(1525,345),(1560,345)])
mp[:int(110*q)]=0;i=np.uint8(~mp);n,l,st,_=cv2.connectedComponentsWithStats(i)
for j in range(1,n):
    if j!=l[0,0] and st[j,4]<9000:mp|=l==j
mp=yum(mp,5);pf=p.copy();el2=P([(1000,0),(1098,120),(1104,250),(1090,292),(1000,292)])|P([(1575,0),(1450,120),(1446,250),(1462,290),(1575,290)]);
ref=np.median(p[(mp)&(~el2)&(gp<50)],0);pf[el2&mp&(gp>34)]=ref;pf[el2&mp]=np.uint8(bl(pf.astype('f4'),14))[el2&mp]
def kumas(a,m,s,taban=.125):
    # siyah kumaş: kuru boya; kıvrımlar fotoğraftan, doku kalemden
    G=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype('f4')/255;M=m.astype('f4');G=np.where(m,G,0);w=lambda x,s_:bl(x*M,s_)/(bl(M,s_)+1e-3)
    ak=(G>.42)&m;ak=bl(np.float32(ak),1.1);gd=np.where(ak>.25,w(G*(ak<.25),9),G);G1=w(gd,1.3);G2=w(gd,4);G3=w(gd,34)
    t=taban+np.clip((G2-G3)*3.1,-.07,.17)+np.clip((G1-G2)*4.2,-.06,.12)+np.clip(G3-.08,0,.2)*.6
    sh_=G.shape;r=np.random.default_rng(s)
    def yol(aci,uz,ince,sd):
        n=np.random.default_rng(sd).normal(0,1,(sh_[0]+400,sh_[1]+400)).astype('f4');n=cv2.GaussianBlur(n,(0,0),sigmaX=ince,sigmaY=uz);R=cv2.getRotationMatrix2D((n.shape[1]/2,n.shape[0]/2),aci,1);n=cv2.warpAffine(n,R,(n.shape[1],n.shape[0]),borderMode=cv2.BORDER_REFLECT)[200:200+sh_[0],200:200+sh_[1]];return n/n.std()
    c1=yol(12,16,1.0,s);c2=yol(-28,12,1.1,s+1);tane=gur(s+2,sh_,.9);bol=gur(s+3,sh_,70)
    t=t+.020*c1+.013*c2+.014*bol+.10*np.clip(tane*.55+c1*.45-1.05,0,1)
    d=cv2.distanceTransform(np.uint8(m),cv2.DIST_L2,5);t=t-.075*np.exp(-d/7)-.03*np.exp(-d/30);C=np.dstack([t*1.02,t*1.0,t*.985])
    # işleme: kâğıt beyazı, hafif tarama
    b=np.clip(.955+(w(G,1.2)-w(G,16))*1.0*(bl(ak,3)>.9)+.012*c2+.010*tane,.60,1);b=np.minimum(b,1-.55*np.clip(1-np.abs(ak-.5)*2.4,0,1));C=C*(1-ak[...,None])+np.dstack([b,b*.992,b*.975])*ak[...,None];return np.clip(C,.02,1)
def cizim(a,m,s,koyu=1.,renk=(1,.985,.965)):
    # el, ayakkabı: kâğıtta kurşun kalem
    G=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype('f4')/255;lo=np.log(G+.05);M=m.astype('f4');w=lambda x,s_:bl(x*M,s_)/(bl(M,s_)+1e-3);x=0
    for sg,kk in((1.8,9.),(4.5,6.)):x=np.maximum(x,np.clip(-(w(lo,sg)-w(lo,sg*1.8))*kk-.10,0,1))
    sil=bl(cv2.morphologyEx(np.uint8(m),cv2.MORPH_GRADIENT,np.ones((3,3))).astype('f4'),1.1)*2.1;t=np.clip((np.percentile(G[m],85)-w(G,3))*1.0,0,.5)
    T=tarama(t/.5*M,58,.30,7,s,boy=(30,90),kal=(1,1),ink=.22);K=np.clip(1-(1-np.clip(x*.75*koyu,0,1))*(1-np.clip(sil,0,1)*.88)*(1-T)*(1-t*.30*koyu),0,1);K=eg(K,s,90,1.2);K*=np.clip(1+gur(s+4,m.shape,1.1)*.14,0,1.3);return np.dstack([(1-.86*K)*c for c in renk])
FH,FW=3300,1700;F=np.ones((FH,FW,3),'f4');A=np.zeros((FH,FW),'f4')
def bas(C,m,x,y,soft=.9):
    a=bl(m.astype('f4'),soft)[...,None];y1=min(FH,y+C.shape[0]);n_=y1-y;s=np.s_[y:y1,x:x+C.shape[1]];F[s]=F[s]*(1-a[:n_])+C[:n_]*a[:n_];A[s]=np.maximum(A[s],a[:n_,:,0])
ox=FW//2-int(424*k);px=FW//2-int((1278-850)*q);py=int(1106*k-285*q)
# ayakkabılar
ay=P([(1085,950),(1192,948),(1200,985),(1190,1030),(1172,1075),(1172,1120),(1160,1158),(1120,1164),(1075,1164),(1054,1150),(1052,1105),(1056,1060),(1062,1010),(1072,975)])|P([(1366,950),(1470,955),(1490,990),(1497,1040),(1504,1090),(1506,1135),(1492,1160),(1450,1166),(1410,1164),(1388,1145),(1384,1100),(1378,1060),(1366,1010)])
ay=yum(ay,7)&~mp;pa=cv2.bilateralFilter(cv2.medianBlur(p,9),9,30,7);tb=P([(1040,900),(1520,900),(1520,1040),(1040,1040)]);pa=np.where(tb[...,None],p,pa);bas(cizim(pa,ay,5,1.),ay,px,py)
bas(kumas(pf,mp,11),mp,px,py)
# hem gölgesi
yy=np.arange(FH)[:,None];hem=int(1016*k);gl=np.where(yy>hem,np.exp(-(yy-hem)/38.)*.6,0)*np.ones((1,FW));mm=np.zeros((FH,FW),bool);mm[py:py+mp.shape[0],px:px+mp.shape[1]]=mp[:FH-py];F*=(1-gl*mm)[...,None]
EKAYAK=1
# boyun ve boş yüz
B=np.zeros((FH,FW),'f4');cx=FW//2-6;T=lambda x,y:(int(ox+x*k),int(y*k))
kp=np.zeros((FH,FW),np.uint8);cv2.fillPoly(kp,[np.array([T(*v) for v in [(284,285),(300,262),(330,248),(380,240),(430,238),(480,242),(530,255),(556,280),(540,330),(480,372),(414,380),(340,360)]])],1)
ic=np.full((FH,FW,3),.085,'f4');ic+=.02*gur(41,(FH,FW),1.2)[...,None]+.03*np.clip(gur(42,(FH,FW),30),-1,1)[...,None];bas(ic.clip(.03,1),yum(kp,10),0,0)
nk=np.zeros((FH,FW),np.uint8);cv2.fillPoly(nk,[np.array([T(*v) for v in [(376,235),(377,300),(368,335),(414,384),(474,342),(465,300),(466,235)]])],1);nk=yum(nk,4)
Cn=np.ones((FH,FW,3),'f4');Cn[:]=(1,.985,.965);Y,X=np.mgrid[:FH,:FW].astype('f4')
t=np.clip(1-np.abs(Y-T(0,262)[1])/90,0,1)*.9+np.clip((X-T(436,0)[0])/60,0,1)*.6;tk=tarama(np.clip(t,0,1),62,.25,7,9,boy=(30,110),kal=(1,2),ink=.36);sn=bl(cv2.morphologyEx(np.uint8(nk),cv2.MORPH_GRADIENT,np.ones((3,3))).astype('f4'),1.4)*2;Cn*=((1-.8*tk)*(1-.7*np.clip(sn,0,1)))[...,None];bas(Cn,nk,0,0)
def el_ciz(PT_,kal,koyu,tek=2,s=1,am=3.):
    L=np.zeros((FH,FW),'f4')
    for j in range(tek):
        r=np.random.default_rng(s+j);Q=np.array(PT_,'f4')+np.stack([np.interp(np.linspace(0,1,len(PT_)),np.linspace(0,1,8),r.normal(0,am,8)) for _ in(0,1)],1)
        for a,b,u in zip(Q[:-1],Q[1:],np.linspace(0,1,len(Q)-1)):cv2.line(L,tuple(int(v*8) for v in a),tuple(int(v*8) for v in b),float(koyu*(.72+.28*math.sin(u*9+j))),kal,cv2.LINE_AA,3)
    L=bl(L,.8)*np.clip(1+gur(s+7,L.shape,1.1)*.16,0,1.4);return np.clip(L,0,1)
u=np.linspace(0,2*math.pi,220);rx,ry=68*k,98*k;ey=170*k;E=[(cx+rx*math.cos(a)*(1-.13*max(0,math.sin(a))**1.5),ey+ry*math.sin(a)) for a in u+1.2]
em=np.zeros((FH,FW),np.uint8);cv2.fillPoly(em,[np.int32(E)],1);bas(np.ones((FH,FW,3),'f4')*np.array((1,.995,.985),'f4'),em>0,0,0)
F*=(1-.86*el_ciz(E,4,.9,3,21,3.))[...,None]
# hoodie en üstte (kapüşon boynu sarar), eller
bas(cizim(h,el,8,1.),el,ox,0);bas(kumas(h,m,31),m,ox,0)
np.save('n2_F.npy',F.astype('f4'));Image.fromarray(np.uint8(F.clip(0,1)*255)).save('n2f.png')

q2=lambda L,n=40:[((px+((1-u)**2*L[0][0]+2*u*(1-u)*L[1][0]+u*u*L[2][0]-850)*q),py+((1-u)**2*L[0][1]+2*u*(1-u)*L[1][1]+u*u*L[2][1])*q) for u in np.linspace(0,1,n)]
for i_,L in enumerate(([(1056,1112),(1112,1128),(1171,1114)],[(1385,1112),(1444,1128),(1505,1114)],[(1064,1062),(1116,1006),(1176,1066)],[(1384,1062),(1438,1006),(1497,1062)],[(1058,1124),(1112,1139),(1170,1126)],[(1386,1124),(1444,1139),(1505,1126)])):F*=(1-.8*el_ciz(q2(L),3,(.85 if i_<4 else .5),2,50+i_,1.6))[...,None]
# ------- sayfa
Z=.905;f=cv2.resize(F,None,fx=Z,fy=Z,interpolation=cv2.INTER_AREA);pg=np.ones((H,W,3),'f4');y0=395;x0=(W-f.shape[1])//2;n_=min(f.shape[0],H-y0);pg[y0:y0+n_,x0:x0+f.shape[1]]=np.where(f[:n_]>.995,1,f[:n_]);pg=pg.clip(0,1)
G=lambda x,y,w='h':(int(x0+((ox+x*k) if w=='h' else (px+(x-850)*q))*Z),int(y0+(y*k if w=='h' else py+y*q)*Z))
S=2;ov=Image.new('L',(W*S,H*S),0);d=ImageDraw.Draw(ov);gr=Image.new('L',(W*S,H*S),0);dg=ImageDraw.Draw(gr)
def yz(t,x,y,b=92,an='mm'):
    fo=ImageFont.truetype('fonts/Caveat.ttf',b*S);fo.set_variation_by_axes([500])
    for i,s_ in enumerate(t.split('\n')):d.text((x*S,(y+i*b*.92)*S),s_,font=fo,fill=255,anchor=an)
def cz(a,b):dg.line((a[0]*S,a[1]*S,b[0]*S,b[1]*S),fill=255,width=6*S)
a=G(300,320);cz((500,a[1]),a);yz('geniş, derin\nkapüşon',285,a[1]-42)
a=G(585,535);cz((1720,a[1]),a);yz('göğüste\nSTAR aplike',1920,a[1]-42)
a=G(135,770);cz((420,a[1]),(a[0]+14,a[1]));yz('iki kolda\nalev aplike',222,a[1]-42)
a=G(1067,985,'p');cz((470,a[1]),(a[0],a[1]));yz('ayarlanabilir\npaça ipi',262,a[1]-42)
st=G(1457,322,'p');R_=205;C=(1868,st[1]+10);cz((C[0]-R_,st[1]),(st[0]+34,st[1]))
yz('STAR nakışlı\neşofman altı',C[0],C[1]+R_+75)
pg=pg*(1-np.array(gr.resize((W,H),3))[...,None]/255*.30)
pg=pg*(1-np.array(ov.resize((W,H),3))[...,None]/255*.90)
# nakışın gerçek yakın çekimi: özgün piksel
sx,sy=NAK;kr=170;c=cv2.warpAffine(DT,cv2.getRotationMatrix2D((sx,sy),27,1),(DT.shape[1],DT.shape[0]),flags=cv2.INTER_LANCZOS4)[sy-kr:sy+kr,sx-kr:sx+kr];c=cv2.resize(c,(2*R_,2*R_),interpolation=cv2.INTER_LANCZOS4);yy,xx=np.mgrid[:2*R_,:2*R_];r=np.hypot(yy-R_+.5,xx-R_+.5);al_=np.clip(R_-r,0,1)[...,None];s_=np.s_[C[1]-R_:C[1]+R_,C[0]-R_:C[0]+R_];pg[s_]=pg[s_]*(1-al_)+c/255.*al_
r_=np.hypot(*(np.mgrid[:H,:W]-np.array([C[1],C[0]])[:,None,None]));pg*=(1-.88*np.clip(2.6-np.abs(r_-R_-1),0,1))[...,None]
# imza logosu ve site
im=cv2.imread('/root/.claude/uploads/7b5979fc-e3f9-59f6-a985-c9da119ac994/0ba3c2b1-image.jpg',0)[20:145,15:170];im=cv2.resize(im,None,fx=16,fy=16,interpolation=cv2.INTER_CUBIC);im=bl(im.astype('f4'),11);im=np.uint8(im<128)*255;im=cv2.resize(im,(330,int(330*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA)/255.;pg[110:110+im.shape[0],90:90+330]*=(1-.97*im)[...,None]
fo=ImageFont.truetype('fonts/Jost.ttf',66*S);fo.set_variation_by_axes([700]);o2=Image.new('L',(W*S,H*S),0);dd=ImageDraw.Draw(o2);t_='WWW.ZAEEGIYIM.COM.TR';w_=sum(dd.textlength(c_,font=fo)+5*S for c_ in t_);x=(W*S-w_)/2
for c_ in t_:dd.text((x,3665*S),c_,font=fo,fill=255,anchor='lm');x+=dd.textlength(c_,font=fo)+5*S
pg*=(1-np.array(o2.resize((W,H),3))[...,None]/255*.93)
pg*=np.clip(1+gur(91,(H,W),1.0)*.004,0,1)[...,None]
Image.fromarray(np.uint8(pg.clip(0,1)*255+.5)).save('n2.jpg',quality=97,subsampling=0);Image.fromarray(np.uint8(pg.clip(0,1)*255+.5)).resize((1080,1920),3).save('n2k.jpg')
