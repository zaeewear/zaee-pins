from masa import *
random.seed(457);R=random.Random(57);rng=np.random.default_rng(57)
duvar(os.environ.get('DV','plywood'),1.2,(.3,.2),.5,.92,.5,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k57',.001,.197,PW,PH,-.8,.0010,(.0,.0,.006,.0),.0005)
def yun(n,c0,c1,r=.85,sh=.35):
    m,nt,b=mat(n);nt.links.new(mixc(nt,ramp(nt,noisen(nt,420,4),.3,.7,0,1),c0,c1),b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;b.inputs['Sheen Weight'].default_value=sh;b.inputs['Sheen Roughness'].default_value=.4;b.inputs['Specular IOR Level'].default_value=.15;return m
def gen(n,V,F,m,sm=True):
    me=bpy.data.meshes.new(n);me.from_pydata(V.tolist(),[],F.tolist());me.materials.append(m);me.polygons.foreach_set('use_smooth',[sm]*len(F));me.update();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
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
KO=[yun('ko0',(.010,.010,.011),(.026,.026,.027)),yun('ko1',(.034,.034,.035),(.075,.075,.076)),yun('ko2',(.110,.110,.112),(.190,.190,.190))]
BE=yun('beyaz',(.62,.59,.52),(.86,.83,.76))
# --- sünger altlık
sun,nt,b=mat('sunger');v=noisen(nt,520,4,1,1,.65);nt.links.new(mixc(nt,ramp(nt,v,.35,.6,0,1),(.52,.47,.38),(.72,.67,.57)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;bumps(nt,b,[(v,.8,.0009)])
TX,TY,TR=-.062,-.082,-1.4;SW,SH=.268,.262;bas=set(sc.objects);box(-SW/2,SW/2,-SH/2,SH/2,0,.0165,sun,.003)
# --- yün kumaş: hafif dalgalı yüzey + dikine yatmış tüyler
W,H=.246,.236;Z0=.0172
def kz(x,y):return Z0+.0016+.0007*np.sin(x*41+1.3)*np.sin(y*37+.4)+.0004*np.sin(x*93+y*71)
def kenar(n):return None
nx,ny=170,160;X,Y=np.meshgrid(np.linspace(-1,1,nx),np.linspace(-1,1,ny));q=lambda t,s:np.interp(t,np.linspace(-1,1,60),np.random.default_rng(s).normal(0,.0007,60))
XX=X*W/2+q(Y,1)*X;YY=Y*H/2+q(X,2)*Y;d=np.minimum((1-abs(X))*W/2,(1-abs(Y))*H/2);ZZ=np.where(d<.0025,Z0+(kz(XX,YY)-Z0)*np.sqrt(np.clip(d/.0025,0,1)),kz(XX,YY))
V=np.c_[XX.ravel(),YY.ravel(),ZZ.ravel()];I=np.arange(nx*ny).reshape(ny,nx);F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
kum,nt,b=mat('kumas');g=noisen(nt,300,6,1,.22,.6);nt.links.new(mixc(nt,ramp(nt,g,.35,.7,0,1),(.010,.010,.011),(.050,.050,.052)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.3;bumps(nt,b,[(g,.8,.0010)]);gen('kumas',V,F,kum)
def tuyler(n,m,L,r,ky=1.):
    x=rng.uniform(-W/2,W/2,n);y=rng.uniform(-H/2,H/2,n);P=np.c_[x,y,kz(x,y)-.0003];l=rng.uniform(*L,n)[:,None];a=rng.normal(-np.pi/2,.42*ky,n);d=np.c_[np.cos(a),np.sin(a),rng.uniform(.10,.42,n)];c=np.c_[rng.normal(0,.35,(n,2)),rng.uniform(-.30,-.05,n)]
    u=np.linspace(0,1,6);Q=np.stack([P+d*l*t+c*l*t*t for t in u],1);Q[...,2]=np.maximum(Q[...,2],Z0+.0002);gen('tuy',*tup(Q,r,3),m)
tuyler(75000,KO[0],(.004,.010),.000055);tuyler(60000,KO[1],(.004,.011),.000050);tuyler(52000,KO[2],(.004,.010),.000042)
# --- beyaz yün çizgiler
def egri(L,n=240):
    P=np.array(L,float)[None];K=ara(np.concatenate([P,0*P[...,:1]],-1),n)[0];s=np.r_[0,np.cumsum(np.hypot(*np.diff(K[:,:2],axis=0).T))];t=np.linspace(0,s[-1],n);return np.c_[np.interp(t,s,K[:,0]),np.interp(t,s,K[:,1])],s[-1]
SOL=[[(168,173),(200,181),(240,184),(272,182),(284,172),(288,155),(293,185),(306,204),(326,209),(345,201),(356,180),(378,176),(410,185),(440,206),(468,246),(484,278),(495,322)],
[(168,173),(186,192),(212,206),(246,213),(284,215),(318,232),(344,264),(356,300),(355,338),(342,364),(320,376),(298,366),(284,346),(276,322),(280,356),(294,384),(328,403),(378,413),(418,438),(448,482),(470,534),(492,604)],
[(492,340),(484,296),(462,262),(432,244),(404,250),(384,280),(379,316),(388,350),(410,388),(442,434),(470,492),(491,548)]]
SC=.215/650*.98;pk=lambda p,s:((s*(p[0]-493))*SC,(378-p[1])*SC+.004)
def serit(P,w,n,m,z=.0004,h=.0010,r=(.00004,.000075),tar=.10,kuy=False):
    N=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];Nn=np.c_[-T[:,1],T[:,0]];K=9;s0=rng.uniform(-.04,1.0,n);uc=1-(np.abs(rng.normal(0,.16,n)) if kuy else np.abs(rng.normal(0,.012,n)));ln=rng.uniform(.03,.09,n);u=np.clip(s0[:,None]+ln[:,None]*np.linspace(0,1,K)[None],0,np.maximum(uc,.05)[:,None])*(N-1);f=lambda A:np.interp(u.ravel(),np.arange(N),A).reshape(u.shape)
    kal=np.interp(np.arange(N),np.linspace(0,N,N//5),rng.uniform(.6,1.25,N//5));o=(rng.normal(0,.50,n)[:,None]+rng.normal(0,tar,(n,K)).cumsum(1))*w*f(kal)
    if kuy:o=o*(1+1.3*(u/(N-1))**2)
    x=f(P[:,0])+f(Nn[:,0])*o;y=f(P[:,1])+f(Nn[:,1])*o;zz=kz(x,y)+z+h*np.exp(-(o/w)**2)*rng.uniform(.1,1.1,(n,1))+rng.normal(0,.00010,(n,K));gen('lif',*tup(np.stack([x,y,zz],-1),rng.uniform(*r,(n,1)),4),m)
    q=int(n*.8);i=rng.integers(0,N,q);oo=rng.normal(0,.55,q)*w;p=np.c_[P[i]+Nn[i]*oo[:,None],np.zeros(q)];p[:,2]=kz(p[:,0],p[:,1])+.0010;hav(p,np.c_[Nn[i]*np.sign(oo)[:,None]*.5,np.zeros(q)]+np.array([0,-.9,.15]),m,(.0015,.0050),.000040)
for s in(1,-1):
    for k,L in enumerate(SOL):
        if s==-1 and k==1:continue
        P,l=egri([pk(p,s) for p in L]);serit(P,.00120,int(l*9500),BE)
# sağ alt kıvrım henüz işleniyor: yünün ucu iğneye kadar uzanıyor
L=[pk(p,-1) for p in SOL[1]];P,l=egri(L);kp=int(.60*240);serit(P[:kp],.00120,int(l*.60*9500),BE)
son=P[kp-1];E_=[tuple(P[kp-14]),tuple(P[kp-1]),(son[0]+.013,son[1]-.010),(son[0]+.018,son[1]-.028),(son[0]+.008,son[1]-.046),(son[0]-.010,son[1]-.056),(son[0]-.028,son[1]-.058)]
P2,l2=egri(E_);serit(P2,.0019,1500,BE,h=.0030,z=.0010,tar=.08,kuy=True)
# çizgilerin üstüne binen koyu tüyler: beyaz yün kumaşın içinde dursun
CP=np.concatenate([egri([pk(p,s_) for p in L])[0] for s_ in(1,-1) for L in SOL]);n=5200;i=rng.integers(0,len(CP),n);P=np.c_[CP[i]+rng.normal(0,.0012,(n,2))+[0,.003],np.zeros(n)];P[:,2]=kz(P[:,0],P[:,1])+.0006;hav(P,np.tile([0,-1.6,.45],(n,1)),KO[1],(.004,.009),.000045);hav(P[:2200]+[.0007,0,0],np.tile([0,-1.6,.45],(2200,1)),KO[0],(.004,.009),.00005)
P3,_=egri([pk(p,-1) for p in SOL[1][14:]],120)
teb=simple('tebesir',(.55,.55,.56),.95)
for i in range(4,len(P3)-3,4):
    a,b_=P3[i],P3[i+2];strand([(a[0],a[1],kz(a[0],a[1])+.0011),(b_[0],b_[1],kz(b_[0],b_[1])+.0011)],.00022,teb)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],TX,TY,.0006,TR)
def dun(p):
    a=math.radians(TR);return(TX+p[0]*math.cos(a)-p[1]*math.sin(a),TY+p[0]*math.sin(a)+p[1]*math.cos(a))
# --- keçe iğnesi (ahşap saplı)
ah,nt,b=mat('sap');g=noisen(nt,60,7,.25,5);nt.links.new(mixc(nt,g,(.32,.15,.06),(.55,.31,.14)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.38;b.inputs['Coat Weight'].default_value=.3
ce=simple('celik',(.68,.68,.70),.2,1);pir=simple('pirinc',(.74,.52,.22),.25,1)
def igneli(x,y,z,rot,tilt=0,uc=3):
    L=[boru([(0,.0002),(.0008,.0036),(.006,.0060),(.020,.0066),(.040,.0056),(.052,.0046),(.058,.0050)],ah,48),boru([(.0575,.0052),(.0580,.0056),(.0640,.0054),(.0655,.0044),(.0656,.0002)],pir,40)]
    for k in range(uc):
        a=2*math.pi*k/uc;o=boru([(.064,.00062),(.082,.00060),(.083,.00036),(.103,.00030),(.106,.00003)],ce,10);o.location=(0,.0022*math.cos(a),.0022*math.sin(a));L.append(o)
    bpy.context.view_layer.update();yerles(L,x,y,z,rot)
igneli(.118,-.092,.0072,-72,uc=3);igneli(.150,-.250,.0066,24,uc=1)
# --- yün tülekleri (tops)
def tulek(x,y,m,tur=2.6,R0=.010,R1=.030,kal=.0105,n=5200,s=1,kuy=1.):
    t=np.linspace(0,1,360);a=2*np.pi*tur*t*s+R.uniform(0,6);rr=R0+(R1-R0)*t;C=np.c_[x+rr*np.cos(a),y+rr*np.sin(a),.0008+kal*(.62+.30*(1-t)+.10*np.sin(t*21))]
    T=C[-1]-C[-2];T/=np.linalg.norm(T);dr=np.array([-T[1],T[0],0])*s;ek=[C[-1]+T*.050*u*kuy+dr*(.010*np.sin(u*3))+np.array([0,0,-.3*kal*u]) for u in np.linspace(.03,1,90)];C=np.r_[C,ek];N=len(C);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];A=np.cross(T,[0,0,1.]);A/=np.linalg.norm(A,axis=1)[:,None];B=np.cross(T,A)
    K=11;s0=rng.uniform(-.02,1,n);u=np.clip(s0[:,None]+rng.uniform(.05,.13,n)[:,None]*np.linspace(0,1,K)[None],np.abs(rng.normal(0,.012,n))[:,None],1-np.abs(rng.normal(0,.07,n))[:,None])*(N-1);f=lambda M:np.stack([np.interp(u.ravel(),np.arange(N),M[:,k]).reshape(u.shape) for k in range(3)],-1)
    ph=rng.uniform(0,6.283,n)[:,None]+u*.05+rng.normal(0,.20,(n,K)).cumsum(1);q=np.sqrt(rng.uniform(.25,1.0,n))[:,None]*kal*.62*(1-.45*np.clip(u/(N-1)-.80,0,1)/.2)*(1+.16*np.sin(u*.11+R.uniform(0,6))+.10*np.sin(u*.27))*(1+rng.normal(0,.05,(n,K)).cumsum(1))
    P=f(C)+f(A)*(q*np.cos(ph))[...,None]+f(B)*(q*np.sin(ph)*.78)[...,None];P[...,2]=np.maximum(P[...,2],.0008);gen('tulek',*tup(P,rng.uniform(.00006,.00011,(n,1)),4),m)
    ic=boru([(0,.0001)]+[(i/60,0) for i in ()]+[(.001,.0001)],m,6) if 0 else None
    k=n//2;i=rng.integers(0,N,k);phi=rng.uniform(0,6.283,k);Nn=A[i]*np.cos(phi)[:,None]+B[i]*np.sin(phi)[:,None];hav(C[i]+Nn*kal*.55,Nn+T[i]*.8,m,(.004,.014),.000036)
tulek(.162,.040,BE,2.4,.009,.031,.0125,15000)
tulek(.190,-.046,KO[1],2.2,.008,.026,.0115,13000,s=-1)
tulek(.118,-.052,KO[0],1.7,.007,.016,.0090,8000,kuy=.6)
# --- iğne keçe minik kalp
hx,hy,hs=.190,-.150,.0021
g=np.linspace(-1.25,1.25,150);GX,GY=np.meshgrid(g,g);ax_,ay_=GX*1.05,GY*1.10+.16;fz=1-(np.sqrt(ax_**2+(ay_-.62*np.sqrt(np.abs(ax_)+.012)+.10)**2))/.98
hh=.0125*np.sqrt(np.clip(fz*1.7,0,1))+.0004*np.sin(GX*19)*np.sin(GY*23);S=.022
V=np.c_[(hx+GX*S).ravel(),(hy+GY*S).ravel(),(.0006+hh).ravel()];I=np.arange(150*150).reshape(150,150);F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4);ok=(fz.ravel()>-.012);F=F[ok[F].all(1)]
kk,nt,b=mat('kecekalp');v=noisen(nt,900,6,1,1,.65);nt.links.new(mixc(nt,v,(.60,.57,.50),(.84,.81,.74)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.4;bumps(nt,b,[(v,.8,.0008)]);gen('kalp',V,F,kk)
ii=np.flatnonzero(fz.ravel()>0);ii=rng.choice(ii,9000);p=V[ii]+np.c_[rng.normal(0,.0002,(9000,2)),np.zeros(9000)-.0002];nn=np.c_[(p[:,0]-hx)/S,(p[:,1]-hy)/S,.5*np.ones(9000)];hav(p,nn*.8,BE,(.0012,.0040),.000040)
# --- dökülen lifler
for m,c in((BE,60),(KO[1],50)):
    p=np.c_[rng.uniform(.085,.235,c),rng.uniform(-.27,.08,c),np.full(c,.0010)];hav(p,rng.normal(0,1,(c,3))*[1,1,.02],m,(.004,.012),.00005)
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k57f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.08')),f=10)
