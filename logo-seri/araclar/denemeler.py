from lib import *
def t02_club():                                        # şönil kolej harfi + saten el yazısı
    im=cloth('#123D31',2,6,.07);im*= (1+.07*noise(5,3,1))[...,None]
    g=glyph('ZAEE','alfa-slab-one',600,.03);arc=lambda u:np.full_like(u,0)+430+230*(2*u-1)**2
    m=envelope(g,arc,lambda u:arc(u)+760+60*(1-(2*u-1)**2),170,1830);d=sdf(m)
    im*=(1-.55*shadow(aa(d+44),16,22,16))[...,None]
    felt=np.clip(hx('#F4E7CB')*(1+.05*noise(6,4,2)+.10*np.clip((d+44)/16,0,1)-.1)[...,None],0,1);im=mix(im,felt,aa(d+44,2))
    st=(np.abs(d+31)<3.2)&(np.sin((X*1.0+Y*.7)/9)>-.35);im=mix(im,'#C9AE84',gf(st.astype('f4'),1)*.9)
    r=rng(1);P=r.uniform(0,N,(52000,2));D,I=cKDTree(P).query(np.c_[X.ravel(),Y.ravel()],workers=1);D=D.reshape(N,N);I=I.reshape(N,N)
    H=np.sqrt(np.clip(1-(D/7.5)**2,0,1));edge=np.clip(d/34,0,1);l,_=light(gf(H,1.1)*7+np.sqrt(edge)*16,k=1.0)
    tone=r.uniform(.84,1.12,52000)[I];ch=hx('#F59DB4')*(tone*(.34+.98*l)*(.62+.38*H))[...,None];im=mix(im,ch,aa(d+noise(16,8,1)*2.4,2.5))
    s=T('Club','yellowtail',560,1130,1500,1640,None,rot=6);sw=np.zeros((N,N),'u1');blade(sw,[(470,1660),(900,1500),(1300,1560),(1620,1400)],46,.55);s=np.maximum(s,sw/255.)
    ds=sdf(s);im*=(1-.5*shadow(aa(ds+26),12,16,10))[...,None];im=mix(im,hx('#123D31')*.62,aa(ds+26,2));c,a=satin(aa(ds+7),'#FFF3DA',35,8,3,18);im=mix(im,c,a);save(im,'02')
def t03_studio():                                      # mavi ipek iplikle kaligrafi, kahve kumaş
    im=cloth('#3B2018',5,9,.12);m=T('Zaee','monsieur-la-doulaise',110,190,1890,1230,None);s=T('studio','monsieur-la-doulaise',760,1130,1800,1600,None)
    m=np.maximum(m,s);sw=np.zeros((N,N),'u1');blade(sw,[(150,1500),(420,1290),(640,1720),(900,1500)],20,.6);blade(sw,[(1130,1720),(1400,1650),(1650,1660),(1890,1530)],20,.4)
    m=np.maximum(m,sw/255.);d=sdf(m)+9;im*=(1-.6*shadow(aa(d+5),9,13,9))[...,None];c,a=satin(aa(d),'#A9CDFF',55,7,7,15);im=mix(im,c,a);save(im,'03')
def cracks(seed,amt=.5):
    r=rng(seed);P=r.uniform(0,N,(9000,2));q=np.c_[X.ravel()+noise(60,seed,2).ravel()*7,Y.ravel()+noise(60,seed+1,2).ravel()*7];D,_=cKDTree(P).query(q,k=2);e=(D[:,1]-D[:,0]).reshape(N,N)
    z=noise(330,seed+2,4);w=np.clip(z*2.2+1.1+amt*2,0,5);sp=noise(7,seed+4,2)>2.05-amt*.5;return ((e>w)&~sp).astype('f4')
def t04_archive():                                     # yıkanmış tişört, çatlamış serigrafi
    im=bg('#34322F')*(1+.10*noise(500,1,4)+.06*noise(4,2,1)+.05*np.sin(X*np.pi/3))[...,None]
    g=row('ZAEE','league-gothic',36,300,900);m=envelope(g,lambda u:250+190*(2*u-1)**2,lambda u:0*u+1010-0*u,190,1810)
    b=T('ARCHIVE','bowlby-one',190,1500,1810,1740)
    # halka gezegen, nokta tramlı
    cx,cy,R=1000,1235,235;q=np.hypot(X-cx,Y-cy)/R;z=np.sqrt(np.clip(1-q*q,0,1));sh=np.clip((-(X-cx)/R*.6-(Y-cy)/R*.6+z*.55),0,1)+.12*np.sin((Y-cy+ (X-cx)*.35)/16)
    a=np.radians(40);p=15;u=(X*np.cos(a)+Y*np.sin(a))/p;v=(-X*np.sin(a)+Y*np.cos(a))/p;dot=(np.cos(2*np.pi*u)+np.cos(2*np.pi*v))/4+.5
    pl=((q<1)&(dot<np.clip(sh,0,1)*1.05)).astype('f4');ca,sa=np.cos(-.30),np.sin(-.30);xr=(X-cx)*ca-(Y-cy)*sa;yr=(X-cx)*sa+(Y-cy)*ca;e=np.hypot(xr/760,yr/120)
    ring=((e<1)&(e>.60)&~((e>.79)&(e<.83))&~((q<1.04)&(yr<0))).astype('f4');pl=np.where(ring>0,0,pl)*1.
    halo=((q<1.05)|((e<1.03)&(e>.57)&~((q<1.0)&(yr<0)))).astype('f4')
    c1=cracks(11,.55);im=mix(im,'#E9DCC0',m*(1-halo)*c1*.95);im=mix(im,'#E9DCC0',pl*c1*.95);im=mix(im,'#D2452D',ring*c1*.92);im=mix(im,'#D2452D',b*c1*.92);save(im,'04',.018)
def t05_eternal():                                     # sıfırdan çizilmiş sigil harfler
    m=np.zeros((N,N),'u1');W=27
    def L(ch,x,w,y0,y1):
        S=lambda *p,k=1.,pk=.4:blade(m,[(x+a*w,y0+b*(y1-y0)) for a,b in p],W*k,pk)
        if ch=='Z':S((-.25,.06),(.5,-.03),(1.12,.05));S((1.05,.0),(.62,.52),(-.08,1.03),k=1.35);S((-.2,.97),(.5,1.06),(1.3,.90))
        if ch=='A':S((.55,-.13),(.30,.5),(-.12,1.10),k=.8);S((.45,-.05),(.72,.5),(1.12,1.07),k=1.5);S((-.08,.66),(.5,.58),(1.08,.70),k=.75)
        if ch=='E':S((.12,-.08),(.06,.5),(.14,1.08),k=1.5);S((-.12,.05),(.5,.0),(1.05,.07));S((-.05,.49),(.45,.47),(.92,.52),k=.8);S((-.12,.96),(.5,1.03),(1.12,.90))
        if ch=='T':S((-.2,.08),(.5,-.03),(1.2,.07));S((.5,-.06),(.46,.6),(.5,1.16),k=1.5)
        if ch=='R':S((.12,-.08),(.06,.5),(.12,1.12),k=1.5);S((-.1,.03),(1.35,-.04),(1.05,.42),(.08,.55),k=1.1,pk=.55);S((.25,.52),(.6,.72),(1.25,1.10),k=1.2)
        if ch=='N':S((.08,-.06),(.04,.5),(.08,1.12),k=.9);S((.0,-.05),(.5,.5),(1.0,1.08),k=1.5);S((.95,-.14),(.98,.5),(.95,1.02),k=.9)
        if ch=='L':S((.12,-.12),(.06,.5),(.12,1.06),k=1.5);S((-.1,.96),(.5,1.04),(1.2,.88))
    x=205
    for i,c in enumerate('ZAEETERNAL'):
        u=abs(i-4.5)/4.5;h=300+150*u**1.6;L(c,x,104,1000-h/2-20*u,1000+h/2+20*u);x+=162
    for sx in(1,-1):
        for sy in(1,-1):
            f=lambda p:[(1000+sx*a,1000+sy*b) for a,b in p]
            for p,w,k in[([(0,860),(20,560),(150,330),(330,250)],46,.35),([(60,250),(260,300),(420,520),(330,700)],40,.4),([(330,700),(300,560),(180,560),(170,650)],22,.3),([(250,270),(480,230),(700,330),(820,560)],42,.35),([(430,420),(560,400),(620,520),(560,640)],24,.4),([(820,560),(800,440),(700,420),(660,470)],18,.3),([(20,470),(120,520),(140,640),(90,740)],22,.4),([(640,270),(780,250),(860,300),(930,230)],24,.4),([(0,300),(0,240),(0,215),(0,190)],40,.5)]:blade(m,f(p),w,k)
    im=bg('#4A0D16')*(1+.05*noise(700,3,3))[...,None];M=m/255.;im=mix(im,hx('#2A060B'),gf(M,26)*.55);im=mix(im,hx('#EFE4CF')*(1+.03*noise(300,4,3))[...,None],M);save(im,'05')
def t06_rose():                                        # tram gül + old english
    t=np.zeros((N,N),'f4');o=np.zeros((N,N),'f4');r=rng(3);cx,cy=1000,900
    for k in range(34):
        f=1-k/34;R=60+640*f**.85;a=k*2.39996+.3;px,py=cx+np.cos(a)*R*.52,cy+np.sin(a)*R*.50;ww,hh=R*.60,R*.56
        c,s=np.cos(a),np.sin(a);xr=(X-px)*c+(Y-py)*s;yr=-(X-px)*s+(Y-py)*c;w=1+.05*np.sin(np.arctan2(yr,xr)*3+k)+.03*np.sin(np.arctan2(yr,xr)*7+k*2)
        q=np.hypot(xr/ww,yr/hh/1.18)/w;i=q<1;rad=np.clip((xr/ww+1)/2,0,1);sh=.10+.95*rad**1.5-.25*np.exp(-((q-1)/.05)**2)+.12*np.sin(yr/hh*5+k)*rad
        fold=np.clip((q-.86)/.14,0,1)*(xr>0);sh=sh+.35*fold;t=np.where(i,sh,t);o=np.maximum(o,i)
    for a0,l in((2.5,430),(.55,430),(-2.2,330)):         # yapraklar
        lx,ly=cx+np.cos(a0)*700,cy+np.sin(a0)*640;c,s=np.cos(a0),np.sin(a0);xr=(X-lx)*c+(Y-ly)*s;yr=-(X-lx)*s+(Y-ly)*c
        w=150*np.clip(1-(xr/l*1.0)**2,0,1)**.9;i=(np.abs(yr)<w)&(o<.5);t=np.where(i,.42+.30*np.sin(yr/13+np.abs(xr)/22*np.sign(yr))+.2*(yr>0),t);o=np.maximum(o,i)
    t=np.clip(t,0,1);a=np.radians(22);p=17;u=(X*np.cos(a)+Y*np.sin(a))/p;v=(-X*np.sin(a)+Y*np.cos(a))/p;dot=(np.cos(2*np.pi*u)+np.cos(2*np.pi*v))/4+.5
    ink=o*np.clip((np.clip(1-t*.98,0.03,1)-dot)*9+.5,0,1);im=bg('#FFC9D6');im=mix(im,'#E3122D',ink)
    g=glyph('Zaeerose','manufacturing-consent',600,None);m=envelope(g,lambda u:1290-90*np.sin(u*np.pi),lambda u:1830-90*np.sin(u*np.pi),110,1890);d=sdf(m)
    im=mix(im,'#FFC9D6',aa(d+24));im=mix(im,'#150508',aa(d+3));save(im,'06')
if __name__=='__main__':run(globals())
