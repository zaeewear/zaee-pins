from masa import *
import pickle
random.seed(458);R=random.Random(58);rng=np.random.default_rng(58)
duvar(os.environ.get('DV','concrete_wall_008'),1.3,(.4,.1),.6,.72,.6,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k58',-.001,.197,PW,PH,1.0,.0010,(.0,.006,.0,.0),.0005)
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

bas=set(sc.objects);W,H=.264,.250;Z0=.0006
# --- siyah şardonlu kumaş
def kz(x,y):return Z0+.0016+.0010*np.sin(x*27+1.3)*np.sin(y*23+.4)+.0004*np.sin(x*63+y*48)
nx,ny=200,190;X,Y=np.meshgrid(np.linspace(-1,1,nx),np.linspace(-1,1,ny));q=lambda t,s:np.interp(t,np.linspace(-1,1,40),np.random.default_rng(s).normal(0,.0005,40))
XX=X*W/2+q(Y,1)*X+.0016*np.sin(Y*2.2)*X;YY=Y*H/2+q(X,2)*Y;d=np.minimum((1-abs(X))*W/2,(1-abs(Y))*H/2);ZZ=np.where(d<.0022,Z0+(kz(XX,YY)-Z0)*np.sqrt(np.clip(d/.0022,0,1)),kz(XX,YY))
I=np.arange(nx*ny).reshape(ny,nx);F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
kum,nt,b=mat('kumas');g=noisen(nt,900,5,1,.5,.6);nt.links.new(mixc(nt,g,(.0045,.0045,.005),(.017,.017,.018)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.12;b.inputs['Specular IOR Level'].default_value=.15;bumps(nt,b,[(g,.7,.0004)]);gen('kumas',np.c_[XX.ravel(),YY.ravel(),ZZ.ravel()],F,kum)
SI=simple('siyahtuy',(.012,.012,.013),.9);n=60000;P=np.c_[rng.uniform(-W/2,W/2,n),rng.uniform(-H/2,H/2,n),np.zeros(n)];P[:,2]=kz(P[:,0],P[:,1])-.0001;hav(P,np.tile([.2,-.5,.8],(n,1)),SI,(.0006,.0016),.000028)
# --- beyaz saten parçalar
sat,nt,b=mat('saten');w1=noisen(nt,1500,3,1,.06);nt.links.new(mixc(nt,noisen(nt,30,3),(.50,.485,.455),(.60,.585,.555)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42;b.inputs['Anisotropic'].default_value=.4;b.inputs['Sheen Weight'].default_value=.2;b.inputs['Specular IOR Level'].default_value=.45;bumps(nt,b,[(noisen(nt,42,3,1,.6),.55,.0030),(noisen(nt,130,4),.35,.0012),(w1,.5,.00018)])
IP=simple('sarma',(.66,.645,.61),.40,0,Sheen_Weight=.2)
G,A_,s1,s2=pickle.load(open('tex/k58.pkl','rb'))
def hat(c,sc_,cx,cy,ay=1,rot=0,ad=.0003):
    from scipy.ndimage import gaussian_filter1d as gf
    c=np.stack([gf(c[:,k],5,mode='wrap') for k in(0,1)],1);p=np.c_[(c[:,0]-cx)*sc_*ay,(cy-c[:,1])*sc_];a=math.radians(rot);p=p@np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]]);p=np.r_[p,p[:1]];s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];t=np.arange(0,s[-1],ad);p=np.c_[np.interp(t,s,p[:,0]),np.interp(t,s,p[:,1])]
    if np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])<0:p=p[::-1]
    return p
def parca(p,m,z=kz,kab=.0011,ofs=.0003,kir=1.,ters=None):
    # dış hattan ızgara ağ: kenar noktaları hatta çekilir
    st=.00065;x0,y0=p.min(0)-.002 if ters is None else np.array(ters[:2]);x1,y1=p.max(0)+.002 if ters is None else np.array(ters[2:]);xs=np.arange(x0,x1,st);ys=np.arange(y0,y1,st);X,Y=np.meshgrid(xs,ys);ms=np.uint8(np.zeros((len(ys)*4,len(xs)*4)));cv2.fillPoly(ms,[np.int32((p-[x0,y0])/st*4+2)],1)
    if ters is not None:ms=1-ms
    D=cv2.distanceTransform(ms,cv2.DIST_L2,5)*st/4;Do=cv2.distanceTransform(1-ms,cv2.DIST_L2,5)*st/4;ix=np.clip((np.arange(len(xs))*4+2),0,ms.shape[1]-1);iy=np.clip(np.arange(len(ys))*4+2,0,ms.shape[0]-1);di=D[np.ix_(iy,ix)];do=Do[np.ix_(iy,ix)]
    from scipy.spatial import cKDTree
    V=np.c_[X.ravel(),Y.ravel()];kk=do.ravel()>0;_,j=cKDTree(p).query(V[kk]);ya=do.ravel()[kk]<st*1.6;vk=V[kk];vk[ya]=p[j][ya];V[kk]=vk
    h=z(V[:,0],V[:,1])+ofs+kab*(1-np.exp(-di.ravel()/.0022))+kir*(1-np.exp(-di.ravel()/.002))*(.00035*np.sin(V[:,0]*310+3*np.sin(V[:,1]*120))*np.sin(V[:,1]*260+2*np.sin(V[:,0]*140)))
    ok=(do.ravel()<st*1.6);I=np.arange(X.size).reshape(X.shape);F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4);F=F[ok[F].all(1)&(di.ravel()[F]>0).any(1)];return gen('parca',np.c_[V,h],F,m)
def sarma(p,m,bas_=0.,son_=1.,w=.0025):
    # kenarı örten sık sarma dikiş; köşelerde yelpaze
    from scipy.ndimage import gaussian_filter1d as gf
    n=len(p);T=np.roll(p,-3,0)-np.roll(p,3,0);T=np.stack([gf(T[:,k],2.2,mode='wrap') for k in(0,1)],1);T/=np.linalg.norm(T,axis=1)[:,None]+1e-12;N_=np.c_[T[:,1],-T[:,0]];i=np.linspace(int(bas_*n),int(son_*n)-1,int((son_-bas_)*n*.68)).astype(int);c=p[i];nn=N_[i];k=len(i);ic=(w*.62+rng.normal(0,.00007,k))[:,None];di=(w*.38+rng.normal(0,.00007,k))[:,None]
    u=np.linspace(-1,1,9);Q=[]
    i=i[::1]
    for a in u:
        t=(a+1)/2;q=c-nn*ic*(1-t)+nn*di*t;q=q+T[i]*(.00016*a);Q.append(np.c_[q,kz(q[:,0],q[:,1])+.0003+.00125*np.sqrt(max(0,1-a*a*.98))+.0004*(1-t)])
    gen('sarma',*tup(np.stack(Q,1),rng.uniform(.000185,.000215,(k,1)),6),m)
def teyel(p,ic,m,ad=.0052,z=.0016,b0=0,b1=1):
    # içeriden kaba teyel dikişi
    msk=None;T=np.roll(p,-4,0)-np.roll(p,4,0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-12;q=p+np.c_[-T[:,1],T[:,0]]*ic;kk=[int(v) for v in np.arange(b0*len(p),b1*len(p)-14,ad/.0003)]
    for i in kk:
        a,b_=q[i],q[min(i+11,len(q)-1)]
        if min(np.linalg.norm(p-a,axis=1).min(),np.linalg.norm(p-b_,axis=1).min())<ic*.85:continue
        h=lambda v,d:(v[0],v[1],kz(v[0],v[1])+d);strand([h(a,.0008),h(a*.75+b_*.25,z+.0004),h(a*.25+b_*.75,z+.0004),h(b_,.0008)],.00020,m)
AC=np.concatenate(G);cx,cy=(AC[:,0].min()+AC[:,0].max())/2,(AC[:,1].min()+AC[:,1].max())/2;SC=.230/np.ptp(AC[:,0])
G=sorted(G,key=lambda c:c[:,0].mean());KR=simple('teyelip',(.55,.03,.035),.6)
for k,c in enumerate(G):
    p=hat(c,SC,cx,cy);p[:,1]+=.062;parca(p,sat)
    if k<len(G)-1:sarma(p,IP)
    else:
        i=np.argmin(np.abs(p[:,0]-p[:,0].max()));p=np.roll(p,-i,0);sarma(p,IP,.0,.62);UC=p[int(.62*len(p))-1];teyel(p,.0033,KR,b0=.64,b1=.99)
c=max(A_,key=len);fx,fy=c.mean(0);FS=.120/np.ptp(c[:,1])
pl=hat(c,FS,fx,fy,-1,-12);pl+=[-.066,-.060];parca(pl,sat);sarma(pl,IP)
pr=hat(c,FS,fx,fy,1,12);pr+=[.066,-.060];parca(pr,sat,ofs=.0005,kab=.0008,kir=1.6);teyel(pr,.0034,KR)
# iğne + iplik
ce=simple('celik',(.70,.70,.72),.18,1)
a=UC;ux,uy=a[0]-.004,a[1]-.030
o=boru([(0,.00005),(.004,.00036),(.030,.00042),(.0335,.00050),(.0350,.00044),(.0356,.0001)],ce,14);yerles([o],.004,-.092,kz(0,0)+.0014,97)
E1=np.array([.004+.0338*math.cos(math.radians(97)),-.092+.0338*math.sin(math.radians(97))])
def eg(L):
    P=ara(np.array([[(*p,0) for p in L]]),60)[0];return [(x,y,kz(x,y)+.0008+(.0006 if i<4 else 0)) for i,(x,y,_) in enumerate(P)]
strand(eg([a,(a[0]-.006,a[1]-.010),(.022,-.004),(.004,-.016),(-.010,-.032),(-.006,-.046),tuple(E1),(.010,-.066),(.014,-.080),(.022,-.092)]),.00019,IP)
for (x,y,r,cl) in((.074,-.032,155,(.75,.02,.03)),(.062,-.068,28,(.75,.02,.03)),(.058,-.096,160,(.80,.80,.78))):igne(x,y,r,cl,kz(x,y)-.0002)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],-.068,-.086,0,-1.8)
# --- artan saten: içinden alev kesilmiş
bas=set(sc.objects);pf=hat(c,FS,fx,fy,1,4);sat2=sat
def dz(x,y):return .0012+.0007*np.sin(x*150+2*np.sin(y*60))*np.sin(y*95)+.0007+.0013*(1+np.sin(x*62+1)*np.sin(y*44+.5))+.0026*np.clip((np.abs(x)-.034)/.02,0,1)**2
parca(pf,sat2,z=dz,ofs=0,kab=0,kir=.5,ters=(-.047,-.074,.049,.076))
# kenardan atan iplikler
L=[]
for _ in range(150):
    k=R.randrange(4);t=R.uniform(-1,1);x,y=((t*.047,.0755),(t*.047,-.0735),(.0485,t*.074),(-.0465,t*.074))[k];d_=((0,1),(0,-1),(1,0),(-1,0))[k];l=R.uniform(.0008,.0035);L.append([(x-d_[0]*.001+d_[0]*l*u+R.gauss(0,.0002),y-d_[1]*.001+d_[1]*l*u+R.gauss(0,.0002),max(.0004,dz(x,y)-.0006*u)) for u in np.linspace(0,1,5)])
gen('sacak',*tup(np.array(L),.00006,4),IP)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],.164,.004,.0006,-5)
makas(.176,-.158,112,L=.080,ac=20)
makara(.110,-.112,(.78,.76,.72),20);makara(.112,-.158,(.010,.010,.011),20,H=.044)
# --- saten kırpıntıları
for _ in range(9):
    x,y=R.uniform(.095,.225),R.uniform(-.25,-.085);a=R.uniform(0,6.28);q=np.array([(0,0),(R.uniform(.006,.013),R.uniform(-.001,.002)),(R.uniform(.002,.006),R.uniform(.003,.007))]);o=obj('kirp',[(x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a),.0010+.0006*R.random()) for u,v in q],[(0,1,2)],sat)
for i in range(16):
    x,y=(R.uniform(.09,.23),R.uniform(-.25,-.10)) if i%2 else (R.uniform(-.20,.05),R.uniform(-.262,-.232));a=R.uniform(0,6.28);l=R.uniform(.004,.012);strand([(x+l*u*math.cos(a+.9*u),y+l*u*math.sin(a+.7*u),.0009) for u in(0,.35,.7,1)],.00018,R.choice([IP,IP,KR]))
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k58f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.05')),f=10)
