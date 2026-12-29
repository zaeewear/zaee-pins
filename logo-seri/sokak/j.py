# Sokak serisi, yedinci parti: dikey gotik, mühür arma, çatlak forma armaları (kullanıcının 30 Aralık referansları yönünde)
import sys
from s import *
from f import poly
from e import yuv,soft
def full(c):return np.ones((H,W,1),'f4')*hx(c)
def arc(s,f,cx,cy,R,h,a,trk=.08,alt=False):
    """yazıyı R yarıçaplı yaya oturt; a: açıklık (radyan)"""
    g=text(s,f,500,trk).astype('f4')/255;gh,gw=g.shape;th=np.arctan2(X-cx,(cy-Y) if not alt else (Y-cy));q=np.hypot(X-cx,Y-cy);u=(th/a+.5)*(gw-1);v=(.5-(q-R)/h)*(gh-1) if not alt else (.5+(q-R)/h)*(gh-1);return cv2.remap(g,u.astype('f4'),v.astype('f4'),cv2.INTER_AREA,borderValue=0)
def yildiz(cx,cy,r,k=.42):return poly([[np.cos(-np.pi/2+i*np.pi/5)*(r if i%2==0 else r*k)+cx,np.sin(-np.pi/2+i*np.pi/5)*(r if i%2==0 else r*k)+cy] for i in range(10)])
# 72 ZAEECREW: üst üste binen dikey gotik harfler
def crew():
    def kol(s,cx,seed):
        r=np.random.default_rng(seed);m=np.zeros((H,W),'f4');y=[620,1190,1760,2330]
        for i,(c,yy) in enumerate(zip(s,y)):
            g=text(c,'manufacturing-consent',900);h=690.;w=min(700.,h*g.shape[1]/g.shape[0]*1.0);w=max(w,560);m=put(g,cx+[14,-22,20,-10][i],yy,w,h,[-5,6,-7,5][i]*(1 if cx<1200 else -1),m)
        return yuv(grow(m,5),5)
    A=kol('ZAEE',700,1);B=kol('CREW',1700,2);im=black(401,'#121213',.07);w=worn(402,.10,5.,6)*aa((2.0-noise(3,407,1,3)-.25*noise(120,408,2))*2)
    im=over(im,full('#2E5BFF'),A*w);return over(im,full('#EFE7D6'),B*np.roll(w[:,::-1],311,0))
# 73 ZAEELEGACY: tek renk mühür arma
def legacy():
    cx,cy=1200,1400;q=np.hypot(X-cx,Y-cy);L=lambda d,w:aa(w/2-np.abs(d));m=np.maximum(L(q-640,15),L(q-478,11));up=aa(Y*0+1.)
    m=np.maximum(m,arc('INDEPENDENT DESIGN','graduate',cx,cy,559,92,2.35,.12))
    def yap(x,y,a,l,w,m,f=0):
        t=np.linspace(0,1,40);p=np.sin(np.pi*t**.8)*w;c,s=np.cos(a),np.sin(a);P=np.r_[np.c_[t*l,p],np.c_[t[::-1]*l,-p[::-1]]];P=np.c_[x+P[:,0]*c-P[:,1]*s,y+P[:,0]*s+P[:,1]*c];F=poly(P)
        x0,x1,y0,y1=[int(v) for v in(max(P[:,0].min()-9,0),P[:,0].max()+9,max(P[:,1].min()-9,0),P[:,1].max()+9)];S=np.s_[y0:y1,x0:x1];f0=F[S];ed=f0*aa(8-edt(f0>.5).astype('f4')) if not f else f0;u=((X[S]-x)*c+(Y[S]-y)*s)/l;v=-(X[S]-x)*s+(Y[S]-y)*c;ed=np.maximum(ed,aa(4-np.abs(v))*(u>.05)*(u<.8)) if not f else ed*(1-aa(3-np.abs(v))*(u<.8));m[S]=np.maximum(m[S]*(1-f0),ed);return m
    for sg in(-1,1):  # iç halkadaki başak
        for i in range(7):
            t=np.radians(74+i*10.5);x,y=cx+sg*559*np.sin(t),cy-559*np.cos(t)
            for o in(-1,1):m=yap(x,y,(np.pi/2 if 0 else 0)+(t-np.pi if sg>0 else -t)+o*.62*sg,80,17,m,1)
    for sg in(-1,1):  # dış defne
        for i in range(15):
            t=np.radians(163-i*9.);x,y=cx+sg*742*np.sin(t),cy-742*np.cos(t);d=(t-np.pi) if sg>0 else -t
            for o,l in((-1,170),(1,170)):m=yap(x,y,d+o*.55,l*1.18*(1-.026*i),45*(1-.024*i),m,(i+(o>0))%3==0)
            bx,by=cx+sg*(742+(62 if i%2 else -58))*np.sin(t-.10),cy-(742+(62 if i%2 else -58))*np.cos(t-.10);b=np.hypot(X-bx,Y-by);m=np.maximum(m*(1-aa(20-b)),L(b-15,7))
    def kal(k):
        w,t,b=330*k,cy-345*k,cy+400*k;return poly(np.r_[bez([(cx-w,t+36*k),(cx-w*.4,t+30*k),(cx,t)],50),bez([(cx,t),(cx+w*.4,t+30*k),(cx+w,t+36*k)],50),bez([(cx+w,t+36*k),(cx+w*1.03,cy+150*k),(cx+w*.7,cy+290*k),(cx,b)],90),bez([(cx,b),(cx-w*.7,cy+290*k),(cx-w*1.03,cy+150*k),(cx-w,t+36*k)],90)])
    K,K2=kal(1.),kal(.93);ek=np.where((X>cx)==(Y<cy),1.,0.);S=np.maximum(K-K2,0);gr=worn(411,-.1,1.3,5);S=np.maximum(S,K2*ek*gr);S=np.maximum(S,K2*np.maximum(L(X-cx,9),L(Y-cy,9)))
    z=put(text('Z','manufacturing-consent',900),cx-155,cy-155,215,245);S=np.maximum(S,z)
    def cik(S,a):return S*(1-a)
    # makas (dolu çeyrek, oyma)
    mk=np.zeros((H,W),'f4')
    for g in(-1,1):
        a=g*.30;c,s=np.cos(a),np.sin(a);o=np.array([cx+150,cy-160]);R=lambda u,v:(o[0]+u*c-v*s,o[1]+u*s+v*c);mk=np.maximum(mk,poly([R(-11,18),R(0,-138),R(13,18)]));e=R(g*-8,72);mk=np.maximum(mk,poly([R(-9,10),R(9,10),R(7,50),R(-7,50)]));mk=np.maximum(mk,L(np.hypot((X-e[0])*1.2,Y-e[1])-36,14))
    S=cik(S,mk);S=np.maximum(S,aa(6-np.hypot(X-cx-150,Y-cy+160)))
    # iğne iplik (dolu çeyrek, oyma)
    ig=blade(bez([(cx-250,cy+215),(cx-160,cy+120),(cx-62,cy+38)],80),17,None,lambda t:np.clip(t*6,0.12,1));ig=ig*(1-blade(bez([(cx-104,cy+75),(cx-93,cy+65),(cx-82,cy+55)],30),6,None,lambda t:1+0*t));ig=np.maximum(ig,blade(spline([(cx-90,cy+62),(cx-40,cy+110),(cx-100,cy+150),(cx-60,cy+200),(cx-130,cy+230),(cx-90,cy+285)],40),7,None,lambda t:1+0*t));S=cik(S,ig)
    # düğme
    bq=np.hypot(X-cx-140,Y-cy-150);S=np.maximum(S,np.maximum(L(bq-88,13),L(bq-62,6)))
    for dx in(-1,1):
        for dy in(-1,1):S=np.maximum(S,aa(12-np.hypot(X-cx-140-dx*22,Y-cy-150-dy*22)))
    m=np.maximum(m,S)
    # tepe: ışınlı yıldız
    for i in range(-5,6):
        a=np.radians(i*13.);x0,y0=cx,cy-790;p=lambda r,o:(x0+r*np.sin(a+o),y0+20-r*np.cos(a+o));r1=250 if i%2==0 else 205;m=np.maximum(m,poly([p(128,-.035),p(r1,-.012),p(r1,.012),p(128,.035)]))
    m=m*(1-aa(118-np.hypot(X-cx,Y-cy+780)));m=np.maximum(m,yildiz(cx,cy-775,108))
    # kurdele
    def kur(x):return cy+690+44*np.cos((x-cx)/820*np.pi)-44
    y0=kur(X);hw=128;ik=poly([(cx-640,cy+690),(cx-1010,cy+655),(cx-925,cy+770),(cx-1020,cy+890),(cx-640,cy+925)]);ik=np.maximum(ik,poly([(2*cx-a,b) for a,b in((cx-640,cy+690),(cx-1010,cy+655),(cx-925,cy+770),(cx-1020,cy+890),(cx-640,cy+925))]));di=sdf(ik);m=m*(1-aa(di+14));m=np.maximum(m,aa(6-np.abs(di)));bd=np.minimum(hw-np.abs(Y-y0),830-np.abs(X-cx));m=m*(1-aa(bd+16));m=np.maximum(m,aa(bd))
    t=put(text('ZAEE LEGACY','graduate',900,.05),cx,1500,1500,168);t=warp(t,X,Y-y0+1500);m=m*(1-t)
    m=np.roll(m,60,0);e=gf(m,2.2)+.13*noise(5,412,2)+.07*noise(16,413,2);m=aa((e-.5)*9)*aa(sdf(m)+9);w=worn(414,.32,1.2,7)*aa((1.75-noise(2.2,415)-.7*noise(190,416,2))*2)
    return over(black(417,'#0E0E0F',.10),full('#C23A2B')*(1+.06*noise(140,418,2))[...,None],m*w)
# 74 ZAEEDIVISION: çatlak forma arması
def division():
    cx=1200
    def kal(k):
        c=1540;w=800*k;t=c-820*k;b=c+900*k;return poly(np.r_[bez([(cx-w*.90,t+40*k),(cx-w*.45,t-10*k),(cx,t-95*k)],60),bez([(cx,t-95*k),(cx+w*.45,t-10*k),(cx+w*.90,t+40*k)],60),bez([(cx+w*.90,t+40*k),(cx+w*.96,t+150*k),(cx+w,t+230*k)],30),bez([(cx+w,t+230*k),(cx+w*1.03,c+250*k),(cx+w*.66,c+620*k),(cx,b)],120),bez([(cx,b),(cx-w*.66,c+620*k),(cx-w*1.03,c+250*k),(cx-w,t+230*k)],120),bez([(cx-w,t+230*k),(cx-w*.96,t+150*k),(cx-w*.90,t+40*k)],30)])
    nv,or_,sk,cr=hx('#0F1A33'),hx('#EE6A24'),hx('#8FC3DB'),hx('#F0E6CE');C=np.zeros((H,W,3),'f4')
    def f(c,a):
        nonlocal C;C=over(C,c,a)
    st=np.zeros((H,W),'f4')
    for i,(x,y,r) in enumerate(((820,470,88),(1200,385,118),(1580,470,88))):s=yildiz(x,y,r,.45);st=np.maximum(st,grow(s,13))
    al=np.maximum(kal(1.),st);f(or_,al);f(nv,kal(.965));ic=kal(.905);f(sk,ic);f(cr,st*0)
    for x,y,r in((820,470,88),(1200,385,118),(1580,470,88)):s=yildiz(x,y,r,.45);f(nv,grow(s,2));f(cr,yildiz(x,y,r*.78,.45))
    dg=(X-cx)*.62+(Y-1560)*.78;f(cr,ic*aa(270-np.abs(dg)));f(or_,ic*aa(205-np.abs(dg)));f(nv,ic*aa(12-np.abs(np.abs(dg)-238)));f(nv,ic*aa(np.abs(Y*0+1.)*(1125-Y)));f(or_,ic*aa(11-np.abs(Y-1150)))
    g=put(text('ZAEE','krona-one',900,.0),cx,990,1230,270);b=1+.30*(1-((X-cx)/640)**2);g=warp(g,X,1115+(Y-1115)/np.clip(b,.8,2));f(cr,grow(g,5))
    t=put(text('Division','mr-dafoe',900),cx+10,1590,1740,None,-7);f(nv,grow(np.maximum(t,np.roll(t,(20,16),(0,1))),40));f(cr,grow(t,24));f(nv,grow(t,11));f(cr,grow(t,2));al=np.maximum(al,grow(t,40))
    b=yildiz(cx,2170,86,.45);f(nv,grow(b,16)*ic);f(cr,b*ic);k_,l=crackp(421,.36);w=worn(422,-.10,1.8,12);return over(black(423,'#0A0A0B',.10),C*l[...,None]*(1+.08*noise(140,424,3))[...,None]*.95,al*k_*w)
# 75 ZAEEFORCE: kabile kılıçlı oval arma
def force():
    cx,cy,A_,B_=1200,1500,1090,680;rr=np.hypot((X-cx)/A_,(Y-cy)/B_);E=lambda k:aa((k-rr)*B_*.92);bk,li,pu,si=hx('#0D0B12'),hx('#C9E03A'),hx('#5B2A9D'),hx('#E9E6EE');C=np.zeros((H,W,3),'f4')
    def f(c,a):
        nonlocal C;C=over(C,c,a)
    al=E(1.);f(li,al);f(bk,E(.965));f(pu,E(.935));f(li,E(.935)*aa(205-np.abs(Y-cy)));ic=E(.90)
    B=np.zeros((H,W),'f4');K=lambda p,w:blade(bez(p,120),w,None,lambda t:np.sin(np.pi*np.clip(t,0,1)**.62)**.9)
    for p,w in(([(1165,1215),(900,1010),(640,960),(250,1330)],92),([(1120,1130),(960,985),(800,935),(560,985)],50),([(700,1130),(520,1120),(400,1230),(300,1420)],40),([(1165,1800),(900,2000),(640,2040),(250,1670)],92),([(1120,1885),(960,2020),(800,2065),(560,2015)],50),([(700,1870),(520,1880),(400,1770),(300,1580)],40)):B=np.maximum(B,K(p,w))
    B=np.maximum(B,B[:,::-1]);B=np.maximum(B,np.roll(B[:,::-1],1,1))*ic;f(li,grow(B,13)*ic);f(bk,B)
    t=put(text('ZAEE','racing-sans-one',900,.02),cx+6,cy-6,1500,430);t=warp(t,X,cy+(Y-cy)/(1+.20*(1-((X-cx)/800)**2)).clip(.8,2));f(bk,grow(np.maximum(t,np.roll(t,(18,14),(0,1))),36));f(si,grow(t,20));f(bk,grow(t,9));f(li,t)
    g=put(text('FORCE','krona-one',900,.22),cx,1905,640,84);f(bk,grow(g,24)*ic);f(li,g);k_,l=crackp(431,.36);w=worn(432,-.10,1.8,12);return over(black(433,'#0A0A0B',.10),C*l[...,None]*(1+.08*noise(140,434,3))[...,None]*.95,al*k_*w)
if __name__=='__main__':
    for k in sys.argv[1:]:save(globals()[k](),k)
