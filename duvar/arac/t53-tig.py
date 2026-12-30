from masa import *
import cv2
random.seed(453);R=random.Random(53);rng=np.random.default_rng(53)
duvar('wood_table_001',1.3,(.4,.2),.5,1.0,.5,kab=.06)
PW=.440;PH=PW*1650/3800;e=kagit('k53',.002,.197,PW,PH,-1.2,.0010,(.0,.006,.0,.0),.0005)
def gen(n,V,F,m,sm=True):
    me=bpy.data.meshes.new(n);me.from_pydata(V.tolist(),[],F.tolist());me.materials.append(m);me.polygons.foreach_set('use_smooth',[sm]*len(F));me.update();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
def ip(n,a,b_,ro=.85):
    m,nt,b=mat(n);nt.links.new(mixc(nt,noisen(nt,700,3),a,b_),b.inputs['Base Color']);b.inputs['Roughness'].default_value=ro;b.inputs['Sheen Weight'].default_value=.18;b.inputs['Sheen Roughness'].default_value=.4;b.inputs['Specular IOR Level'].default_value=.15;bumps(nt,b,[(noisen(nt,3500,2),.35,.0003)]);return m
KI=ip('kirmizi',(.42,.006,.012),(.60,.014,.020));KO=ip('koyu',(.085,.004,.007),(.15,.008,.011));BE=ip('beyaz',(.74,.72,.68),(.86,.85,.82));YE=ip('yesil',(.004,.115,.070),(.008,.19,.115));YK=ip('yesilk',(.020,.070,.028),(.035,.105,.042))
def tup(P,r,sg=6,uc=True):
    # P: (N,K,3) yollar -> tek ağ
    P=np.asarray(P,float);N,K,_=P.shape;T=np.gradient(P,axis=1);T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-15;ref=np.where(abs(T[...,2:3])<.9,np.array([[[0,0,1.]]]),np.array([[[1.,0,0]]]));A=np.cross(T,ref);A/=np.linalg.norm(A,axis=2,keepdims=True)+1e-15;B=np.cross(T,A)
    rr=np.broadcast_to(np.asarray(r,float),(N,K)).copy()
    if uc:rr[:,0]*=.35;rr[:,-1]*=.35
    a=np.arange(sg)*2*np.pi/sg;V=P[:,:,None]+rr[:,:,None,None]*(A[:,:,None]*np.cos(a)[None,None,:,None]+B[:,:,None]*np.sin(a)[None,None,:,None])
    I=np.arange(N*K*sg).reshape(N,K,sg);J=np.roll(I,-1,2);F=np.stack([I[:,:-1],J[:,:-1],J[:,1:],I[:,1:]],-1).reshape(-1,4);return V.reshape(-1,3),F
def bukum(P,n_kat=2,a=.00055,r=.00072,tur=1.3,faz=0):
    # yolu iki katlı bükümlü ipe çevir
    P=np.asarray(P,float);N,K,_=P.shape;T=np.gradient(P,axis=1);T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-15;ref=np.array([[[.13,.21,.97]]]);A=np.cross(T,ref);A/=np.linalg.norm(A,axis=2,keepdims=True)+1e-15;B=np.cross(T,A);u=np.linspace(0,1,K)[None,:]
    L=[]
    for k in range(n_kat):
        th=2*np.pi*(tur*u+k/n_kat)+faz;L.append(P+a*(A*np.cos(th)[...,None]+B*np.sin(th)[...,None]))
    return tup(np.concatenate(L),r)
def ara(P,K):
    P=np.asarray(P,float);n=P.shape[1];u=np.linspace(0,n-1,K);i=np.minimum(u.astype(int),n-2);f=u-i;g=lambda j:P[:,np.clip(j,0,n-1)]
    f=f[None,:,None];p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2);return .5*(2*p1+(p2-p0)*f+(2*p0-5*p1+4*p2-p3)*f*f+(3*p1-p0-3*p2+p3)*f**3)
def hav(P,N,m,L=(.0018,.0042),r=.000035):
    n=len(P);d=N+rng.normal(0,.75,(n,3));d/=np.linalg.norm(d,axis=1)[:,None];l=rng.uniform(*L,n)[:,None];c=rng.normal(0,.35,(n,3));Q=np.stack([P+d*l*t+c*l*t*t for t in np.linspace(0,1,5)],1);Q[...,2]=np.maximum(Q[...,2],.0004);gen('hav',*tup(Q,r,3),m)
sc_=.00038;OX,OY=-.052,-.035;pm=lambda x,y:((x-435)*sc_+OX,(640-y)*sc_+OY)
IM=np.load('tex/k53c.npy').astype(int)
def kiraz(cx,cy,ex,RR=.0545):
    C=np.array([*pm(cx,cy),RR*.96]);ax=np.array(ex,float);ax/=np.linalg.norm(ax);e1=np.cross(ax,[0,1,.2]);e1/=np.linalg.norm(e1);e2=np.cross(ax,e1)
    pr=lambda t:RR*(1-.40*np.exp(-(t/.36)**2)-.03*np.exp(-((np.pi-t)/.5)**2))
    tt=np.linspace(.05,np.pi-.05,3000);X=pr(tt)*np.sin(tt);Y=pr(tt)*np.cos(tt);s=np.r_[0,np.cumsum(np.hypot(np.diff(X),np.diff(Y)))];h,w=.0043,.0047;nr=int(s[-1]/h);yol=[];mr=[];nor=[]
    def nokta(sv,ph,out):
        x=np.interp(sv,s,X);y=np.interp(sv,s,Y);g=1e-4;dx=np.interp(sv+g,s,X)-np.interp(sv-g,s,X);dy=np.interp(sv+g,s,Y)-np.interp(sv-g,s,Y);q=np.hypot(dx,dy)+1e-12;nx,ny=-dy/q,dx/q
        x=x+nx*out;y=y+ny*out;return C+(e1*np.cos(ph)[...,None]+e2*np.sin(ph)[...,None])*x[...,None]+ax*y[...,None],(e1*np.cos(ph)[...,None]+e2*np.sin(ph)[...,None])*nx[...,None]+ax*ny[...,None]
    for i in range(nr+1):
        s0=i*h+rng.normal(0,.0001);n=max(5,int(round(2*np.pi*np.interp(s0,s,X)/w)));rho=max(.002,np.interp(s0,s,X));ph=(np.arange(n)+.5*(i%2)+rng.normal(0,.05,n))/n*2*np.pi+i*.11;dw=w/rho
        for yan in(-1,1):
            U=[(.62,.05,-.0004),(.30,.13,.0010),(-.12,.28,.0014),(-.45,.44,.0007),(-.66,.50,-.0006)]
            P=[];
            for a,b_,c in U:p,nn=nokta(np.clip(s0+a*h,0,s[-1])*np.ones(n),ph+yan*b_*dw,c*np.ones(n)+rng.normal(0,.00008,n));P.append(p);nl=nn
            P=np.stack(P,1);yol.append(P)
            m=P[:,2];ix=np.clip(cx+(m[:,0]-C[0])/sc_*.985,0,892).astype(int);iy=np.clip(cy-(m[:,1]-C[1])/sc_*.985,0,1099).astype(int);c=IM[iy,ix];cl=np.where((c[:,1]>120)&(c[:,0]>170),2,np.where((c[:,0]<150)&(c[:,0]>c[:,1]),1,0));cl[(cl==2)&(np.hypot(ix-cx,iy-cy)>114)]=0;cl[m[:,2]<C[2]*.5]=0;mr.append(cl);nor.append(nokta(s0*np.ones(n),ph,np.zeros(n))[1])
    Y_=ara(np.concatenate(yol),12);c=np.concatenate(mr);No=np.concatenate(nor)
    for k,m in enumerate((KI,KO,BE)):
        if (c==k).any():
            gen('ilmek',*bukum(Y_[c==k],faz=rng.uniform(0,6,1)[0]),m);q=np.repeat(np.where(c==k)[0],3);hav(Y_[q,rng.integers(2,10,len(q))]+No[q]*.0008,No[q],m)
    t=np.linspace(.03,np.pi-.03,60);a=np.linspace(0,2*np.pi,97)[:-1];q=pr(t)-.0012;V=C+((e1*np.cos(a)[:,None]+e2*np.sin(a)[:,None])[None]*(q*np.sin(t))[:,None,None]+ax*(q*np.cos(t))[:,None,None]);I=np.arange(60*96).reshape(60,96);J=np.roll(I,-1,1);gen('ic',V.reshape(-1,3),np.stack([I[:-1],I[1:],J[1:],J[:-1]],-1).reshape(-1,4),KO)
    return C+ax*(RR*.60),ax
U1,a1=kiraz(310,782,(.29,.57,.77));U2,a2=kiraz(568,750,(-.20,.59,.78))
def kordon(P,m,r=.0014,a=.0015,adim=.0085,kat=3,n=260):
    P=ara(np.array(P,float)[None],n)[0];d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];Q=np.c_[[np.interp(np.linspace(0,d[-1],n),d,P[:,k]) for k in range(3)]].T;V,F=bukum(Q[None],kat,a,r,d[-1]/adim);gen('kordon',V,F,m);T=np.gradient(Q,axis=0);q=rng.integers(0,n,int(d[-1]/.00012));N=rng.normal(0,1,(len(q),3));N[:,2]=abs(N[:,2]);N/=np.linalg.norm(N,axis=1)[:,None];hav(Q[q]+N*(a+r*.6),N,m,(.001,.0028));return Q
DX,DY=pm(435,398);D=np.array([DX,DY,.0065])
def yukari(U,ax,m1,m2):return [U-ax*.004,U+ax*.012,(*pm(*m1),.060),(*pm(*m2),.027),D+(0,-.004,0),D+(.0,.006,0)]
kordon(yukari(U1,a1,(388,618),(422,505)),YE);kordon(yukari(U2,a2,(505,570),(468,480)),YE)
# düğüm: sap ucuna sarılmış ip
t=np.linspace(0,1,150);kordon(np.c_[D[0]+.0048*np.cos(t*2*np.pi*4),D[1]-.004+.010*t,.0062+.0048*np.sin(t*2*np.pi*4)],YK,.0008,.0008,.004,2,400)
def yaprak(b,u,W,yon,n=17):
    b,u=np.array(pm(*b)),np.array(pm(*u));L=np.linalg.norm(u-b);t=(u-b)/L;n_=np.array([-t[1],t[0]]);eg=yon*L*.07
    orta=lambda s:b+t*L*s+n_*eg*math.sin(math.pi*s);en=lambda s:W/2*(math.sin(math.pi*min(1,s*1.02)**.80))**.85+.0012
    zz=lambda s,v:.0024+.0046*math.sin(math.pi*s)*(1-.25*v*v)+.0010*math.sin(s*9+v*2)
    s_=np.linspace(-.05,1,14);P=[(*orta(max(0,s)),zz(max(0,s),0)+.0012) for s in s_];kordon(P,YE,.0009,.0009,.0055,2,200)
    kk=int(L/.0027)
    for y in(-1,1):
        yl=[]
        for i in range(kk):
            s=(i+.5)/kk*.95;w=en(min(1,s+.05));p0=orta(s);ile=.34*w
            P=[]
            for v in np.linspace(.02,1,6):
                q=p0+n_*y*w*v+t*ile*v**1.3;P.append((*q,zz(min(1,s+ile*v/L),v)+.0004*math.sin(v*12+i)))
            yl.append(P)
        yl=np.array(yl)+rng.normal(0,.00012,(kk,6,3));sec=np.arange(kk)%4==3
        for m,c in((YE,~sec),(YK,sec)):
            V,F=bukum(ara(yl[c],16),2,.00062,.00082,2.4);gen('trabzan',V,F,m);q=np.repeat(np.where(c)[0],22);k=rng.integers(0,6,len(q));N=rng.normal(0,.6,(len(q),3));N[:,2]=1;N/=np.linalg.norm(N,axis=1)[:,None];hav(yl[q,k]+(0,0,.0012),N,m,(.001,.0026))
        # kenar: tırtıklı zincir
        E=[];ns=kk*6
        for j in range(ns+1):
            s=j/ns*.95+.02;w=en(min(1,s+.03));ile=.34*w;di=.0011*abs(math.sin(j/ns*kk/2*math.pi));q=orta(s)+n_*y*(w+di)+t*ile;E.append((*q,zz(min(1,s+ile/L),1)+.0004))
        E.append((*(orta(1)+t*.002),.003));kordon(E,YK if y>0 else YE,.0008,.0008,.0050,2,420)
yaprak((398,452),(160,655),150*sc_,-1);yaprak((456,412),(638,437),82*sc_,1)
# --- keçe yazı
G=np.load('tex/k53.npy');mw=.226;ml=mw*G.shape[0]/G.shape[1];px=mw/G.shape[1];d=cv2.distanceTransform(np.uint8(G>.5),cv2.DIST_L2,5)*px;nx=1300;ny=int(nx*G.shape[0]/G.shape[1]);d=cv2.GaussianBlur(cv2.resize(d,(nx,ny),interpolation=cv2.INTER_AREA),(0,0),.8)[::-1]
X,Y=np.meshgrid(np.linspace(-mw/2,mw/2,nx),np.linspace(-ml/2,ml/2,ny));I=np.arange(nx*ny).reshape(ny,nx);F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1);nz=cv2.GaussianBlur(rng.normal(0,1,(ny,nx)).astype('f4'),(0,0),1.6);nz/=nz.std();Z=.0022*np.clip(d/.0007,0,1)**.5+.00012*nz;k=d>px*.3;f=F[k[:-1,:-1]&k[1:,1:]&k[:-1,1:]&k[1:,:-1]];us,inv=np.unique(f,return_inverse=True)
ke=ip('kece',(.40,.005,.010),(.58,.012,.018),.95);o=gen('yazi',np.c_[X.ravel(),Y.ravel(),Z.ravel()][us],inv.reshape(-1,4),ke);o.location=(OX+.002,-.196,.0006)
yk=np.argwhere(k&(rng.uniform(0,1,k.shape)<.03));P=np.c_[X[yk[:,0],yk[:,1]]+OX+.002,Y[yk[:,0],yk[:,1]]-.196,np.full(len(yk),.0026)];N=np.tile([0,0,1.],(len(P),1));hav(P,N,ke,(.0008,.0022),.00003)
# --- yumaklar, tığlar, başlangıç halkası
yarn(.150,.030,.034,(.52,.010,.016),.0006,.0013,[(.158,-.003,0),(.150,-.020,0),(.128,-.030,0),(.122,-.050,0),(.140,-.064,0),(.166,-.058,0)],3)
yarn(.206,-.018,.024,(.006,.155,.092),.0006,.0013,[(.212,-.040,0),(.224,-.060,0),(.214,-.084,0),(.196,-.092,0)],5)
def tig(x,y,rot,m,r=.0024,L=.150):
    o=boru([(0,.0002),(.0006,r*.8),(.003,r*1.05),(L*.34,r*1.05),(L*.36,r*1.35),(L*.44,r*1.35),(L*.46,r*1.05),(L*.90,r),(L*.945,r*.62),(L*.972,r*.60),(L*.982,r*.98),(L*.992,r*.7),(L,.0002)],m,40);k=boru([(L*.950,.0002),(L*.952,r*.55),(L*.966,r*.55),(L*.968,.0002)],simple('dl',(.02,.02,.02),.6),16);k.location=(0,-r*.5,r*.35);bpy.context.view_layer.update();yerles([o,k],x,y,r*1.4+.0006,rot)
al_=simple('alu',(.70,.52,.36),.24,1);gm=simple('gumus',(.68,.68,.70),.22,1);tig(.092,-.224,30,al_);tig(.112,-.246,25,gm,.0019,.135)
for x,y,c in((.150,-.120,(.80,.55,.06)),(.172,-.128,(.52,.010,.016)),(.160,-.140,(.006,.155,.092)),(.190,-.116,(.75,.74,.72))):torus(x,y,.0016,.0062,.0010,simple('halka%d'%int(x*1000),c,.3))
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k53f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
