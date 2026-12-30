from o3 import *
from j import yildiz
O='/tmp/claude-0/s/162512435947/scratchpad/o/'
def foto(n,cx,cy,w,arka=0.):
    a=cv2.imread(O+n+'.png')[...,::-1].astype('f4')/255;k=w/a.shape[1];M=np.array([[k,0,cx-w/2],[0,k,cy-k*a.shape[0]/2]],'f4');return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderValue=(arka,)*3).clip(0,1)
def yerel(g,r=60,k=1.):
    b=cv2.resize(gf(cv2.resize(g,(600,750),interpolation=cv2.INTER_AREA),r/4),(W,H));s=cv2.resize(np.sqrt(gf(cv2.resize((g-b)**2,(600,750),interpolation=cv2.INTER_AREA),r/4)),(W,H));return (g-b)/(s+.06)*k
def fotokopi(g,t=.42,sert=5.,gren=.30,yer=.12,seed=3):
    """yüksek kontrast fotokopi baskı: ince gren, keskin siyah-beyaz"""
    q=g-t+yer*yerel(g,40);q=q+gren*.5*noise(2.2,seed)*.55+gren*.25*noise(4.5,seed+1);return aa(q*sert,1.)
def kirik(seed=5):
    """katlanmış kâğıt izi"""
    r=np.random.default_rng(seed);m=np.zeros((H,W),'f4')
    for i in range(16):
        x,y=r.uniform(0,W),r.uniform(0,H);a=r.uniform(0,3.14);L=r.uniform(300,1300);P=[(x+np.cos(a)*t+r.normal(0,14),y+np.sin(a)*t+r.normal(0,14)) for t in np.linspace(0,L,9)];m=np.maximum(m,blade(spline(P),r.uniform(2,5)))
    return m*np.clip(.5+.5*noise(30,seed,2),0,1)*np.clip(.6+.5*noise(5,seed+2),0,1)
def yazi_blok(m,L,x,y,h,al=0,f='michroma'):
    for i,s in enumerate(L):
        g=text(s,f,200);w=h*g.shape[1]/g.shape[0];m=put(g,x+(w/2 if al==0 else -w/2),y+i*h*2.0,w,h,m=m)
    return m
def kaplan():
    a=foto('kaplan',1200,1850,1760);tk=yer(np.load(O+'kaplan.m.npy'),1200,1850,1760);g=a.mean(-1);l=np.clip((g-.045)/.80,0,1)**.85;l=np.clip(l+.07*yerel(g,30),0,1)
    ton=np.stack([np.interp(l,[0,.25,.55,.85,1],v) for v in([.02,.42,.86,.97,1],[.02,.13,.40,.80,.95],[.02,.05,.15,.58,.86])],-1).astype('f4');c=np.clip(a*.35+ton*.65,0,1);gr=noise(2.2,3)*.10+noise(4,5)*.05;c=np.clip(c+gr[...,None]*(.25+l[...,None]),0,1)
    an=np.arctan2(Y-1850,X-1200);RN=np.random.default_rng(5);kr=sum(np.interp(an,np.linspace(-np.pi,np.pi,q_),np.r_[(z_:=RN.normal(0,1,q_-1)),z_[0]])*w_ for q_,w_ in((14,.030),(90,.028),(420,.036)));rr=np.hypot((X-1200)/850,(Y-1850)/1050)+kr.astype('f4')+.02*noise(9,9,2,4);al=aa((1.0-rr)*7+(l-.45)*1.5+noise(2.2,12)*.45,1.6)*np.clip((.985-np.hypot((X-1200)/880,(Y-1850)/1085)**14*.8)*4,0,1)*tk*np.clip((g-.03)*14,0,1);im=zemin('#070606')
    f=lambda x,y:(x,y+110*np.cos((x-1200)/980*np.pi/2)*(y>700)*((y-700)/300).clip(0,1)*-1)
    B=[(250,330,540,700),(780,340,500,640),(1270,340,430,640),(1690,330,460,700)];ms=kelime('ZAEe','dis',B,f,yum=2);m=ust(ms,8)
    v,_=vor(120,9,1.6);cat=np.exp(-(v/3.6)**2)*np.clip(.55+.8*noise(160,4,2),0,1);t=np.clip((Y-300)/800,0,1)[...,None];lc=hx('#8E1512')*(1-t)+hx('#C22A12')*t;lc=lc*(1+.20*noise(26,8,3)[...,None]);kn=np.clip(aa(sdf(m))-aa(sdf(m)-7),0,1)
    lc=np.clip(lc+cat[...,None]*hx('#FFA62B')*1.0,0,1);lc=over(lc.astype('f4'),full('#F2861E'),kn*.9);im=over(im,lc,m*worn(6,-.7,1,4));gl=cv2.resize(gf(cv2.resize(m*cat,(600,750),interpolation=cv2.INTER_AREA),9),(W,H));im=im+gl[...,None]*hx('#FF5A10')*.6
    al=al*(1-grow(m,16));im=im*(1-al[...,None])+c*al[...,None];d=np.zeros((H,W),'f4');d=yazi_blok(d,['ZAEEHUNTER'],200,2700,30);d=yazi_blok(d,['QUIET UNTIL IT MOVES.','NOTHING LEFT TO PROVE.'],200,2760,17);d=yazi_blok(d,['ZAEE STUDIO'],2200,2700,30,1);d=yazi_blok(d,['DRAWN FOR THE STREET.','WORN AFTER DARK.'],2200,2760,17,1);im=over(im,full('#E9E4DA'),d)
    save(im,'kaplan')
def ayir(n,rect=None,it=6,fg=None):
    """arka planı ayırır (grabCut) -> kaynak boyunda yumuşak maske"""
    p=O+n+'.m.npy'
    if os.path.exists(p):return np.load(p)
    a=cv2.imread(O+n+'.png');m=np.full(a.shape[:2],cv2.GC_PR_BGD,'u1');x,y,w,h=rect;m[:]=cv2.GC_BGD;m[y:y+h,x:x+w]=cv2.GC_PR_FGD
    if fg is not None:g=a.mean(-1);m=np.where(fg(g/255,m),cv2.GC_FGD,m).astype('u1')
    cv2.grabCut(a,m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK);o=((m==1)|(m==3)).astype('u1');nb,l,st,_=cv2.connectedComponentsWithStats(o);o=np.isin(l,[i for i in range(1,nb) if st[i,4]>1500]).astype('f4');o=gf(o,1.1);np.save(p,o);return o
def yer(m,cx,cy,w):
    k=w/m.shape[1];return cv2.warpAffine(m.astype('f4'),np.array([[k,0,cx-w/2],[0,k,cy-k*m.shape[0]/2]],'f4'),(W,H),flags=cv2.INTER_CUBIC).clip(0,1)
def eldiven():
    w=2050;ch=w/832*1024/2;a=foto('eldiven',1140,ch,w,1.);g=a.mean(-1);k=aa(yer(ayir("eldiven"),1140,ch,w)-.5,.2)
    im=full('#F1F0ED')*np.ones((H,W,3),'f4')*(1+.012*noise(4,2))[...,None];b=(1-fotokopi(g,.33,4.,.24,.10))*k
    # dikenler: eldiven gövdelerinin kenarından dışa ve yüzeyden öne
    gv=cv2.morphologyEx((k>.5).astype('u1'),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(181,181)));d=gf(sdf(gv.astype('f4')),6);gy,gx=np.gradient(d);D=np.zeros((H,W),'f4');I=D.copy();r=np.random.default_rng(6);pts=[]
    cs,_=cv2.findContours(gv,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    for c in cs:
        c=c[:,0];n=len(c);st=0
        while st<n-60:x,y=c[st];pts.append((x,y,0.));st+=int(r.uniform(105,150))
    ys,xs=np.where(d>75);t=0
    while t<500:
        i=r.integers(len(ys));q=(xs[i],ys[i])
        if all(np.hypot(q[0]-u,q[1]-v)>165 for u,v,_ in pts):pts.append((*q,1.))
        t+=1
    for x,y,ic in sorted(pts,key=lambda p:-p[2]):
        nx,ny=-gx[y,x],-gy[y,x];l=np.hypot(nx,ny)+1e-6;nx/=l;ny/=l
        if ic:
            u=np.array([x-W*0-(xs.mean()),y-ys.mean()]);u=u/(np.hypot(*u)+1e-6);nx,ny=(nx*.4+u[0]*.6,ny*.4+u[1]*.6);L=r.uniform(70,105)
        else:
            L=r.uniform(130,205);z=r.normal(0,.16);nx,ny=nx*np.cos(z)-ny*np.sin(z),nx*np.sin(z)+ny*np.cos(z)
        l=np.hypot(nx,ny);nx/=l;ny/=l;w_=26 if not ic else 25;B_=np.array([x-nx*14,y-ny*14]);T=np.array([x+nx*L,y+ny*L]);N=np.array([-ny,nx])
        if (T[1]<60):continue
        A_=ciz([np.array([B_+N*w_,B_+N*w_*.5-np.array([nx,ny])*9,B_-N*w_*.5-np.array([nx,ny])*9,B_-N*w_,T])]);u=((X-B_[0])*N[0]+(Y-B_[1])*N[1])/(w_*np.clip(1-((X-B_[0])*nx+(Y-B_[1])*ny)/(L+14),.02,1));dg=N if N@np.array([-.6,-.8])>0 else -N;u=u*(1 if (dg==N).all() else -1)
        kn=grow(A_,5);D=np.maximum(D,kn);ton=np.interp(u,[-1,-.35,-.05,.12,.55,.8,1],[1,1,.95,.25,.0,.15,.9]);I=I*(1-kn)+kn*(1-A_)+A_*np.clip(ton+.22*noise(2.2,9),0,1)
    b=b*(1-D)+I*D;im=over(im,full('#101012'),b);t=put(text('ZAEE','dela-gothic-one',400,.02),1200,2790,360);im=over(im,full('#101012'),t);save(im,'eldiven')
def maske():
    a=foto('maske',1200,1560,2150);g=a.mean(-1);k=yer(ayir("maske"),1200,1560,2150);er=aa((np.clip((2480-Y-.12*(X-1200))/520,-1,1.5)*2.2-.75+.45*noise(2.4,3)+.45*noise(70,8,3)),1.)*aa((1950-X)/90*2+.45*noise(2.4,9),1.)
    b=fotokopi(np.clip((g-.12)*1.25,0,1),.44,4.5,.30,.17)*k*er;im=zemin('#070707');im=over(im,full('#3A3A3C'),kirik()*.55);im=over(im,full('#ECEBE7'),b)
    r=yc(1270,2140,330,84,4);im=over(im,full('#B3151B'),r);im=over(im,full('#F4F2EE'),put(text('ZAEE','knewave',300,.02),1270,2140,210));save(im,'maske')
def kartal():
    a=cv2.imread(O+'kartal.png')[...,::-1].astype('f4')/255;g=a.mean(-1);k=np.clip(np.load(O+'kartal.m.npy')*1.7,0,1);h_,w_=g.shape
    yy,xx=np.mgrid[0:h_,-424:424].astype('f4');c=296+(408-296)*sm(yy,190,345);sx=c+np.abs(xx);R=lambda z:cv2.remap(z.astype('f4'),sx.astype('f4'),yy,cv2.INTER_CUBIC,borderValue=0);g,k=R(g),R(k)
    w=2250;q=w/g.shape[1];cy=1640;f=lambda z:cv2.warpAffine(z.astype('f4'),np.array([[q,0,1200-w/2],[0,q,cy-q*h_/2]],'f4'),(W,H),flags=cv2.INTER_CUBIC).clip(0,1);g=f(g);k=f(k);er=aa((np.clip((1035-np.abs(X-1200)+70*noise(60,6,3))/260,-1,1.5)*1.9-.55+.42*noise(2.4,3)+.25*noise(5,4,2,3)),1.)*aa((np.clip((Y-262)/170,-1,1.5)*1.9-.4+.42*noise(2.4,5)),1.)
    b=fotokopi(np.clip(g*2.1,0,1),.40,4.5,.24,.20)*aa(k-.45,.3);kn=np.clip(aa(k-.45,.3)-cv2.erode(aa(k-.45,.3),np.ones((7,7))),0,1);b=np.maximum(b,kn*.8)*er;hw=np.interp(Y,[2380,2400,2470,2488,2500,2520,2545,2575,2610,2650,2700,2740,2800],[0,30,40,104,84,74,80,96,88,76,66,58,58]).astype('f4');b=b*(1-aa((hw-np.abs(X-1200))/2,1.));z=put(text('Z','manufacturing-consent',900),1200,1500,300,380);b=b*(1-grow(z,34));b=np.maximum(b,z)
    im=over(zemin(),full('#3A3A3C'),kirik(9)*.5);save(over(im,full('#F2F1EC'),b),'kartal')
if __name__=='__main__':globals()[sys.argv[1]]()
