import sys;sys.path.insert(0,'.')
from kagit import *
W,H=2160,2760;bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
a=al('basic-esofman-sweatshirt-takimi',0)[...,:3];k=2281/940
c=a[int(110*k):int(1325*k),int(85*k):int(515*k)];q=lambda x,y:((x-1035)*k,(y-110)*k)
def poly(L,m=None,v=1):
    m=np.zeros(c.shape[:2],np.uint8) if m is None else m;cv2.fillPoly(m,[np.int32([q(*p) for p in L])],v);return m
G=cv2.cvtColor(c,cv2.COLOR_RGB2GRAY).astype('f4')/255
dk=np.uint8(c.max(2)<62);dk=cv2.morphologyEx(dk,cv2.MORPH_CLOSE,np.ones((9,9)));dk=cv2.morphologyEx(dk,cv2.MORPH_OPEN,np.ones((7,7)))
dk[:int((238-110)*k)]=0;poly([(1180,130),(1312,130),(1312,240),(1296,275),(1281,310),(1262,330),(1236,310),(1218,262),(1180,240)],dk,0)
dk[int((1192-110)*k):]=0;n,l,st,_=cv2.connectedComponentsWithStats(dk);g=np.uint8(np.isin(l,[i for i in range(1,n) if st[i,4]>30000]))
i=1-g;n,l,st,_=cv2.connectedComponentsWithStats(i)
for j in range(1,n):
    if st[j,4]<3500:g[l==j]=1
kap=[(1236,232),(1220,240),(1210,258),(1205,285),(1203,312),(1230,345),(1290,345),(1347,325),(1353,300),(1347,270),(1336,244),(1318,232),(1300,240),(1296,275),(1281,308),(1262,330),(1238,308),(1226,268)]
g|=poly(kap);ts0=poly([(1140,650),(1370,650),(1366,694),(1355,702),(1160,702),(1144,694)]);g|=ts0;g=np.uint8(bl(g.astype('f4'),6)>.5)
# tişört ucu, eller, ayakkabı
f=c.astype('f4');skin=((f[...,0]-f[...,2])>26)&(f.max(2)>70);el=np.uint8(skin)*(poly([(1080,700),(1155,700),(1155,800),(1080,800)])|poly([(1325,695),(1412,695),(1412,805),(1325,805)]));el=cv2.morphologyEx(el,cv2.MORPH_CLOSE,np.ones((25,25)));el=np.uint8(bl(el.astype('f4'),4)>.5)&(1-g)
ts=np.zeros_like(g)
sh=np.zeros_like(g)
def yol(aci,uz,ince,sd,s_):
    n=np.random.default_rng(sd).normal(0,1,(s_[0]+300,s_[1]+300)).astype('f4');n=cv2.GaussianBlur(n,(0,0),sigmaX=ince,sigmaY=uz);R=cv2.getRotationMatrix2D((n.shape[1]/2,n.shape[0]/2),aci,1);n=cv2.warpAffine(n,R,(n.shape[1],n.shape[0]),borderMode=cv2.BORDER_REFLECT)[150:150+s_[0],150:150+s_[1]];return n/n.std()
def cizgi(m,s,G=G,ks=1.):
    M=m.astype('f4');w=lambda x,s_:bl(x*M,s_)/(bl(M,s_)+1e-3);lo=np.log(G+.03);x=0
    for sg,kk in((2.6,4.5),(6,4.)):x=np.maximum(x,np.clip(-(w(lo,sg)-w(lo,sg*1.8))*kk*ks-.10,0,1))
    si=bl(cv2.morphologyEx(np.uint8(m),cv2.MORPH_GRADIENT,np.ones((3,3))).astype('f4'),1.5)*2.4;return np.clip(np.maximum(x*.85,eg(si,s,120,2.)*.95),0,1),w
S_=c.shape[:2]
def egri(O,P,kal=3,koyu=.8,sd=0,am=1.8,tek=1):
    for j in range(tek):
        r=np.random.default_rng(sd+j);P_=np.array(P,'f4')+np.stack([np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,8),r.normal(0,am,8)) for _ in(0,1)],1)
        for A,B,u in zip(P_[:-1],P_[1:],np.linspace(0,1,len(P_))):cv2.line(O,tuple(int(v*8) for v in A),tuple(int(v*8) for v in B),float(koyu*(.75+.25*math.sin(u*9+j+sd))),kal,cv2.LINE_AA,3)
# kumaş tonu: siyah fotoğrafın yalnız ışık gölge bilgisi, açık gri kurşun kaleme
L_,w=cizgi(g,3);lo=np.log(w(G,2.2)+.03);b=w(lo,9)-w(lo,170);b=b/np.std(b[g>0]);b2=w(lo,26)-w(lo,300);b2=b2/np.std(b2[g>0])
d=cv2.distanceTransform(g,cv2.DIST_L2,5);t=.40-.115*np.clip(b,-2.2,2.2)-.085*np.clip(b2,-2,2)+.26*np.exp(-d/34);Yy=np.mgrid[:S_[0],:S_[1]][0]/S_[0]
t=np.clip(t+.05*(Yy-.4),.10,.92)*(g>0)
def dok(t,s):
    n1=yol(-38,20,1.25,s,S_);n2=yol(20,16,1.2,s+1,S_);tn=gur(s+2,S_,1.0);gr_=gur(s+3,S_,2.0);z=.55*n1+.25*n2+.42*tn+.22*gr_;return np.clip(t*(1+.36*z)+.045*z*(t>.05),0,1)
rb=bl(ts0.astype('f4'),3);X_=np.mgrid[:S_[0],:S_[1]][1];Y_=np.mgrid[:S_[0],:S_[1]][0];t=t*(1-rb)+rb*np.clip(.40+.17*np.sin(X_/4.3+.6*np.sin(Y_/60)),0,1);kk=lambda y0,g_:np.exp(-((Y_-q(0,y0)[1])/g_)**2)*ts0;t=np.clip(t+.42*kk(650,7)+.40*kk(705,16),0,.95)
I=dok(t,40)*bl(g.astype('f4'),1.2);L_=L_*(1-bl(cv2.dilate(ts0,np.ones((15,15))).astype('f4'),4)*.9)
def bez(P,n=60):
    P=[np.array(q(*p)) for p in P];u=np.linspace(0,1,n)[:,None];return P[0]*(1-u)+P[1]*u if len(P)==2 else P[0]*(1-u)**2+2*P[1]*u*(1-u)+P[2]*u*u
DZ=np.zeros(S_,'f4')
for j,Pq in enumerate(([(1174,530),(1255,524),(1338,531)],[(1174,530),(1150,565),(1143,612)],[(1338,531),(1360,565),(1366,612)],[(1143,612),(1143,632),(1144,648)],[(1366,612),(1366,632),(1364,648)],[(1158,330),(1140,368),(1112,398)],[(1355,332),(1385,370),(1422,402)],[(1144,650),(1255,656),(1368,650)],[(1204,316),(1250,350),(1275,322)],[(1275,322),(1310,350),(1352,320)],[(1078,672),(1105,680),(1140,672)],[(1366,680),(1400,686),(1432,672)])):
    egri(DZ,bez(Pq),6,.95,200+j,1.6,2)
    if j in(1,2,5,6):egri(DZ,bez(Pq)+(9,3),3,.6,230+j,.8)
DZ=bl(DZ,1.1);gl2=bl(np.roll(DZ,(10,6),(0,1)),9)*1.3
I=1-(1-I)*(1-L_*.82);I=1-(1-I)*(1-np.clip(DZ*.85+gl2*.45,0,1)*g)
for m,s,am in((el,7,.30),):
    Gx=G if s!=8 else cv2.medianBlur(np.uint8(G*255),31).astype('f4')/255
    L2,w2=cizgi(m,s,Gx,.8);t2=np.clip(am*(1.25-w2(Gx,5)/np.percentile(Gx[m>0],85)),0,.6)+(am*.25);if_=dok(np.where(m>0,t2,0),s+60)*bl(m.astype('f4'),1.2);I=np.where(cv2.dilate(m,np.ones((5,5)))*(1-g)>0,np.maximum(I*0,1-(1-if_)*(1-L2*.75)),I)
# boyun ve boş yüz
cx,cy=q(1258,206);nk=poly([(1222,240),(1296,240),(1300,262),(1290,290),(1270,322),(1256,322),(1235,300),(1220,268)])&(1-g);L3,_=cizgi(nk,12,np.full_like(G,.5));yy=(np.mgrid[:S_[0],:S_[1]][0]-q(0,258)[1])/(40*k);I=np.where(nk>0,1-(1-dok(np.where(nk>0,np.clip(.42-.22*yy,.08,.5),0),33))*(1-L3*.4),I)
def tuv(sz):return np.zeros(sz,'f4')
rx,ry=54*k,76*k;E=[(cx+rx*math.cos(v)*(1-.14*max(0,math.sin(v))**1.5),cy+ry*math.sin(v)) for v in np.linspace(1.2,1.2+2*math.pi+.15,200)]
em=np.zeros(S_,np.uint8);cv2.fillPoly(em,[np.int32(E)],1);Xn=(np.mgrid[:S_[0],:S_[1]][1]-cx)/rx;yn=(np.mgrid[:S_[0],:S_[1]][0]-cy)/ry;I=np.where(em>0,dok(np.where(em>0,np.clip(.03+.26*np.clip(Xn*.8+yn*.45-.18,0,1),0,1),0),21),I);O=tuv(S_);egri(O,E,4,.85,5,2.5,3);I=1-(1-I)*(1-bl(O,.8))
# ayakkabı: markasız, elde çizilmiş
Fz=1-cv2.imread('n2.jpg',0).astype('f4')/255
for (x0_,x1_),(hx,hw) in(((776,956),(1168,100)),((1212,1392),(1304,100))):
    p_=np.clip((Fz[3034:3268,x0_:x1_]-.02)*1.1,0,1);kz=hw*k/(x1_-x0_);p_=cv2.resize(p_,None,fx=kz,fy=kz,interpolation=cv2.INTER_CUBIC);xx=int(q(hx,0)[0]-p_.shape[1]/2);yy_=int(q(0,1180)[1]);p_=p_[:I.shape[0]-yy_];s_=np.s_[yy_:yy_+p_.shape[0],xx:xx+p_.shape[1]];I[s_]=np.where(g[s_]>0,I[s_],np.maximum(I[s_],p_))
I=np.clip(I,0,1);Image.fromarray(np.uint8(255*(1-I*.9))).save('n7f.png')
# ---- sayfa
P=np.zeros((H,W),'f4');sc_=2440/S_[0];f=cv2.resize(I,None,fx=sc_,fy=sc_,interpolation=cv2.INTER_AREA);x0=(W-f.shape[1])//2-15;y0=110;P[y0:y0+f.shape[0],x0:x0+f.shape[1]]=f
at=lambda x,y:(int(x0+q(x,y)[0]*sc_),int(y0+q(x,y)[1]*sc_))
O=tuv((H,W));K=tuv((H,W))   # K kahverengi mürekkep
fx=at(1240,1275)
def ok_(O,A,B,sd=0,kal=4,koyu=.9):
    A,B=np.array(A,'f4'),np.array(B,'f4');u=np.linspace(0,1,40)[:,None];egri(O,A+(B-A)*u,kal,koyu,sd,1.2);d=(B-A)/np.linalg.norm(B-A)
    n=np.array([-d[1],d[0]]);cv2.fillPoly(O,[np.int32(np.array([B,B-d*30+n*10,B-d*30-n*10])*8)],float(koyu),cv2.LINE_AA,3)
def det(src,r_src,C,R,hedef,sd,kutu=False):
    s=np.array(q(*src));z=R/r_src;M=np.float32([[z,0,R-s[0]*z],[0,z,R-s[1]*z]]);t_=cv2.warpAffine(I,M,(2*R,2*R),flags=cv2.INTER_CUBIC);Y,X=np.mgrid[:2*R,:2*R]
    m=np.clip(R-np.hypot(X-R+.5,Y-R+.5),0,1) if not kutu else np.ones((2*R,2*R),'f4');P[C[1]-R:C[1]+R,C[0]-R:C[0]+R]=P[C[1]-R:C[1]+R,C[0]-R:C[0]+R]*(1-m)+t_*m
    if kutu:B=[(C[0]-R,C[1]-R),(C[0]+R,C[1]-R),(C[0]+R,C[1]+R),(C[0]-R,C[1]+R),(C[0]-R,C[1]-R)];[egri(O,np.linspace(B[i],B[i+1],30),4,.9,sd+i,1.) for i in range(4)]
    else:egri(O,[(C[0]+R*math.cos(v),C[1]+R*math.sin(v)) for v in np.linspace(0,2*math.pi+.1,160)],5,.92,sd,1.6)
    h=np.array(at(*hedef),'f4');v=h-np.array(C);v/=np.linalg.norm(v);A=np.array(C)+v*R*(1.0 if not kutu else 1/max(abs(v[0]),abs(v[1])));ok_(O,A,h,sd)
det((1300,300),62*k,(325,395),245,(1222,318),3)
det((1345,560),62*k,(1840,640),225,(1372,560),4)
det((1108,690),52*k,(300,1130),205,(1085,640),5)
det((1190,1150),66*k,(1850,2090),225,(1330,1120),6,True)
# kalıp parçası kutusu
def kalip(X,Y):
    b=[(0,0),(430,0),(430,520),(0,520),(0,0)];[egri(O,np.linspace(np.array(b[i])+(X,Y),np.array(b[i+1])+(X,Y),30),4,.9,60+i,1.) for i in range(4)]
    L=[(60,440),(60,200)];u=np.linspace(0,1,40);kol=[(60+310*v,200-140*math.sin(v*math.pi)**1.15) for v in u];T=[(60,200)]+kol+[(370,200),(330,440),(100,440),(60,200)]
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(np.array(T)+(X,Y))],1);r_=np.s_[Y:Y+520,X:X+430];n=yol(-38,16,1.2,71,(520,430));P[r_]=np.where(m[r_]>0,np.clip(.20*(1+.4*n+.3*gur(5,(520,430),1.)),0,1),P[r_])
    T2=[];[T2.extend(np.linspace(T[i],T[i+1],12)) for i in range(len(T)-1)];egri(O,np.array(T2)+(X,Y),4,.9,66,1.2)
    ic=np.array(T2);o=ic.mean(0);ic=o+(ic-o)*.87+(X,Y)
    for i in range(0,len(ic)-3,5):egri(O,ic[i:i+3],3,.7,i,.4)
    ok_(O,(X+215,Y+250),(X+215,Y+120),70,3,.8);ok_(O,(X+215,Y+250),(X+215,Y+400),71,3,.8);ok_(O,(X+215,Y+300),(X+110,Y+300),72,3,.8);ok_(O,(X+215,Y+300),(X+320,Y+300),73,3,.8)
kalip(95,1520)
sayfa=np.ones((H,W,3),'f4')
S=2;im=Image.new('L',(W*S,H*S),0);dr=ImageDraw.Draw(im);im2=Image.new('L',(W*S,H*S),0);dk_=ImageDraw.Draw(im2)
def yz(t,x,y,b=78,d_=dk_,rot=0):
    fo=ImageFont.truetype('fonts/Caveat.ttf',b*S);fo.set_variation_by_axes([460])
    for i,s in enumerate(t.split('\n')):d_.text((x*S,(y+i*b*.95)*S),s,font=fo,fill=255,anchor='lm')
yz('geniş kapüşon,\nboynu sarar',95,725);yz('ribana manşet',115,1395);yz('kol kalıbı,\nbir çift kesilir',105,2110)
yz('kanguru cep',1690,930);yz('basic takım',1590,150,120);yz('hoodie ve eşofman',1594,240,72)
yz('Not: omuz dikişi kola\ndüşecek. Kol bol, manşet\ndar. Paça ayakkabının\nüstünde toplanacak.',1600,1395,60);yz('bol paça, dar bilek',1635,2375)
# küçük tekstil çizimleri (kahverengi)
def ig(X,Y):
    egri(K,np.linspace((X,Y),(X+250,Y-70),30),5,.8,81,.6);egri(K,[(X+215+22*math.cos(v),Y-60+7*math.sin(v)-.27*22*math.cos(v)) for v in np.linspace(0,6.4,40)],3,.8,82,.3)
    egri(K,[(X+215+u*150,Y-60+46*math.sin(u*7)*(.4+u)) for u in np.linspace(0,1,80)],3,.75,83,.8)
def mak(X,Y):
    for v in(0,120):egri(K,[(X+55*math.cos(t_),Y+v+15*math.sin(t_)) for t_ in np.linspace(0,6.5,60)],3,.8,84+v,.6)
    for sx in(-1,1):egri(K,np.linspace((X+sx*55,Y),(X+sx*55,Y+16),10),3,.8,86,.3);egri(K,np.linspace((X+sx*40,Y+16),(X+sx*40,Y+106),20),3,.8,87,.5)
    for i in range(9):egri(K,np.linspace((X-40,Y+24+i*10),(X+40,Y+18+i*10),20),3,.65,90+i,.5)
    egri(K,[(X+40+u*130,Y+70+30*math.sin(u*6)) for u in np.linspace(0,1,60)],3,.7,99,.8)
def dik(X,Y):
    for i in range(7):egri(K,np.linspace((X+i*42,Y),(X+i*42+26,Y),6),4,.8,100+i,.3)
    egri(K,[(X+i*21,Y+60+(16 if i%2 else -16)) for i in range(15)],4,.75,110,.5)
    for i in range(6):egri(K,[(X+i*48+22*math.cos(t_)*.9+20,Y+120+16*math.sin(t_)) for t_ in np.linspace(0,6.3,30)],3,.7,120+i,.4)
ig(1610,1255);mak(1950,1165);dik(105,2350);yz('düz, zikzak, zincir',105,2540,66)
yz('zaeegiyim.com.tr',1690,2480,70)
K=np.maximum(bl(K,.7),np.array(im2.resize((W,H),3)).astype('f4')/255);K=eg(K,9,60,1.2)*np.clip(.86+gur(8,(H,W),1.3)*.12+gur(7,(H,W),50)*.08,0,1)
gl=np.exp(-(((np.mgrid[:H,:W][1]-fx[0])/420.)**2+((np.mgrid[:H,:W][0]-fx[1]-20)/26.)**2))*.30;gn=yol(80,18,1.3,131,(H,W));P=np.maximum(P,np.clip(gl*(1+.45*gn+.3*gur(6,(H,W),1.)),0,1)*(P<.02))
ink=1-(1-P*.90)*(1-bl(O,.7)*.88)
pg=np.array([.995,.992,.985],'f4')*(1+gur(2,(H,W),1.1)*.006+gur(4,(H,W),260)*.004)[...,None];pg=pg*(1-ink[...,None])+np.array([.13,.13,.14],'f4')*ink[...,None];pg=pg*(1-K[...,None]*.88)+np.array([.47,.31,.17],'f4')*K[...,None]*.88
l=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');l=l.crop(l.point(lambda v:255*(v<128)).getbbox());l=l.resize((300,int(l.height*300/l.width)),Image.LANCZOS);v=(1-np.array(l).astype('f4')/255)[...,None]*.88;pg[2590:2590+l.height,W-95-300:W-95]=pg[2590:2590+l.height,W-95-300:W-95]*(1-v)+.13*v
o=Image.fromarray(np.uint8(pg.clip(0,1)*255+.5));o.save('n7.jpg',quality=96,subsampling=0);o.resize((1080,1380),3).save('n7k.jpg',quality=93)
