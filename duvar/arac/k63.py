import sys;sys.path.insert(0,'.')
from kagit import *
S='dragon-baskili-premium-oversize-baggy-esofman-alti'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1650;z=Kagit(W,H,seed=631);w,h=840,1050
for j,(i,cx,cy,g) in enumerate(((3,.50,.50,.98),(0,.50,.50,.98),(4,.50,.50,.98),(2,.50,.50,.98))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_LANCZOS4);px,py=130+j*900,460
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('gölge oyunu',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(420,334),(1000,322)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k63.png');Image.fromarray(F_).save('tex/k63f.png')
Image.fromarray(A).resize((1100,478)).save('t6.jpg')

from scipy.spatial import cKDTree
X0,Y0,X1,Y1=80,930,690,1630;K=4.4;W,H=int((X1-X0)*K),int((Y1-Y0)*K);rng=np.random.default_rng(63)
yy,xx=np.mgrid[:H,:W].astype('f4');PX=xx/K+X0;PY=yy/K+Y0
nz=lambda s,k:cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(H//s+2,W//s+2)).astype('f4'),(0,0),k),(W,H))*k*3.5
def spl(P,n=40,kap=False):
    P=np.asarray(P,float);m=len(P);O=[]
    for i in range(m if kap else m-1):
        g=lambda j:P[j%m] if kap else P[min(max(j,0),m-1)]
        p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2);f=np.linspace(0,1,n,endpoint=False)[:,None];O.append(.5*(2*p1+(p2-p0)*f+(2*p0-5*p1+4*p2-p3)*f*f+(3*p1-p0-3*p2+p3)*f**3))
    return np.concatenate(O+([] if kap else [P[-1:]]))
def mask(polys):
    m=np.zeros((H,W),'u1')
    for p in polys:cv2.fillPoly(m,[np.int32(np.round((np.asarray(p)-(X0,Y0))*K*16))],255,cv2.LINE_AA,4)
    return m.astype('f4')/255
def cizgi(Ps,w):
    m=np.zeros((H,W),'u1')
    for p in Ps:cv2.polylines(m,[np.int32(np.round((np.asarray(p)-(X0,Y0))*K*16))],False,255,max(1,int(w*K)),cv2.LINE_AA,4)
    return m.astype('f4')/255
def kuyruk(P,r0,r1,n=24,u=1.):
    # sivrilen eğri şerit -> çokgen
    C=spl(P,n);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;N=np.c_[-T[:,1],T[:,0]];t=np.linspace(0,1,len(C));r=(r0+(r1-r0)*t**u)[:,None];return np.r_[C+N*r,(C-N*r)[::-1]]
KIR,YES,SAR,TUR,DER=[np.array(c,'f4') for c in((.86,.075,.035),(.04,.44,.17),(1.,.66,.10),(1.,.33,.03),(.95,.80,.56))]
MUR=np.array((.05,.025,.02),'f4')
TUM=np.ones((H,W,3),'f4');ALF=np.zeros((H,W),'f4');DEL=np.zeros((H,W),'f4')
def parca(m,renk,murekkep,delik):
    """boyalı ince deri: ışık çarpılarak geçer, delik saf ışık"""
    global TUM,ALF
    ic=cv2.distanceTransform(np.uint8(m>.5),cv2.DIST_L2,5)/K;kon=np.clip(1-(ic-1.0)/.9,0,1)
    m2=m*(1-delik);dk=cv2.distanceTransform(np.uint8(delik<.5),cv2.DIST_L2,5)/K;dhat=np.clip(1-(dk-.45)/.5,0,1)*(delik<.5)
    c=renk*(1+.10*nz(8,9)[...,None]*.6+.07*nz(32,5)[...,None]);k=np.clip(np.maximum.reduce([kon,murekkep,dhat*.85]),0,1)[...,None];c=np.clip(c,0.01,1.05)*(1-k)+MUR*k
    TUM=TUM*(1-m2[...,None])+m2[...,None]*np.clip(TUM,1e-4,1)**.5*c;ALF=np.maximum(ALF,m2)
# --- gövde koordinatları
C=spl([(505,1100),(455,1058),(390,1030),(310,1018),(228,1048),(184,1120),(196,1216),(258,1300),(338,1362),(398,1440),(398,1525),(332,1580),(236,1580),(166,1524),(160,1446),(214,1398),(272,1424),(270,1476),(236,1488)],80)
d=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))];L=d[-1];sg=np.linspace(0,L,4000);C=np.c_[np.interp(sg,d,C[:,0]),np.interp(sg,d,C[:,1])];T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=np.c_[-T[:,1],T[:,0]]
YG=np.interp(sg/L,[0,.12,.3,.45,.62,.80,.93,1],[33,38,49,49,42,27,12,1.5]);print('L',L)
D_,I_=cKDTree(C).query(np.c_[PX.ravel(),PY.ravel()],distance_upper_bound=75);I_=np.where(I_>=len(C),0,I_);v=np.c_[PX.ravel(),PY.ravel()]-C[I_];tt=((v*N[I_]).sum(1)/YG[I_]).reshape(H,W).astype('f4');S=sg[I_].reshape(H,W).astype('f4');yg=YG[I_].reshape(H,W).astype('f4');fin=np.isfinite(D_).reshape(H,W);tt=np.where(fin,tt,9)
# sırt tarafı: ilk kıvrımın dışı
dis=1 if ((C[900]+N[900]*30)[1]<C[900][1]) else -1;tt*=dis
BOY=cv2.GaussianBlur(np.uint8((abs(tt)<1)&(S>34+8*np.cos(tt*1.5))&(S<L-30))*255,(0,0),1.6).astype('f4')/255
LP=13.5;nk=3.;p=S/LP;q=(tt*.5+.5)*nk*2.1
en=np.full((H,W),9.,'f4');idx=np.zeros((H,W),'i4');ay=np.zeros((H,W),'f4');ha=np.zeros((H,W),'i4')
for r_ in(2,1,0,-1):
    r=np.floor(p)+r_;of=(r%2)*.5;cq=np.round(q-of)+of;dd=np.hypot((p-r)*.72,(q-cq)*1.02);iç=(dd<.62)&(p>=r-.05);en=np.where(iç,dd,en);ha=np.where(iç,np.int32(r*7+cq*2),ha);ay=np.where(iç,p-r,ay)
karin=tt<-.42;kc=.5*np.cos(2*np.pi*S/11.5+ (tt+.42)*2.2)+.5
pul_ciz=np.clip((en-.52)/.05,0,1)*(en<2);renk=KIR*(1-.0)+(TUR-KIR)*np.clip(1-en/.5,0,1)[...,None]*.75;renk=np.where(karin[...,None],SAR*(.82+.18*kc[...,None]),renk)
mur=np.where(karin,np.clip((kc-.93)/.05,0,1),pul_ciz);mur=np.maximum(mur,np.clip(1-abs(tt+.42)*yg/1.3,0,1));mur=np.maximum(mur,np.clip(1-abs(tt-.80)*yg/1.1,0,1)*(tt>.6));renk=np.where((tt>.80)[...,None],YES,renk)
dl=((en>.30)&(en<.44)&(ay>.18)&(ha%2==0)&(tt>-.34)&(tt<.70)).astype('f4');dl=np.maximum(dl,((abs(S/11.5-np.floor(S/11.5)-.5)<.17)&(tt<-.60)&(tt>-.82)&(yg>15)).astype('f4'));dl=cv2.GaussianBlur(dl,(0,0),1.3);dl=np.clip((dl-.35)*4,0,1)
SB=L*.735;ham=np.clip((S-SB)/2+.35*np.sin(tt*5)+nz(8,8)*.2,0,1)[...,None];renk=renk*(1-ham)+DER*ham;mur=mur*(1-.30*ham[...,0]*(1-0));dl*=(S<SB+75)
# yeleler (sırt dikenleri)
FN=[];FD=[];k=78
while k<L-60:
    i=int(k/L*3999);w=YG[i];b=C[i]+N[i]*dis*w*.86;a=min(13+w*.34,30);o=T[i];n=N[i]*dis;g=a*.62
    FN.append((k,np.r_[spl([b-o*g*.9,b+n*a*.62-o*g*.1,b+n*a*1.12+o*g*1.25],14),spl([b+n*a*1.12+o*g*1.25,b+n*a*.42+o*g*.75,b+o*g*.9],14),[b-n*4]]));FD.append((k,kuyruk([b+n*a*.12-o*g*.1,b+n*a*.42+o*g*.12,b+n*a*.70+o*g*.52],a*.085,.4)));k+=g*1.62
fA=mask([f for k,f in FN if k<SB]);parca(fA,YES*np.ones((H,W,1),'f4'),0*fA,mask([f for k,f in FD if k<SB]));fB=mask([f for k,f in FN if k>=SB]);parca(fB,DER*np.ones((H,W,1),'f4'),0*fB,mask([f for k,f in FD if SB<=k<SB+75]))
parca(BOY,renk,mur,dl)
# --- bacaklar (ayrı parça, iple bağlı)
def bacak(P,r0,r1,uc,acilar,pl):
    g=[kuyruk(P,r0,r1,24,.7)];e=np.array(P[-1],float);pen=[];cz=[]
    for a in acilar:
        a=np.radians(a);o=np.array([np.cos(a),np.sin(a)]);n=np.array([-o[1],o[0]]);g.append(kuyruk([e-o*4,e+o*11+n*2,e+o*19],7.5,5));pen.append(kuyruk([e+o*15,e+o*26+n*3,e+o*37+n*uc],5.2,.4,24,.8))
    m=mask(g);R=np.ones((H,W,1),'f4')*KIR;C2=spl(P,30)
    dd,ii=cKDTree(C2).query(np.c_[PX.ravel(),PY.ravel()],distance_upper_bound=40);ii=np.where(ii>=len(C2),0,ii).reshape(H,W);kk=((ii/9.)%1);R=R+(TUR-KIR)*np.clip(1-kk*1.4,0,1)[...,None];parca(m,R,np.clip((kk-.86)/.1,0,1)*.9*m,mask([kuyruk([C2[i]-pl,C2[i]+pl],1.5,.8) for i in range(24,len(C2)-20,18)]));pm=mask(pen);parca(pm,SAR*np.ones((H,W,1),'f4'),0*pm,0*pm);return np.array(P[0],float)
J=[];J.append(bacak([(262,1268),(322,1262),(362,1222),(404,1206)],23,11,-7,(-62,-24,14,52,150),np.array((4,4.))));J.append(bacak([(398,1478),(462,1494),(506,1462),(552,1476)],21,10.5,7,(-58,-20,18,56,165),np.array((3,4.))))
# --- baş
th=np.radians(17);M=np.array([[np.cos(th),np.sin(th)],[-np.sin(th),np.cos(th)]])*1.06;h=lambda P:np.asarray(P,float)@M+(486,1092)
BO=[h(kuyruk(q,a,.5,30,.85)) for q,a in(([(40,-40),(8,-74),(-34,-84),(-66,-112)],9),([(22,-36),(-14,-54),(-52,-56),(-88,-74)],7.5))]
bm=mask(BO);parca(bm,SAR*np.ones((H,W,1),'f4'),cizgi([h([(40-6*i-i*i*.35,-50-6.2*i),(28-6*i-i*i*.35,-42-6.2*i)]) for i in range(0)]+[],1)*bm,mask([h(kuyruk([(20,-68),(-10,-80),(-34,-88)],2,.6)),h(kuyruk([(2,-48),(-26,-56),(-50,-60)],1.7,.6))]))
YL=[h(kuyruk(q,a,.4,24,.9)) for q,a in(([(16,-26),(-22,-34),(-58,-26)],13),([(12,-8),(-26,-10),(-66,6)],13),([(12,12),(-22,18),(-54,40)],13),([(20,32),(-6,46),(-28,74)],12),([(36,44),(22,64),(10,92)],10))]
ym=mask(YL);parca(ym,YES*np.ones((H,W,1),'f4'),0*ym,mask([h(kuyruk(q,1.9,.5)) for q in([(4,-28),(-20,-32),(-40,-28)],[(0,-9),(-24,-8),(-46,0)],[(0,14),(-20,20),(-38,31)],[(8,42),(-6,54),(-16,66)])]))
dil=mask([h(kuyruk([(58,30),(92,26),(122,30),(146,16),(166,22)],6.5,1.2,24,1))]);parca(dil,np.array((.95,.10,.16),'f4')*np.ones((H,W,1),'f4'),cizgi([h(spl([(64,30),(92,26),(122,30),(140,19)]))],.8)*dil,0*dil)
dis_=[h(q) for q in([(138,-2),(131,18),(126,1)],[(120,1),(115,12),(110,2)],[(104,3),(99,14),(94,5)],[(88,6),(83,16),(78,9)],[(124,46),(119,27),(113,46)],[(108,47),(103,34),(98,46)],[(92,42),(87,30),(82,40)])];dm=mask(dis_);parca(dm,np.array((1,.95,.80),'f4')*np.ones((H,W,1),'f4'),0*dm,0*dm)
KF=spl([(-6,-36),(24,-46),(48,-54),(66,-44),(88,-34),(108,-37),(128,-42),(146,-30),(152,-12),(140,1),(104,5),(72,12),(48,23),(72,36),(100,48),(124,44),(134,52),(124,66),(96,68),(58,62),(22,52),(-6,38)],24,True);km=mask([h(KF)])
g=(np.c_[PX.ravel(),PY.ravel()]-(486,1092))@np.linalg.inv(M);gx,gy=g[:,0].reshape(H,W),g[:,1].reshape(H,W);R=KIR+(TUR-KIR)*np.clip(1-abs(gy+18)/30,0,1)[...,None]*.8;R=np.where((gy>34+0*gx)[...,None],SAR*np.array((1,.85,.8),'f4'),R)
gz=np.hypot((gx-70)/1.25,gy+22);ince=[h(spl(q)) for q in([(44,-34),(62,-38),(84,-28),(96,-22)],[(98,-10),(112,-18),(130,-16)],[(20,-20),(38,-12),(46,6),(36,22)],[(8,-14),(24,-6),(30,8),(22,24)],[(50,12),(74,0),(104,-6),(134,-8)],[(30,40),(62,50),(96,57),(120,56)])]
parca(km,np.where((gz<13)[...,None],np.array((1,.93,.70),'f4'),R),np.maximum.reduce([cizgi(ince,1.5),np.clip(1-abs(gz-13)/1.3,0,1),np.clip((6.3-gz)/.6,0,1)])*km,np.maximum(mask([h(kuyruk(q,a,.5)) for q,a in(([(112,-27),(120,-31),(128,-28)],2.6),([(52,-2),(74,-8),(96,-13)],1.9),([(10,-28),(22,-32),(36,-32)],2),([(44,46),(64,53),(84,55)],1.7),([(2,2),(12,6),(16,16)],1.9))]),np.clip((2.4-np.hypot(gx-73,gy+24))/.5,0,1)))
sk=mask([h(kuyruk([(86,66),(78,82),(62,96)],6,.4)),h(kuyruk([(104,66),(100,84),(88,102)],6,.4)),h(kuyruk([(120,62),(121,78),(112,94)],5,.4))]);parca(sk,YES*np.ones((H,W,1),'f4'),0*sk,0*sk)
by=mask([h(kuyruk([(142,-16),(160,-34),(176,-30),(178,-14),(168,-8)],2.7,1.1,24,1))]);parca(by,SAR*np.ones((H,W,1),'f4'),0*by,0*by)
J+=[C[560]*1.0,C[int(SB/L*3999)]];print('eklem',[tuple(np.round(j,1)) for j in J]);np.save('tex/k63j.npy',(np.array(J)-(X0,Y0))/(X1-X0,Y1-Y0));print(ALF.mean())
le=np.clip(1+.05*nz(4,3)+.05*nz(16,14),.8,1.15)[...,None];C_=np.clip(TUM*le,0,1);cv2.imwrite('tex/k63c.png',np.dstack([np.uint8(C_*255)[...,::-1],np.uint8(np.clip(ALF,0,1)*255)]))
Z=C_*ALF[...,None]+np.array((1,.96,.86),'f4')*(1-ALF[...,None]);O=Image.fromarray(np.uint8(Z*255));O.thumbnail((1400,1600));O.save('t6.jpg');print(W,H)
