import sys
from s import *
def bloom(im,k=.35,t=.7,c=(1,1,1)):
    L=np.clip(im.max(-1)-t,0,1)/(1-t);g=gf(L,10)*.5+gf(L,40)*.6+cv2.resize(gf(cv2.resize(L,(W//4,H//4)),30),(W,H))*.8;return im+g[...,None]*np.array(c,'f4')*k
def star(im,x,y,r,k=1.,rot=12,c=(1,1,1)):
    a=np.radians(rot);u=(X-x)*np.cos(a)+(Y-y)*np.sin(a);v=-(X-x)*np.sin(a)+(Y-y)*np.cos(a);f=np.exp(-np.abs(v)/(r*.012+1)-np.abs(u)/(r*.28))+np.exp(-np.abs(u)/(r*.012+1)-np.abs(v)/(r*.28))+1.2*np.exp(-np.hypot(u,v)/(r*.05));return im+f[...,None]*np.array(c,'f4')*k
# 1 dikenli krom gotik
def diken():
    g=text('ZAEE','new-rocker',900,-.045);m=put(g,1200,1450,1750,900)
    # orta büyük, uçlar açılan mercek
    x=(X-1200)/875;k=1+.32*np.clip(1-x**2,-.3,1);m=warp(m,X+0*X,1450+(Y-1450)*k/1.18)
    t1=lambda t:np.clip(1-t,0,1)**.9
    for P,w in [([(560,1030),(380,960),(130,1040),(60,800)],74),([(420,1880),(300,1960),(170,1930),(70,2130)],70),([(1960,1010),(2110,960),(2290,1010),(2345,790)],74),([(1960,1860),(2110,1960),(2230,1930),(2330,2130)],70),
                ([(770,1100),(800,940),(835,780),(790,520)],60),([(1040,1690),(1075,1930),(1035,2150),(1065,2420)],66),([(1590,1080),(1575,900),(1540,780),(1575,600)],56),([(1500,1800),(1530,1980),(1490,2080),(1525,2260)],54),([(690,1790),(700,1950),(735,2060),(705,2230)],54)]:
        m=blade(bez(P,300),w,m,t1)
    m=warp(m,1200+(X-1200)/.92,1460+(Y-1460)/.92);m=aa(gf(m,2.5)-.5,.35)
    d=sdf(m);inf=inflate(m);h=np.clip(d,0,46)*1.05+inf*.42;h=gf(h,4.2);n=normal(h,.95);e=chrome(n,1,.12)
    tn=np.stack([np.clip(e*1.0,0,1.2)*.97,e*.985,e*1.02],-1);tn=tn*(.93+.05*noise(3,5,1,1))[...,None]
    im=black(3);im=im*(1-.0*m[...,None]);ed=aa(d)*(1-aa(d-3));tn=tn*(1-.5*ed)[...,None]
    gl=cv2.resize(gf(cv2.resize(m,(W//4,H//4)),45),(W,H));im=im+gl[...,None]*hx('#3A4250')*.22
    im=over(im,tn,aa(d));im=bloom(im,.22,.85,(.9,.95,1));im=star(im,512,1146,250,.8);im=star(im,1850,1764,190,.6);return im
def aci(r,seed):return None
# 2 dikey gotik, kazınmış boya
def dikey():
    im=black(11,'#131212',.12);m=np.zeros((H,W),'f4')
    for c,cx,cy,w,h,r in(('Z',1190,560,800,620,-6),('A',1215,1165,760,700,5),('E',1185,1790,740,700,-5),('E',1225,2425,740,700,6)):
        m=put(text(c,'manufacturing-consent' if c=='Z' else 'pirata-one',900),cx,cy,w,h,r,m)
    m=grow(m,4);f=noise(4.5,31,2,7)*.62+noise(2.4,32,1,10)*.45+noise(11,33,2,5)*.42+noise(210,34,3)*.62;w=aa((1.42-f)*3.4)
    # ince dikey çizikler
    c=noise(1.9,35,1,60);w=w*(1-aa((c-2.35)*3)*aa((noise(120,36,2)+.2)*3)*.9)
    return over(im,hx('#DFA22B')*(1+.035*noise(4,4,2))[...,None],m*w)
# 3 parlak cam el yazısı
def seker(c1='#5A0312',c2='#E3122F',c3='#FFD3D0'):
    g=text('Zaee','mr-dafoe',900);m=put(g,1200,1290,1900,None,-5)
    m=blade(bez([(2010,1740),(1500,1690),(900,1730),(330,2010)],300),92,m,lambda t:np.sin(np.pi*np.clip(t*.9+.09,0,1))**.7)
    m=blade(bez([(700,2000),(1050,1870),(1350,1850),(1700,1880)],200),46,m,lambda t:np.sin(np.pi*t)**.7);m=grow(m,4);m=aa(gf(m,4)-.5,.25)
    h=inflate(m)*1.25;h=gf(h,3);n=normal(h,1.);d=sdf(m);r=2*n[...,2:3]*n;u,v=r[...,0],-r[...,1]
    fr=1-n[...,2];C=hx(c1)*(1-sm(v,-.6,.7))[...,None]+hx(c2)*sm(v,-.6,.7)[...,None];C=C*(.42+.62*n[...,2:3]);C=C+hx(c2)*np.exp(-((v+.72)/.16)**2)[...,None]*.9
    wn=.02*noise(160,3,2);hl=sm(v+wn,.52,.62)*(1-sm(v+wn,.80,.86));C=C+(hx(c3)-C)*(hl*.95)[...,None];hl2=np.exp(-((u+.60+wn)/.05)**2)*sm(-v,-.4,.2)*.6;C=C+(1-C)*hl2[...,None]*.8;rim=np.exp(-((d-7)/3.2)**2);C=C+hx(c3)*rim[...,None]*.55;C=C*(1-.55*np.exp(-((d-20)/9)**2))[...,None]
    sp_=spec(n,(-.35,-.62,.7),260)*1.6;C=C+sp_[...,None]
    im=black(5,'#08080B',.12);G=cv2.resize(gf(cv2.resize(m,(W//8,H//8)),32),(W,H));G2=gf(m,16);im=im+hx(c2)*(G*.30+G2*.16)[...,None]*(.9+.12*noise(2,8))[...,None];im=over(im,C,aa(d));im=bloom(im,.20,.86,hx(c3))
    for x,y,r_,k in((452,1010,300,.9),(1925,1190,200,.7),(420,1950,170,.6)):im=star(im,x,y,r_,k,18,hx(c3)*.4+.6)
    return im
# 4 eğik kaligrafi, bozuk kopya mürekkebi
def kalem():
    im=black(17,'#1E1E1C',.16);im=im*(1+.05*noise(9,3,1,1))[...,None]*(1+.05*noise(300,5,2))[...,None]
    m=put(text('Zaee','monsieur-la-doulaise',900),1030,1490,2060,None,-64);m=put(text('Studio','monsieur-la-doulaise',900),1660,1950,1320,None,-64,m)
    m=grow(m,3.);e=noise(8,4,2)*1.35+noise(3.5,6)*.8;d=sdf(m);a=aa(d+e+.6,1.6);a=a*aa((1.9-noise(14,9,2)*.55-noise(5,8)*.6-(d<4.5)*.55)*3)
    im=over(im,hx('#A9C8E4')*(1+.03*noise(6,2))[...,None],a);return im
# 5 çatlak baskı, oval arma
def arma():
    im=black(23,'#0A0A0A',.10);cx,cy,A_,B_=1200,1480,1080,600;rr=np.hypot((X-cx)/A_,(Y-cy)/B_);E=lambda k:aa((k-rr)*B_*.95)
    cream,red,navy,gold=hx('#E9DDBF'),hx('#A5161F'),hx('#11151F'),hx('#D9A13A');C=np.zeros((H,W,3),'f4');al=E(1.)
    def f(c,a):
        nonlocal C;C=over(C,c,a)
    f(gold,E(1));f(navy,E(.972));f(red,E(.945));f(cream,E(.945)*aa((190-np.abs(Y-cy-10*np.sin((X-cx)/500)))))
    q=94;ch=(np.floor((X-cx)/q)+np.floor((Y-cy)/q+.0))%2;ch=np.where(ch>.5,1.,0)*aa(190-np.abs(Y-cy-10*np.sin((X-cx)/500)))*aa(np.abs(X-cx)-520,3)*E(.945);f(navy,ch)
    for o,w_ in((205,14),(232,6)):f(gold,aa(w_-np.abs(np.abs(Y-cy)-o),1.5)*E(.945))
    b=lambda t:cy+(t-cy)
    g=text('ZAEE','racing-sans-one',900,.01);t=put(g,cx+8,cy,1640,560);k0=1+.30*(1-((X-cx)/900)**2);t=warp(t,X,cy+(Y-cy)/np.clip(k0,.6,2)*1.18);f(navy,grow(np.maximum(t,np.roll(t,(16,14),(0,1))),34));f(gold,grow(t,30));f(navy,grow(t,20));f(cream,grow(t,12));f(red,t)
    def yay(s,r0,h,a,alt):
        g=text(s,'krona-one',500,.09).astype('f4')/255;gh,gw=g.shape;R=1900;c0=cy-r0+R if not alt else cy+r0-R;th=np.arctan2(X-cx,(c0-Y) if not alt else (Y-c0));q=np.hypot(X-cx,Y-c0);u=(th/a+.5)*(gw-1);v=(.5-(q-R)/h)*(gh-1) if not alt else (.5+(q-R)/h)*(gh-1);return cv2.remap(g,u.astype('f4'),v.astype('f4'),cv2.INTER_LINEAR,borderValue=0)
    f(cream,yay('ANKARA',418,96,.40,False));f(cream,yay('STREETWEAR',418,78,.44,True))
    k,l=crackp(41,.62);a=al*k*aa((2.6-noise(18,7,3)*.7-noise(240,9,2)*.5)*3);C=C*l[...,None]*(1+.10*noise(120,8,3))[...,None]*(.9);im=over(im,C,a*.97);return im
# 6 Anadolu halısından harfler, overlok kenar
def hali():
    from math import floor
    im=np.ones((H,W,3),'f4')*hx('#101010');im=black(9,'#0D0C0C',.12);m=np.zeros((H,W),'f4')
    for c,cx,cy in(('Z',670,850),('A',1720,850),('E',670,2130),('E',1720,2130)):m=put(text(c,'alfa-slab-one',900),cx,cy,880,1000,0,m)
    m=aa(gf(m,5)-.5,.3);p=11.;iy=np.floor(Y/p);ix=np.floor(X/p+.5*(iy%2)*0);gx,gy=ix*p+p/2,iy*p+p/2
    red,navy,cream,ol,oc,br=[hx(c) for c in('#8E1420','#14253B','#E2D2AC','#6F7A4A','#C98A3A','#4A1410')]
    pal=np.stack([red,navy,cream,ol,oc,br]);w_,h_=int(W/p)+1,int(H/p)+1;Z=np.zeros((h_,w_),int)
    jj,ii=np.mgrid[0:h_,0:w_]
    for cx,cy in((670,850),(1720,850),(670,2130),(1720,2130)):
        u=np.abs(ii*p+p/2-cx)/p;v=(jj*p+p/2-cy)/p;v_=np.abs(v);loc=(u<50)&(v_<56);z=np.zeros_like(Z)
        # göbekler: basamaklı madalyonlar
        for my in(-36,0,36):
            q=np.floor(u/2)*2+np.floor(np.abs(v-my)/2)*2*1.0
            z=np.where(q<20,1,z);z=np.where(q<17,2,z);z=np.where(q<15.5,1,z);z=np.where(q<11,0,z);z=np.where(q<8,4,z);z=np.where(q<5,1,z);z=np.where(q<2.5,2,z)
            hk=(np.abs(np.abs(v-my)-(u-14))<1.6)&(u>17)&(u<26);z=np.where(hk,2,z)
        # yan madalyon + yıldız çiçek
        for mx,my in((30,-18),(30,18),(30,-46),(30,46)):
            a,b=np.abs(u-mx),np.abs(v-my);q=np.maximum(np.maximum(a,b),(a+b)*.72);z=np.where(q<7.5,2,z);z=np.where(q<6,1 if abs(my)>20 else 3,z);z=np.where(q<3.4,4,z);z=np.where(q<1.6,0,z)
        # kenar suyu
        bd=(u>39);z=np.where(bd,1,z);z=np.where((u>39)&(u<41),4,z);s=np.mod(jj+np.where(ii*p>cx,0,0),12);tr=np.abs(s-6)+np.abs(u-45)*1.3;z=np.where((u>41)&(tr<5),0,z);z=np.where((u>41)&(tr<2.6),2,z)
        z=np.where((v_>50)&(np.mod(np.floor(u/3),2)<1)&(v_<53),2,z);Z=np.where(loc,z,Z)
    r=np.random.default_rng(3);jit=(noise(30,4,2)*2.2,noise(30,5,2)*2.2);I=np.clip(((Y+jit[0])/p).astype(int),0,h_-1),np.clip(((X+jit[1])/p).astype(int),0,w_-1)
    C=pal[Z[I]]*(r.normal(1,.13,(h_,w_))[I]*(1+.07*noise(140,6,2)))[...,None]
    fx=((X+jit[1])/p)%1-.5;fy=((Y+jit[0])/p)%1-.5;kn=np.sqrt(np.clip(1-(fx*1.75)**2-(fy*1.75)**2,0,1));vv=np.abs(np.abs(fx)-.22);dd=sdf(m);T=(.34+.62*kn+.16*np.clip(-fx-fy,-.5,.5)*kn+.07*noise(2,7))*(.80+.28*np.clip(dd/60,0,1))
    C=C*T[...,None]*1.18
    # overlok: kenara dik iplikler
    b=m>.5;D,(iy_,ix_)=edt(~b,return_indices=True);Di=edt(b);cs,_=cv2.findContours(b.astype('u1'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);S=np.zeros((H,W),'f4');E_=np.ones((H,W),bool);o=0
    for c in cs:
        c=c[:,0];f=np.c_[gf(c[:,0].astype('f4'),4,mode='wrap'),gf(c[:,1].astype('f4'),4,mode='wrap')];L=np.r_[0,np.cumsum(np.hypot(*np.diff(f,axis=0).T))]+o;S[c[:,1],c[:,0]]=L;E_[c[:,1],c[:,0]]=False;o=L[-1]+30
    _,(jy,jx)=edt(E_,return_indices=True);s=S[jy,jx];ds=np.where(b,-Di,D);bw=27;edge=bw*2+noise(5,8)*2.6+3.5*np.sin(s*.55);a=aa(ds+13)*aa(edge-13-ds+0*s);t=np.clip((ds+13)/(bw*2),0,1);pr=np.sqrt(np.clip(1-(2*t-1)**2,0,1))
    ph=(s+ds*.35+noise(60,9,2)*.8)/8.5;st=np.abs(np.sin(np.pi*ph));lo=(.30+.52*pr+.30*st*pr)*(1+.07*np.random.default_rng(2).normal(0,1,9000)[np.floor(ph).astype(int)%9000]);bc=hx('#DCC9A0')*lo[...,None]*1.08
    al=np.maximum(m,a);sh=gf(np.roll(al,(26,16),(0,1)),16);im=im*(1-.75*sh[...,None]);im=over(im,C,m);im=im*(1-.45*(np.exp(-((ds+16)/6)**2)*m))[...,None];im=over(im,bc,a);return im
# 7 peluş harf, krom dikenli tel
def pelus():
    m=put(text('ZAEE','bagel-fat-one',900,.02),1200,1500,1900,820);x=(X-1200)/950;m=warp(m,X,1500+(Y-1500-60*(x**2)*-1-40)/(1.12));m=grow(m,-6)
    r=np.random.default_rng(5);d=sdf(m);h=inflate(m);V=np.zeros((H,W),'f4')
    ys,xs=np.where(d>14);k=r.integers(0,len(ys),5000);R0=np.minimum(r.uniform(44,84,5000),d[ys[k],xs[k]]*.75+24);q=np.c_[xs[k],ys[k]]
    keep=[]
    for i,(a,b) in enumerate(q):
        if all((a-q[j][0])**2+(b-q[j][1])**2>(R0[i]*.72)**2 for j in keep):keep.append(i)
    for i in keep:
        a,b=q[i];z=int(R0[i]*1.35);y0,y1,x0,x1=max(0,b-z),min(H,b+z),max(0,a-z),min(W,a+z);g=1-((X[y0:y1,x0:x1]-a)**2+(Y[y0:y1,x0:x1]-b)**2)/z**2;V[y0:y1,x0:x1]=np.maximum(V[y0:y1,x0:x1],np.where(g>0,np.sqrt(np.clip(g,0,1))*z*.9+h[b,a]*.45,0))
    u=(V>1);hh=gf(np.maximum(V,h*.5),13)+noise(24,6,2)*.9;n=normal(hh,.95);a=aa(gf((V>6)*1.,3)-.5+noise(4,8)*.10,.25)
    L=np.clip(n@np.array([-.42,-.62,.66]),0,1);rim=np.clip(n@np.array([.55,.80,-.1]),0,1);v=.13+.92*L**1.15;st=r.random((H,W)).astype('f4');st=gf(st,1.1);st=(st-st.mean())/st.std();v=np.clip(v+st*.17*(1-abs(v-.5)*.5),0,1.15)
    c=np.stack([np.interp(v,[0,.22,.5,.8,1.1],q_) for q_ in([.16,.50,.90,.98,1.],[.03,.10,.34,.62,.86],[.12,.26,.50,.70,.90])],-1);c=c+hx('#5A5CFF')*(rim**2.2*.55*(1+.35*st))[...,None]
    im=black(6,'#070708',.10);G=cv2.resize(gf(cv2.resize(a,(W//8,H//8)),30),(W,H));G=np.clip(G*(1+.55*st),0,1.6);im=im+(hx('#7A1F55')*.42)[None,None]*G[...,None];im=over(im,c,a)
    # tel
    t=np.linspace(0,1,900);xx=60+2280*t;wv=np.zeros((H,W),'f4');base=1490+110*np.sin(t*2*np.pi*1.5+.5)-60*np.sin(np.pi*t)
    for s_ in(0,np.pi):wv=blade(np.c_[xx,base+15*np.sin(t*2*np.pi*26+s_)],17,wv,lambda t:np.ones_like(t))
    tp=lambda t:np.clip(1-np.abs(2*t-1)**1.6,0,1)**.7
    for tt in np.linspace(.045,.955,9):
        i=int(tt*899);x_,y_=xx[i],base[i];sl=np.arctan2(base[min(i+5,899)]-base[max(i-5,0)],xx[min(i+5,899)]-xx[max(i-5,0)])
        for an,l in((62,118),(118,118)):
            w_=sl+np.radians(an);dx,dy=np.cos(w_)*l,np.sin(w_)*l;wv=blade(np.linspace([x_-dx,y_-dy],[x_+dx,y_+dy],80),25,wv,tp)
        for k_ in(-20,-7,7,20):wv=blade(np.linspace([x_+k_-9,y_-26],[x_+k_+9,y_+26],30),15,wv,lambda t:np.ones_like(t))
    dw=sdf(wv);e=chrome(normal(gf(np.sqrt(np.clip(dw,0,None))*5.2,1.5),1.),2,.1);sh=gf(np.roll(wv,(34,16),(0,1)),13)*a;im=im*(1-.72*sh[...,None]);tn=np.clip(np.stack([e*.98,e*.97,e*1.0],-1)*.95+.05+hx('#E05A90')*.10,0,1.2);im=over(im,tn,aa(dw));return bloom(im,.12,.88)
A={k:v for k,v in globals().items() if callable(v) and getattr(v,'__module__','')=='__main__'}
if __name__=='__main__':
    for k in sys.argv[1:]:save(A[k](),k)
