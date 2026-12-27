# 05 ZAEEARCHIVE: yıkanmış kumaşta çatlamış serigrafi, gece kelebeği. kullanım: GEN=2000 YUK=3000 archive.py cikti.jpg
from lib import *
K=N/2000;CX,CY=1000,1600
def P(*s):return np.concatenate([bez(q,60) for q in s])
def shape(pts,sx=1):
    m=np.zeros((M,N),'u1');p=np.c_[CX+sx*pts[:,0],CY+pts[:,1]]*K;poly(m,p);return m/255.
fw=P([(30,-70),(260,-330),(560,-520),(880,-500)],[(880,-500),(960,-470),(900,-330),(850,-250)],[(850,-250),(800,-150),(790,0),(690,130)],[(690,130),(480,90),(240,90),(40,70)])
hw=P([(40,0),(260,60),(520,60),(650,190)],[(650,190),(720,330),(610,470),(500,540)],[(500,540),(400,620),(430,760),(350,900)],[(350,900),(270,850),(300,690),(210,590)],[(210,590),(120,450),(60,300),(30,140)])
def main(out):
    ax=np.abs(X/K-CX);ay=Y/K-CY                                                       # ayna simetri
    F=np.maximum(shape(fw),shape(fw,-1));Hh=np.maximum(shape(hw),shape(hw,-1));dF,dH=sdf(F)/K,sdf(Hh)/K
    dF=dF+5*np.sin(np.arctan2(ay+100,ax)*44)*np.clip((ax-420)/300,0,1);F=aa(dF*K);Hh=Hh*(1-aa((dF+9)*K))
    ang=np.arctan2(ay+20,ax+1);rad=np.hypot(ax,ay+20)
    n1=noise(120*K,3,3)*.05
    fur=np.sin(ang*170+n1*30)*.5+.5                                                   # damar boyunca pul dokusu
    def wing(d,mg,k):
        t=.40+.34*np.clip(rad/800,0,1)+.20*(fur-.5)+n1
        for a,b,v in((mg[0],mg[1],.05),(mg[1],mg[1]+14,.95),(mg[2],mg[2]+16,.04),(mg[2]+16,mg[2]+30,.9)):t=np.where((d>a+8*np.sin(ang*k))&(d<b+8*np.sin(ang*k)),v,t)
        t=np.where(d<9,.98,t);return t
    tF=wing(dF,(26,52,104),52);tH=wing(dH,(22,44,92),44)
    V=np.zeros((M,N),'u1')                                                             # damarlar
    for sx in(1,-1):
        L=lambda p,w:blade(V,[((CX+sx*a)*K,(CY+b)*K) for a,b in p],w*K,.12,.6)
        for e,c in(((840,-440),(430,-380)),((850,-300),(450,-280)),((815,-180),(430,-190)),((790,-60),(420,-110)),((740,40),(380,-30)),((620,95),(300,30))):L([(50,-50),c,e],11)
        for e,c in(((640,220),(330,80)),((640,390),(330,160)),((540,500),(290,240)),((390,640),(230,330)),((345,850),(210,480)),((180,500),(110,260))):L([(45,40),c,e],10)
    v=V/255.;t=np.where(Hh>.5,tH,tF)*(1-v*.92)
    W=np.maximum(F,Hh);cr=np.zeros((M,N),'f4');mu=np.zeros((M,N),'f4');br=np.zeros((M,N),'f4');cl=np.zeros((M,N),'f4')
    solid=np.zeros((M,N),'f4')
    for ex,ey,r,W_ in((575,-215,118,F),(420,315,132,Hh)):                             # göz lekeleri
        q=np.hypot(ax-ex,(ay-ey)*1.06)/r
        cl=np.maximum(cl,aa((1-q)*r*K)*W_);mu=np.maximum(mu,((q<.90)&(q>.70))*1.);solid=np.maximum(solid,((q<.60)&(q>.50))*1.);br=np.maximum(br,(q<.40)*1.)
        solid=np.maximum(solid,(np.hypot(ax-ex-r*.12,ay-ey+r*.14)<r*.10)*1.)
    # taban bölgesi hardal
    base=np.clip(1-rad/330,0,1)*W
    a=np.radians(30);p=9.5*K;u=(X*np.cos(a)+Y*np.sin(a))/p;w_=(-X*np.sin(a)+Y*np.cos(a))/p;dot=(np.cos(2*np.pi*u)+np.cos(2*np.pi*w_))/4+.5
    ht=lambda t:np.clip((t-dot)*5+.5,0,1)
    # gövde
    body=np.zeros((M,N),'u1')
    th=np.hypot(ax/92,(ay+40)/135);ab=ax/(78*np.sqrt(np.clip(1-((ay-250)/290)**2,0,1))+.01);inb=((th<1)|((ab<1)&(ay>40)&(ay<538)))
    fz=noise(5*K,9,2)*.10;tb=np.where(th<1,.95-.75*th**2+fz,(.92-.70*ab**2)*(np.sin(ay/11.5)>-.72)+fz);bd=sdf(inb.astype('f4'))/K+fz*40
    A=np.zeros((M,N),'u1')                                                             # tüylü antenler
    for sx in(1,-1):
        c=bez([(30,-165),(70,-330),(190,-420),(330,-470)],46)
        for i in range(1,46):
            d=c[i]-c[i-1];d/=np.linalg.norm(d);nn=np.array([-d[1],d[0]]);l=62*np.sin(np.pi*min(1,.12+i/46*.9))**.7
            for s in(1,-1):
                e=c[i]+nn*s*l+d*l*.55;blade(A,[((CX+sx*c[i][0])*K,(CY+c[i][1])*K),((CX+sx*e[0])*K,(CY+e[1])*K)],7*K,.2,.5,8)
        blade(A,[((CX+sx*a)*K,(CY+b)*K) for a,b in((30,-165),(70,-330),(190,-420),(330,-470))],17*K,.15,.6)
    A=A/255.
    cream=ht(np.clip(t,0,1))*W*(1-cl)*(1-aa((bd+12)*K));cream=np.maximum(cream,solid*cl);cream=np.maximum(cream,ht(tb)*aa(bd*K));
    mus=np.maximum(mu*cl,ht(base*1.25)*W*(1-cl)*(1-cream)*(1-aa((bd+12)*K)));bri=br*cl
    # harfler: kemerli, içi çizgili özel kesim
    g=[]
    for i,c in enumerate('ZAEE'):
        z=cv2.resize(glyph(c,'league-gothic',900),(430,1200),interpolation=cv2.INTER_AREA);g+=[z,np.zeros((1200,58),'u1')]
    g=np.concatenate(g[:-1],1);z=envelope(g,lambda u:(225+275*(2*u-1)**2)*K,lambda u:(1105-35*np.abs(2*u-1)**1.7)*K,130*K,1870*K)
    dz=sdf(z)/K;inl=((dz>21)&(dz<28))*1.;ZT=aa(dz*K)*(1-inl)
    g=glyph('ARCHIVE','bowlby-one',600,.05);q=envelope(g,lambda u:(2530-70*(2*u-1)**2)*K,lambda u:(2800-120*(2*u-1)**2)*K,250*K,1750*K);dq=sdf(q)/K
    # kelebek yazının önünde: kontur boşluğu
    sil=np.maximum.reduce([W,aa(bd*K),A]);ds=sdf(sil)/K;ko=aa((ds+15)*K);ZT=ZT*(1-ko);Q=aa(dq*K)*(1-ko)
    # baskı aşınması: ince çatlak ağı + yıkanma kaybı
    def wear(seed,amt):
        r=rng(seed);n=int(26000*M/N/1.5);Pp=r.uniform((0,0),(N,M),(n,2));qx=np.c_[(X+noise(50*K,seed,3)*9*K).ravel(),(Y+noise(50*K,seed+1,3)*9*K).ravel()]
        D,_=cKDTree(Pp).query(qx,k=2);e=((D[:,1]-D[:,0])/K).reshape(M,N);zone=noise(420*K,seed+2,4);w=np.clip(1.6*zone+.5+amt,0,3.4)
        return aa((e-w)*K,1.6)*(1-aa((noise(6*K,seed+4,2)-2.25+.45*np.clip(zone,0,2))*3,1))*(1-.16*np.clip(noise(2.5*K,seed+6,1),0,1))
    w1,w2,w3=wear(11,.0),wear(41,-.05),wear(77,-.25)
    fold=noise(1300*K,21,2);fl,_=light(gf(fold,60*K)*60*K,-40,52)
    knit=np.sin(X*np.pi/(2.6*K))*np.sin((Y+np.abs((X/K%5.2)-2.6)*K)*np.pi/(2.6*K));wash=noise(380*K,2,5)*.05+noise(40*K,7,3)*.03
    cl0=hx('#33415A');im=np.clip(cl0*((.60+.52*fl)*(1+wash+.06*knit+.05*noise(3*K,5,1)))[...,None],0,1);tex=(1+.05*knit)*(.70+.36*fl)
    for ink,c,w in((Q,'#E4572E',w3),(ZT,'#F1E3C6',w1),(cream,'#F1E3C6',w2),(mus,'#E9A63A',w2),(bri,'#E4572E',w2),(A,'#F1E3C6',w2)):
        im=mix(im,np.clip(hx(c)*tex[...,None],0,1),np.clip(ink,0,1)*w*.95)
    im=cv2.resize(np.clip(im,0,1).astype('f4'),(2000,3000),interpolation=cv2.INTER_AREA);im+=rng(9).normal(0,.010,(3000,2000,1));Image.fromarray((np.clip(im,0,1)*255).astype('u1')).save(out,quality=93)
main(sys.argv[1])
