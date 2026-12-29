# Sokak serisi, ikinci parti
import sys
from s import *
from d import bloom,star
I3=lambda e,xs,cs:np.stack([np.interp(e,xs,[hx(c)[i] for c in cs]) for i in range(3)],-1).astype('f4')
def soft(m,r,q=8):return cv2.resize(gf(cv2.resize(m,(W//q,H//q),interpolation=cv2.INTER_AREA),r/q),(W,H))
def yuv(m,r=3):return aa(gf(m,r)-.5,.35)
def krom(m,xs,cs,bev=40,k=.45,sm_=4,wob=.12,seed=1,rot=0):
    d=sdf(m);h=gf(np.clip(d,0,bev)*1.05+inflate(m)*k,sm_);n=normal(h,.95);return I3(np.clip(chrome(n,seed,wob,rot),0,1.2),xs,cs)*(1-.5*aa(d)*(1-aa(d-3)))[...,None],aa(d),n
def kenar(m,c,bw=20,ad=8.,seed=2):
    b=m>.5;D=edt(~b);Di=edt(b);cs,_=cv2.findContours(b.astype('u1'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);S=np.zeros((H,W),'f4');E=np.ones((H,W),bool);o=0
    for q in cs:
        q=q[:,0]
        if len(q)<40:continue
        f=np.c_[gf(q[:,0].astype('f4'),4,mode='wrap'),gf(q[:,1].astype('f4'),4,mode='wrap')];S[q[:,1],q[:,0]]=np.r_[0,np.cumsum(np.hypot(*np.diff(f,axis=0).T))]+o;E[q[:,1],q[:,0]]=False;o=S[q[-1,1],q[-1,0]]+30
    _,(jy,jx)=edt(E,return_indices=True);return S[jy,jx],np.where(b,-Di,D).astype('f4')
def yay(t,cy,k,hw):
    """orta yüksek kemer"""
    x=(X-1200)/hw;return warp(t,X,Y+k*(1-x*x))
# 37 kravat desenli bandana, gotik
def paisley(T=1000):
    a=np.zeros((T,T),'u1');s=16
    def pl(P,w,cl=False,v=255):
        for ox in(-T,0,T):
            for oy in(-T,0,T):cv2.polylines(a,[np.round((P+[ox,oy])*s).astype(np.int32)],cl,v,w,cv2.LINE_AA,4)
    def fl(P,v):
        for ox in(-T,0,T):
            for oy in(-T,0,T):cv2.fillPoly(a,[np.round((P+[ox,oy])*s).astype(np.int32)],v,cv2.LINE_AA,4)
    def dot(p,r,v=255):
        t=np.linspace(0,2*np.pi,24);fl(np.c_[np.cos(t),np.sin(t)]*r+p,v)
    B=spline([(0,-150),(50,-190),(92,-150),(80,-80),(98,0),(92,85),(30,140),(-50,130),(-98,60),(-88,-30),(-40,-95),(0,-150)],16)
    def bot(c,k,an,fx=1):
        ca,sa=np.cos(an),np.sin(an);R=np.array([[ca,sa],[-sa,ca]]);g=lambda P:(np.asarray(P,float)*[fx*k,k])@R+c;cc=np.array([0,30.])
        for i in range(0,len(B),7):
            v=(B[i]-cc);dot(g(cc+v*1.17),6.2*k)
        fl(g(B),255);fl(g(cc+(B-cc)*.88),0);pl(g(cc+(B-cc)*.74),max(2,int(5*k)),True)
        for i in range(3,len(B),13):dot(g(cc+(B[i]-cc)*.59),6*k)
        t=np.linspace(0,2*np.pi,90);f=36*(1+.32*np.cos(6*t));fl(g(np.c_[np.cos(t)*f,np.sin(t)*f+48]),255);dot(g([0,48]),11*k,0);pl(g(spline([(0,0),(12,-40),(34,-70),(40,-110)],10)),max(2,int(7*k)));dot(g([10,-52]),8*k);dot(g([52,-72]),7*k)
    def cic(c,r):
        t=np.linspace(0,2*np.pi,160);f=r*(.72+.28*np.abs(np.cos(4*t)));P=np.c_[np.cos(t)*f,np.sin(t)*f]+c;fl(P,255);dot(c,r*.40,0);dot(c,r*.22)
        for q in range(8):dot(np.array(c)+np.array([np.cos(q*np.pi/4+.39),np.sin(q*np.pi/4+.39)])*r*1.25,r*.12)
    bot((250,270),1.25,.4);bot((750,300),1.1,2.6,-1);bot((270,760),1.1,-2.4,-1);bot((760,770),1.28,.9)
    for c,r in(((500,500),62),((5,5),62),((500,30),40),((12,500),40),((515,975),30),((505,250),26),((500,760),28)):cic(c,r)
    r=np.random.default_rng(4);A=edt(a<40)
    for p in r.uniform(0,T,(4000,2)):
        x,y=p.astype(int)
        if edt is not None and A[y,x]>16:dot(p,6);A[max(0,y-30):y+30,max(0,x-30):x+30]=0
    return a
def bandana():
    m=np.zeros((H,W),'f4')
    m=put(text('ZAEE','germania-one',900,.02),1200,1500,2040,1080,0);m=yuv(grow(m,8),4);P=paisley().astype('f4')/255
    fx=noise(420,3,2)*26;fy=noise(420,4,2)*26;u=((X+fx)*.94+(Y+fy)*.34);v=((Y+fy)*.94-(X+fx)*.34);pt=cv2.remap(P,(np.mod(u*1.12,999)).astype('f4'),(np.mod(v*1.12,999)).astype('f4'),cv2.INTER_LINEAR)
    pt=pt*np.clip(1.0-.16*np.abs(noise(6,5,2)),.5,1);C=hx('#0E2A63')+(hx('#E9E4D6')-hx('#0E2A63'))*pt[...,None];wv=1+.10*np.sin(u*2*np.pi/6.5)*np.sin(v*2*np.pi/6.5)+.05*noise(3,6)
    f=noise(190,7,2,1.6)*17+noise(70,8,2)*5;n=normal(gf(f,5),1.3);L=.62+.52*np.clip(n@np.array([-.45,-.6,.66]),0,1);C=C*(wv*L)[...,None]
    s,ds=kenar(m,None);al=aa(-ds);C=C*(1-.45*np.exp(-((ds+34)/3.)**2))[...,None];ph=(s/30)%1;dk=aa((.30-np.abs(ph-.5))*30)*aa(5-np.abs(ds+22));C=over(C,hx('#F3EEDF')*(.8+.2*np.cos((ds+22)/4))[...,None],dk);C=C*(.72+.28*np.clip(-ds/14,0,1))[...,None]
    im=black(31,'#0C0C0D',.12);sh=soft(np.roll(m,(30,20),(0,1)),26);im=im*(1-.7*sh[...,None]);return over(im,C,al)
# 38 mor krom sokak imzası
def tag():
    m=put(text('Zaee','permanent-marker',900,-.03),1200,1380,1950,900,-8);m=put(text('ZAEE','sedgwick-ave-display',900,-.02),1200,1370,2040,980,-9)
    m=grow(m,12);ta=lambda t:np.clip(1.15-t,0,1)**.6
    m=blade(spline([(2080,1700),(1700,1850),(1150,1930),(620,2060),(420,2230),(620,2290),(1100,2150),(1780,2030)],50),66,m,lambda t:np.clip(np.sin(np.pi*np.clip(t*.93+.05,0,1)),0,1)**.55)
    for x,y0,y1,w in((560,1700,2010,20),(1010,1650,1880,17),(1560,1500,1800,20),(1330,2090,2340,16)):
        m=blade(np.c_[np.full(80,x),np.linspace(y0,y1,80)],w,m,lambda t:np.ones_like(t));m=np.maximum(m,aa(w*.72-np.hypot(X-x,(Y-y1)*.8)))
    m=yuv(m,4);C,a,n=krom(m,[0,.12,.35,.6,.85,1.15],['#0A0214','#2A0A5E','#6A28D8','#A974FF','#E3CCFF','#FFFFFF'],30,.55,4,.14,3)
    im=black(41,'#09080C',.12);im=im+hx('#6A28D8')*(soft(m,170)*.35)[...,None];im=over(im,C,a);im=bloom(im,.25,.84,hx('#DCC4FF'));return star(star(im,430,1050,250,.8,20),1930,1010,180,.6,20)
# 39 altın gotik
def altin():
    m=put(text('Zaee','manufacturing-consent',900,.0),1200,1420,2000,1050);m=grow(m,9)
    tp=lambda t:np.clip(np.sin(np.pi*t),0,1)**.9
    m=blade(bez([(250,2140),(800,2020),(1600,2020),(2150,2140)],300),46,m,tp)
    for s in(-1,1):
        for q,w in(([(1200,2045),(1200+s*150,2220),(1200+s*380,2210),(1200+s*480,2090)],34),([(1200,2050),(1200+s*60,2170),(1200+s*30,2290),(1200,2400)],36)):m=blade(bez(q,200),w,m,lambda t:np.clip(1-t,0,1)**.8+.02)
    m=np.maximum(m,aa((62-np.abs(X-1200)-np.abs(Y-2060)*.75)));m=yuv(m,3)
    C,a,n=krom(m,[0,.10,.30,.55,.8,1.15],['#120700','#4A2204','#A9660F','#E8AE33','#FFE28A','#FFFBE6'],34,.40,3.6,.10,2)
    im=black(51,'#0B0A08',.12);im=im+hx('#A9660F')*(soft(m,150)*.20)[...,None];im=over(im,C,a);im=bloom(im,.20,.86,hx('#FFE9A8'));return star(star(im,372,1130,260,.8,8,hx('#FFF0C0')),1850,1690,170,.6,8,hx('#FFF0C0'))
# 40 beyzbol yazısı, eski baskı
def kuyruk():
    m=put(text('Zaee','yellowtail',900,0),1200,1270,1960,1000,-8)
    k=np.r_[bez([(2090,1560),(1500,1730),(900,1850),(330,1930)],200),bez([(330,1930),(400,2000),(500,2050),(620,2085)],80),bez([(620,2085),(1150,2030),(1700,1890),(2150,1700)],200),bez([(2150,1700),(2160,1640),(2140,1580),(2090,1560)],60)]
    a=np.zeros((H,W),'u1');cv2.fillPoly(a,[np.round(k*16).astype(np.int32)],255,cv2.LINE_AA,4);kq=a/255.;kq=kq.astype('f4')
    t=grow(m,8);al=np.maximum(t,kq);cream,mavi,kir=hx('#EFE6CF'),hx('#1F4FA8'),hx('#D2342B');C=np.zeros((H,W,3),'f4');dis=grow(al,46);C=over(C,cream,dis);C=over(C,mavi,grow(al,28));C=over(C,cream,t*1.);C=over(C,mavi,grow(kq,-6)*(1-grow(m,30)));C=over(C,mavi,grow(m,30)*(1-0*t));C=over(C,cream,t);C=over(C,kir,grow(m,-7));
    g=text('ANKARA STREETWEAR','krona-one',400,.10);yz=put(g,1275,1893,1120,None,-12.5);C=over(C,cream,yz)
    k_,l=crackp(61,.55);f=worn(62,-.05,2.2,9);return over(black(63,'#0B0B0D',.12),C*l[...,None]*(1+.06*noise(150,8,2))[...,None]*.95,dis*k_*f)
# 41 doksanlar airbrush
def airbrush():
    m=put(text('Zaee','lobster',900,0),1200,1470,1980,1080,-7);m=grow(m,10);d=sdf(m);yy=(Y-1470+(X-1200)*np.tan(np.radians(7)))/520
    tz=.045*noise(1.6,3);w=.05*np.sin(X/170)+.03*np.sin(X/61);v=np.clip(yy+w+tz*.8,-1.1,1.1)
    C=I3(v,[-1.1,-.62,-.25,.02,.05,.30,.62,1.1],['#FFF7C8','#FFD23B','#FF7A1F','#C2185B','#24104F','#1F4FD8','#35D0F2','#F2FFFF'])
    n=normal(gf(inflate(m)*1.2,7),1.);L=n@np.array([-.45,-.68,.58]);C=C+(1-C)*np.clip(sm(L,.86,1.)*.9+tz,0,1)[...,None];C=C*(1-.55*sm(-L,-.1,.55)*1)[...,None]
    C=C+(1-C)*(np.exp(-((d-24)/5.)**2)*sm(L,.3,.8)*.8)[...,None]
    im=black(71,'#08080B',.12);fog=np.clip(soft(m,120)*.95+0*Y,0,1)*np.clip(1+.35*noise(1.7,5),0,2);im=im+(hx('#E0218A')*sm(-yy+noise(300,6,2)*.2,-.4,.6)[...,None]+hx('#157BE0')*sm(yy,-.3,.6)[...,None])*(fog*.42)[...,None]
    im=over(im,hx('#05040C'),aa(d+34,9)*.96);im=over(im,hx('#FFFFFF'),aa(d+13,2.5));im=over(im,hx('#05040C'),aa(d+3));im=over(im,C,aa(d-3,2))
    for x,y,r,k in((420,1130,340,1.),(1985,1190,240,.8),(1300,1900,190,.6)):im=star(im,x,y,r,k,0);im=im+(.35*k*np.exp(-(np.hypot(X-x,Y-y)/(r*.22))**2))[...,None]
    return im
# 42 siyah lateks, kırmızı kenar ışığı
def lateks():
    m=put(text('ZAEE','chango',900,-.035),1200,1480,2060,1000);x=(X-1200)/1030;m=warp(m,X,1480+(Y-1480)/(1.22-.38*(1-x*x)));m=yuv(grow(m,4),9)
    h=gf(inflate(m)*1.5+noise(90,3,2)*1.2,5);n=normal(h,1.);nx,ny,nz=n[...,0],n[...,1],n[...,2];rx,ry=2*nz*nx,-2*nz*ny
    w=.03*noise(200,4,2);C=np.ones((H,W,3),'f4')*hx('#08080A');bx=lambda u,a,b,s=.03:sm(u,a-s,a+s)*(1-sm(u,b-s,b+s))
    pen=bx(rx+w,-.62,-.18)*bx(ry+w,.42,.86);pen*=1-.85*bx(rx+w,-.43,-.40,.008);C=C+pen[...,None]*.95;C=C+(bx(rx,.28,.50)*bx(ry+w,.55,.80)*.35)[...,None]
    fr=np.clip(1-nz,0,1)**2.2;C=C+hx('#FF1626')*(fr*sm(nx*.8+ny*.5,.05,.75)*2.4)[...,None]+hx('#8FA6C8')*(fr*sm(-nx*.8-ny*.3,.2,.8)*.8)[...,None];C=C+hx('#FF1626')*(bx(ry,-.95,-.72,.05)*.35)[...,None]
    im=black(81,'#0B0A0B',.10);im=im+hx('#C00A18')*(soft(np.roll(m,(50,60),(0,1)),130)*.42)[...,None];im=over(im,C,aa(sdf(m)));return bloom(im,.22,.8,hx('#FFD8D8'))
# 43 dallı metal logosu, tek mürekkep
def metal():
    m=put(text('ZAEE','new-rocker',900,-.05),1200,1450,1330,800);x=(X-1200)/665;m=warp(m,X,1450+(Y-1450)/(.86+.34*np.abs(x)**1.6));m=grow(m,5);r=np.random.default_rng(int(__import__('os').environ.get('T',12)));tp=lambda t:np.clip(1-t,0,1)**.8+.01;L=[]
    def dal(x,y,a,l,w,k):
        n=7;P=[(x,y)];b=r.normal(0,.10)
        for i in range(n):a+=b+r.normal(0,.13);x+=np.cos(a)*l/n;y+=np.sin(a)*l/n;P.append((x,y))
        L.append((P,w))
        if k:
            for i in r.choice(np.arange(1,n-1),3 if k>1 else 2,False):dal(*P[i],a+r.choice([-1,1])*r.uniform(.45,.95),l*r.uniform(.38,.62),w*.55,k-1)
    for x0,y0,a,l,w in((640,1130,-2.6,560,50),(640,1770,2.6,560,50),(740,1110,-1.9,520,42),(740,1790,1.95,560,42),(1000,1700,1.66,620,40),(1010,1230,-1.62,420,34)):dal(x0,y0,a,l,w,2)
    for P,w in L:
        P=np.array(P);P[:,0]=np.where(P[:,0]<600,600-(600-P[:,0])*.82,P[:,0]);C=spline(P,14);m=blade(C,w,m,tp);C=C.copy();C[:,0]=2400-C[:,0];m=blade(C,w,m,tp)
    m=aa(gf(m,2)-.45,.4);e=noise(5,3,2);m=aa(sdf(m)+e*1.1,1.5)*worn(91,-.25,1.5,8);return over(black(92,'#0B0B0B',.14),hx('#E7E2D6')*(1+.03*noise(5,4))[...,None],m)
# 44 yanardöner folyo
def holo():
    m=put(text('ZAEE','unbounded',900,-.055),1200,1500,2060,980);x=(X-1200)/1030;m=warp(m,X+90*(Y-1500)/500*-1*-1,1500+(Y-1500)/(1+.0*x));m=warp(m,1200+(X-1200)/.90,1500+(Y-1500)/.90);m=yuv(m,10)
    d=sdf(m);h=gf(np.clip(d,0,60)*.9+inflate(m)*.55+noise(170,3,2)*17*np.clip(d/60,0,1),7);n=normal(h,1.);e=np.clip(chrome(n,3,.16),0,1.2);t=n[...,0]*1.5-n[...,1]*1.15+X/1500+Y/2400+.12*noise(260,5,2)
    R=np.stack([.5+.5*np.cos(2*np.pi*(t*1.25+p)) for p in(0,.33,.67)],-1);R=.12+.88*R;C=R*(.30+.80*e)[...,None]+np.clip(e-.80,0,1)[...,None]*.9;C=C*(1-.4*np.exp(-((d-3)/3)**2))[...,None]
    im=black(101,'#09090B',.10);im=im+R*(soft(m,150)*.10)[...,None];im=over(im,C,aa(d));im=bloom(im,.24,.86);return star(star(im,500,1130,230,.7,30),1880,1880,200,.6,30)
# 45 ham kot, söküp bırakılmış kenar
def kot():
    m=np.zeros((H,W),'f4')
    for c,cx,r in(('Z',440,-4),('A',970,3),('E',1490,-2),('E',1970,4)):m=put(text(c,'bowlby-one',900),cx,1500+r*6,430 if c!='A' else 520,960,r,m)
    m=yuv(m,4);s,ds=kenar(m,None);al=aa(-ds);g=(X+Y*1.0+noise(60,3)*1.2)/9.;tw=.5+.5*np.sin(2*np.pi*g);slub=noise(3.2,4,1,26)*.5+noise(9,5,1,30)*.4
    fade=np.clip(.40*noise(240,6,3)+.34+.45*np.exp(-((ds+26)/15)**2)-.18*np.exp(-((ds+75)/24)**2),0,1);a=np.clip(.10+.42*tw*(.7+.3*fade)+.13*slub+.42*fade-.12,0,1);C=I3(a,[0,.3,.6,1],['#0D1830','#1F3A68','#5C80B0','#D5DEE6'])
    for o in(34,):
        ph=(s/27+o*.013)%1;q=np.abs(ph-.5);dk=aa((.38-q)*27)*aa(5.4-np.abs(ds+o+noise(40,7)*.6));C=C*(1-.35*np.exp(-((ds+o-4)/7.)**2))[...,None];C=over(C,hx('#DB8A2C')*(.62+.5*np.sqrt(np.clip(1-((ds+o)/6)**2,0,1))+.1*np.sin(ds+s*.8))[...,None],dk)
    r=np.random.default_rng(8);F=np.zeros((H,W),'u1');ys,xs=np.where(np.abs(ds)<1.2);gy,gx=np.gradient(gf(ds,5));k=r.integers(0,len(ys),5200)
    for i in k:
        x,y=xs[i],ys[i];b=np.arctan2(gy[y,x],gx[y,x])+r.normal(0,.35);l=r.gamma(3.,7.5);c=r.normal(0,.5);t=np.linspace(-.35,1,10);P=np.c_[x+np.cos(b+c*t)*l*t,y+np.sin(b+c*t)*l*t];cv2.polylines(F,[np.round(P*16).astype(np.int32)],False,int(r.uniform(110,255)),2 if r.random()<.45 else 1,cv2.LINE_AA,4)
    F=F/255.;im=black(111,'#0C0C0C',.12);sh=soft(np.roll(np.maximum(m,F),(26,16),(0,1)),20);im=im*(1-.7*sh[...,None]);im=over(im,C*(.75+.25*np.clip(-ds/20,0,1))[...,None]*(1+.05*noise(3,9))[...,None],al);return over(im,hx('#CBD6E2')[None,None]*(.55+.45*F)[...,None],np.clip(F*1.1,0,1))
# 46 yarış yazısı
def yaris():
    g=text('ZAEE','krona-one',900,-.04);m=put(g,1200,1500,1780,640);m=warp(m,X+(Y-1500)*.42,Y);m=grow(m,12);d=sdf(m);y=(Y-1500)/330
    # sola uzayan hız çizgileri
    al=grow(m,40);L=np.zeros((H,W),'f4')
    for i,yy in enumerate(np.linspace(1235,1765,9)):
        x0=560-(yy-1500)*.42;l=[330,480,260,560,400,520,300,450,240][i];q=np.array([[x0-l,yy+4],[x0+160,yy-15],[x0+160,yy+15]]);a=np.zeros((H,W),'u1');cv2.fillPoly(a,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4);L=np.maximum(L,a/255.)
    L*=aa(-(d+40))*(X+(Y-1500)*.42<545);C=np.zeros((H,W,3),'f4');yel,org,red,wh=hx('#FFD21F'),hx('#FF6A13'),hx('#D90F1E'),hx('#F4EFE4')
    C=over(C,org,np.maximum(L,0));C=over(C,wh,al);C=over(C,hx('#0D0D10'),grow(m,28));C=over(C,red,grow(m,15));C=over(C,hx('#0D0D10'),grow(m,3))
    fi=I3(np.clip(y,-1,1),[-1,-.05,-.04,1],['#FFD21F','#FF8A17','#D90F1E','#8E0713']);C=over(C,fi,grow(m,-3));C=over(C,wh,grow(m,-3)*aa(4-np.abs(Y-1487)))
    st=((X+(Y-1500)*.42)/1.)%1;tot=np.maximum(al,L);a2=put(text('ANKARA','krona-one',500,.34),1300,1985,1180,None);a2=warp(a2,X+(Y-1500)*.42-120,Y);C=over(C,wh,a2);tot=np.maximum(tot,a2)
    k_,l=crackp(121,.45);f=worn(122,.02,1.,10);return over(black(123,'#0A0A0B',.12),C*l[...,None],tot*k_*f)
# 47 akan asit yeşili
def asit():
    m=np.zeros((H,W),'f4')
    for c,x,w in(('Z',430,470),('A',950,520),('E',1470,430),('E',1950,430)):m=put(text(c,'bowlby-one',900),x,1210,w,860,0,m)
    m=yuv(m,16);r=np.random.default_rng(6);m=grow(m,10);col=(m>.5)
    for x,l,w in((290,480,54),(420,240,40),(570,760,60),(780,560,54),(1120,340,46),(1330,260,40),(1470,860,62),(1610,440,48),(1820,600,54),(1960,250,40),(2090,480,50)):
        ys=np.where(col[:,x])[0]
        if len(ys)==0:continue
        y0=ys.max()-60;t=np.linspace(0,1,200);y1=y0+l;m=blade(np.c_[x+5*np.sin(t*5),y0+(y1-y0)*t],w*2.2,m,lambda t:.42+.58*np.clip(1-t*5,0,1)**2);m=np.maximum(m,aa(w*.72-np.hypot(X-x-5*np.sin(5),(Y-y1)*np.where(Y<y1,.55,.95))))
    m=yuv(m,9);d=sdf(m);h=gf(inflate(m)*1.35,4);n=normal(h,1.);rr=2*n[...,2:3]*n;u,v=rr[...,0],-rr[...,1];wn=.03*noise(150,3,2)
    C=I3(np.clip(n[...,2]*.75+.25*v,0,1),[0,.35,.7,1],['#0D2B02','#2F7D06','#7BE012','#C8FF3A']);C=C+hx('#D8FF60')*(np.exp(-((v+.70)/.17)**2)*.65)[...,None];hl=sm(v+wn,.48,.56)*(1-sm(v+wn,.82,.88))*sm(-u,-.55,-.35);C=C+(1-C)*(hl*.9)[...,None];C=C+(spec(n,(-.35,-.62,.7),220)*1.3)[...,None];C=C*(1-.5*np.exp(-((d-5)/7)**2))[...,None]
    im=black(131,'#080A07',.12);im=im+hx('#59C70A')*(soft(m,140)*.30)[...,None];im=over(im,C,aa(d));return bloom(im,.16,.88,hx('#E8FFB0'))
# 48 leopar kürk, krom çerçeve
def leopar():
    m=put(text('Zaee','shrikhand',900,-.01),1200,1500,1960,1120,-6);m=yuv(m,4);d=sdf(m);r=np.random.default_rng(9)
    a,i=vor(118,140,.55);q=r.random(i.max()+1);fx=noise(9,3)*4;R=a+noise(24,4,2)*5;ring=aa(R-17)*(1-aa(R-39));an=noise(50,5,2);ring*=aa((an+.75)*5);ic=aa(R-39);C=np.ones((H,W,3),'f4')*hx('#E9A9C6');C=C*(1+.05*noise(200,6,2))[...,None];C=over(C,hx('#D0518F'),ic);C=over(C,hx('#1A0C14'),ring)
    fl=noise(3.,7,1,9)*.6+noise(2,8,1,7)*.5;C=warp3(C,fl);C=C*(1+.17*fl)[...,None];n=normal(gf(inflate(m),6),.9);L=n@np.array([-.42,-.62,.66]);C=C*(.35+.85*np.clip(L,0,1))[...,None]
    ds=gf(d,3.);b1=np.clip(grow(m,40)-grow(m,1),0,1);z=np.clip(1-((ds+20)/20)**2,0,1);h=gf(np.sqrt(z)*21,3.);e=chrome(normal(h,1.),4,.10);K=np.stack([e*1.0,e*.96,e*.99],-1)
    im=black(141,'#0A090A',.12);im=im+hx('#D0518F')*(soft(m,150)*.20)[...,None];sh=gf(np.roll(b1,(16,10),(0,1)),10)*m;im=over(im,C*(1-.55*sh)[...,None],aa(d));im=over(im,K,aa(20-np.abs(d+20)));im=bloom(im,.22,.86);return star(star(im,520,1060,230,.8),1950,1880,190,.6)
def warp3(C,f):
    mx,my=(X+f*1.5).astype('f4'),(Y+f*9).astype('f4');return cv2.remap(C.astype('f4'),mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
# 49 çatlaklarından lav sızan kaya
def lav():
    m=put(text('ZAEE','pirata-one',900,.01),1200,1480,1960,1330);m=grow(m,6);d=sdf(m+0);m=aa(d+noise(26,3,3)*3.2+noise(8,4)*1.2);d=sdf(m);a,i=vor(150,151,1.3);b,j=vor(52,152,1.2);z=noise(300,5,2);r=np.random.default_rng(3)
    h=np.minimum(a,26)*1.4+np.minimum(b,9)*1.2+noise(40,6,4)*4.5+r.normal(0,9,i.max()+1)[i]*sm(a,0,30)+np.clip(d,0,50)*.8;n=normal(gf(h,1.6),.6);L=np.clip(n@np.array([-.5,-.62,.6]),0,1);C=hx('#2A2524')*(.18+1.35*L**1.4)[...,None]*(1+.10*noise(4,7,2))[...,None]
    T=np.maximum(1-a/(9+4*z).clip(3,18),.72*(1-b/(4.2+3.2*z).clip(.4,11)));T=np.clip(T,0,1)*np.clip(d/7,0,1);g1=soft(T*m,26,4);T2=T+g1*.55
    E_=I3(np.clip(T2,0,1.2),[0,.12,.35,.6,.85,1.2],['#000000','#3A0500','#C22A02','#FF7A0A','#FFC93C','#FFF6CC']);im=black(153,'#090808',.12);im=im+hx('#FF4A08')*(soft(T*m,150)*.9)[...,None];im=over(im,C,m);im=im+E_*m[...,None];r2=np.random.default_rng(5)
    for q in range(150):
        x,y=r2.uniform(150,2250),r2.uniform(500,2300);s=r2.gamma(2,1.3)+.8;y0,y1,x0,x1=int(y-120),int(y+120),int(x-120),int(x+120);D=np.hypot(X[y0:y1,x0:x1]-x,(Y[y0:y1,x0:x1]-y));im[y0:y1,x0:x1]+=(aa(s-D)*.9+.18*np.exp(-(D/(s*4))**2))[...,None]*hx('#FF7A1A')
    return bloom(im,.35,.75,hx('#FFB060'))
# 50 üst üste basılmış afiş
def tekrar():
    g=text('ZAEE','league-gothic',900,.0);im=black(161,'#0B0B0B',.14);r=np.random.default_rng(2);A_=np.zeros((H,W),'f4');K=np.zeros((H,W),'f4')
    hs=[150,215,300,560,300,215,150];y=1500-(sum(hs)+6*34)/2
    for i,h in enumerate(hs):
        t=put(g,1200,y+h/2,1900,h);s=abs(i-3);sh=np.where(r.random(400)[(Y/ r.integers(18,34)).astype(int)]<.10*s,r.normal(0,60*s,400)[(Y/26).astype(int)],0);t=warp(t,X+sh,Y);th=.98-.21*s
        c,q=np.cos(.5),np.sin(.5);p=13.;u,v=(X*c+Y*q)/p,(-X*q+Y*c)/p;ht=.5+.25*(np.cos(2*np.pi*u)+np.cos(2*np.pi*v));dt=aa((th+.05*noise(200,3+i,2)-ht)*p*1.1) if s else 1.
        A_=np.maximum(A_,t*dt)
        if s==0:K=t
        y+=h+34
    A_*=worn(162,.12,4.,7);C=over(np.ones((H,W,3),'f4')*hx('#E8E3D7'),hx('#E0261C'),K);return over(im,C,A_)
if __name__=='__main__':
    for k in sys.argv[1:]:save(globals()[k](),k)
