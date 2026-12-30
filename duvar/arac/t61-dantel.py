from masa import *
import cv2
class MP:
    # şekil içi testi: 4 kat büyütülmüş uzaklık haritası
    def __init__(s,P):
        m=np.zeros((4000,2400),'u1');cv2.fillPoly(m,[np.int32(np.round(P*4))],1);s.d=cv2.distanceTransform(m,cv2.DIST_L2,5)/4
    def contains_points(s,P,radius=0):
        P=np.asarray(P,float);i=np.clip((P*4).round().astype(int),0,(2399,3999));return s.d[i[:,1],i[:,0]]>max(0,-radius)
    def contains_point(s,p,radius=0):return bool(s.contains_points([p],radius)[0])
random.seed(461);R=random.Random(61);rng=np.random.default_rng(61)
duvar(os.environ.get('DV','plastered_wall_04'),1.3,(.2,.5),.5,.92,.5,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k61',.001,.197,PW,PH,-.9,.0010,(.0,.006,.0,.0),.0005)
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

bas=set(sc.objects);YR=.141;Z0=.0
def kz(x,y):r=np.hypot(x,y)/YR;return .0185*(1-np.clip(r,0,1)**5)**.5+.0008
# --- yastık
ke,nt,b=mat('keten');w1=noisen(nt,1700,2,1,.05);w2=noisen(nt,1700,2,.05,1);nt.links.new(mixc(nt,w1,mixc(nt,w2,(.115,.150,.125),(.170,.210,.175)),(.215,.255,.215)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.2;bumps(nt,b,[(w1,.35,.0003),(w2,.35,.0003),(noisen(nt,22,3),.4,.003)])
lathe([(.0001,.0193)]+[(YR*t,float(kz(YR*t,0))-.0002) for t in np.linspace(.04,.9995,60)]+[(YR*1.002,.0)],0,0,0,ke,160)
fit=simple('fitil',(.60,.55,.45),.85);lathe([(YR*1.004+.0021*math.cos(t),.0026+.0021*math.sin(t)) for t in np.linspace(0,2*math.pi,20)],0,0,0,fit,200)
# --- desen kartı
KX,KY=.088,.106;nx,ny=110,130;X,Y=np.meshgrid(np.linspace(-KX,KX,nx),np.linspace(-KY,KY,ny));sX=.012;ko=np.hypot(np.maximum(abs(X)-(KX-sX),0),np.maximum(abs(Y)-(KY-sX),0));Z=kz(X,Y)+.0004
I=np.arange(nx*ny).reshape(ny,nx);F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4);
kr,nt,b=mat('kart');nt.links.new(mixc(nt,noisen(nt,30,5),(.62,.56,.44),(.74,.69,.58)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.7;bumps(nt,b,[(noisen(nt,600,4),.25,.0003)]);o=gen('kart',np.c_[X.ravel(),Y.ravel(),Z.ravel()],F,kr)
# --- kanat hattı (üründen)
KP=[(232,84),(244,74),(262,73),(285,80),(320,115),(355,155),(390,200),(415,240),(430,280),(436,330),(431,376),(421,393),(408,384),(405,398),(416,420),(417,450),(405,473),(390,466),(388,488),(405,510),(419,536),(414,560),(399,562),(382,543),(376,565),(372,600),(366,650),(358,700),(352,745),(362,785),(385,820),(390,838),(375,846),(355,832),(338,800),(334,805),(341,840),(358,880),(358,900),(342,913),(325,896),(312,852),(306,806),(302,822),(284,812),(262,770),(250,712),(249,668),(247,696),(236,703),(225,682),(217,640),(219,590),(214,612),(203,610),(194,585),(189,545),(196,505),(190,543),(180,540),(173,500),(173,465),(184,425),(178,470),(167,460),(163,420),(168,390),(182,355),(174,392),(163,378),(161,345),(168,315),(184,288),(172,318),(162,300),(164,272),(188,235),(172,255),(163,240),(168,215),(194,190),(180,192),(168,184),(170,169),(184,166),(198,166),(206,146),(216,118),(231,98)]
s_=.000236
def yer(p,ay):p=np.asarray(p,float);x=(p[...,0]-436)*s_-.0105;return np.stack([x*(-ay),(492-p[...,1])*s_+.0],-1)
def egri(P,n,kapali=False):
    P=np.asarray(P,float);Q=np.r_[P[-2:],P,P[:3]] if kapali else P;K=ara(Q[None],len(Q)*24)[0]
    if kapali:K=K[2*24*len(Q)//(len(Q)-1)-0:];
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(K,axis=0).T))];t=np.linspace(0,s[-1],n);return np.c_[np.interp(t,s,K[:,0]),np.interp(t,s,K[:,1])]
def kapali(P,n):
    P=np.asarray(P,float);m=len(P);u=np.arange(n)*m/n;i=u.astype(int);f=(u-i)[:,None];g=lambda j:P[j%m];p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2);return .5*(2*p1+(p2-p0)*f+(2*p0-5*p1+4*p2-p3)*f*f+(3*p1-p0-3*p2+p3)*f**3)
HP=kapali(KP,1500);YOL=MP(HP)
SIY=yun('ipsiyah',(.0045,.0045,.005),(.016,.016,.018),.7,.25);KES=560.   # sağ kanatta örgünün geldiği satır
def tupler(L,r,m,sg=5):
    B={}
    for P in L:B.setdefault(len(P),[]).append(P)
    for k,Q in B.items():gen('ip',*tup(np.array(Q),r,sg),m)
def yatir(p,ay,dz):q=yer(p,ay);return np.c_[q,kz(q[:,0],q[:,1])+dz]
# çiçekli dallar (kanat uzayında, piksel)
YAP=[];SAP=[];CIC=[]
def yaprak(c,a,l,g):YAP.append((c,a,l,g))
def dal(P,n,l0,ters=1):
    C=egri(P,200);SAP.append(C);T=np.gradient(C,axis=0)
    for k in range(n):
        i=int(12+(180)*k/(n-1));a=math.atan2(T[i,1],T[i,0]);yon=ters*(1 if k%2 else -1);yaprak(C[i],a+yon*R.uniform(.65,.95),l0*R.uniform(.8,1.12),.40)
    yaprak(C[-1],math.atan2(T[-1,1],T[-1,0]),l0,.40)
def cicek(c,r,n=6):CIC.append((np.array(c,float),r,n,R.uniform(0,1)))
dal([(300,98),(322,150),(352,205),(362,262),(350,318),(356,368)],11,21);dal([(236,250),(214,310),(212,372),(226,430)],9,20);dal([(392,238),(404,290),(398,344)],6,19)
dal([(226,470),(214,520),(232,590),(252,640)],8,19);dal([(262,432),(300,468),(336,452),(372,420)],7,20);dal([(300,560),(330,590),(348,640),(338,700)],8,18);dal([(276,640),(284,700),(300,756),(326,800)],8,17);dal([(210,205),(232,176),(246,142)],4,17)
cicek((252,402),27);cicek((214,300),19,5);cicek((284,540),29);cicek((372,318),17,5);cicek((306,668),21);cicek((204,480),15,5);cicek((342,498),18,5);cicek((322,392),14,5);cicek((332,838),11,5)
SPR=[]
def spiral(c,r0,r1,a0,tur):
    t=np.linspace(0,1,90);a=a0+tur*2*np.pi*t;r=r0+(r1-r0)*t**.8;SPR.append(np.c_[c[0]+r*np.cos(a),c[1]+r*np.sin(a)])
spiral((262,196),32,5,3.6,-1.25);spiral((262,196),25,3.5,3.6,-1.15);spiral((300,232),19,3.5,4.4,1.3);spiral((300,232),14,3,4.4,1.2)
for u in np.linspace(0,1,15):
    i=int(u*70);SPR.append(np.linspace(SPR[0][i],SPR[1][i],6))
def icte(P,ic=0):return YOL.contains_points(P,radius=ic)
def kanat(ay,kes):
    dgr=lambda P:kes is None or P[:,1].max()<kes+10*math.sin(P[:,0].mean()*.09)
    # tül: altıgen ağ
    a=5.0;E=[];ii,jj=np.mgrid[-2:80,-2:140];cx=150+ii*a*math.sqrt(3)+(jj%2)*a*math.sqrt(3)/2;cy=60+jj*a*1.5;L=[]
    for x,y in zip(cx.ravel(),cy.ravel()):
        if not(155<x<445 and 60<y<925):continue
        K=[(x+a*math.sin(t),y-a*math.cos(t)) for t in np.arange(4)*math.pi/3];L+=[(K[0],K[1]),(K[1],K[2]),(K[2],K[3])]
    L=np.array(L);ok=icte(L[:,0],0)|icte(L[:,1],0);L=L[ok]
    if kes is not None:L=L[L[...,1].max(1)<kes+10*np.sin(L[...,0].mean(1)*.09)]
    m=np.stack([L[:,0]*(1-t)+L[:,1]*t for t in(0,.5,1)],1);m+=rng.normal(0,.22,m[:, :, :].shape)*np.array([.4,1,.4])[None,:,None];q=yer(m,ay);P=np.concatenate([q,(kz(q[...,0],q[...,1])+.0009+np.array([0,.00012,0])[None])[...,None]],-1);gen('tul',*tup(P,.000105,5,False),SIY)
    D=[];K2=[];K3=[]
    def dolgu(kon,ek):
        # kapalı şekli atkı ipiyle sıkça doldur
        for A,B in ek:
            t=np.linspace(0,1,7)[:,None];p=A*(1-t)+B*t
            if dgr(p) and icte(p,-1.5).all():D.append(yatir(p,ay,.00125+.00022*np.sin(t[:,0]*math.pi)))
        if dgr(kon) and icte(kon,-1).mean()>.93:K2.append(yatir(kon,ay,.0014))
    for c,an,l,g in YAP:
        d=np.array([math.cos(an),math.sin(an)]);n=np.array([-d[1],d[0]]);t=np.linspace(0,1,25);w=l*g*.62*np.sin(np.pi*t**.85)**.9;S=c+d*2;kon=np.r_[S+d*(l*t)[:,None]+n*w[:,None],(S+d*(l*t)[:,None]-n*w[:,None])[::-1]]
        ek=[]
        for k in range(1,int(l/1.15)):
            u=k*1.15/l;ww=l*g*.62*math.sin(math.pi*u**.85)**.9;ek+=[(S+d*l*u,S+d*(l*u+ww*.35)+n*ww),(S+d*l*u,S+d*(l*u+ww*.35)-n*ww)]
        dolgu(kon,ek);p=S+d*(l*t)[:,None]
        if dgr(p) and icte(p,-1).all():K2.append(yatir(p[::2],ay,.0016))
    for c,r,n,f in CIC:
        for k in range(n):
            an=f+2*math.pi*k/n;d=np.array([math.cos(an),math.sin(an)]);nn=np.array([-d[1],d[0]]);t=np.linspace(0,2*math.pi,30);w=r*math.sin(math.pi/n)*.84;kon=c+d*(r*.62+r*.40*np.cos(t))[:,None]+nn*(w*np.sin(t)*(.80+.2*np.cos(t)))[:,None];ek=[]
            for z in np.arange(-w*.9,w*.9,1.15):
                h=r*.40*math.sqrt(max(0,1-(z/w)**2));A=c+d*(r*.62-h)+nn*z*.62;ek.append((A,c+d*(r*.62+h)+nn*z))
            dolgu(kon,ek)
        t=np.linspace(0,2*math.pi*2.2,34);kon=c+np.c_[np.cos(t),np.sin(t)]*(r*.24)
        if dgr(kon) and icte(kon,-1).all():K3.append(yatir(kon,ay,.0019))
    for C in SAP:
        p=C[::5] if kes is None else C[C[:,1]<kes][::5]
        if len(p)>4:ok=icte(p,-1);K3.append(yatir(p[ok],ay,.0015))
    for C in SPR:
        if icte(C,-1).all():(K3 if len(C)>10 else D).append(yatir(C[::2] if len(C)>10 else C,ay,.0015))
    tupler(D,.00013,SIY,4);tupler(K2,.00020,SIY);tupler(K3,.00030,SIY,6)
    # kalın kontur (çift büküm)
    H=np.r_[HP,HP[:2]];pr=[H] if kes is None else []
    if kes is not None:
        ic=H[:,1]<kes+8;k0=np.flatnonzero(~ic)
        A=np.r_[H[k0[-1]+1:-2],H[:k0[0]]];pr=[A]
    for A in pr:
        T=np.gradient(A,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;N=np.c_[-T[:,1],T[:,0]];f=np.arange(len(A))*.62
        for z,r in((0,.00062),):
            for k in range(3):
                q=yatir(A+N*(1.9*np.cos(f+k*2.094))[:,None],ay,0);q[:,2]+=.0016+.00042*np.sin(f+k*2.094);gen('kontur',*tup(q[None],.00050,7),SIY)
    return pr
kanat(1,None);pr=kanat(-1,KES)
# kart üstünde kalan çizim + iğne delikleri
mur=simple('murekkep',(.10,.13,.25),.7);A=HP[HP[:,1]>KES-6];kop=np.flatnonzero(np.hypot(*np.diff(A,axis=0).T)>8);
for P in np.split(A,kop+1):
    if len(P)>6:q=yatir(P,-1,.00085);gen('ciz',*tup(q[None],.00024,6),mur)
dl=simple('delik',(.05,.04,.035),.9);L=[]
for c,r,n,f in CIC:
    if c[1]>KES+10:
        for t in np.arange(0,2*math.pi,.33):
            p=c+np.array([math.cos(t),math.sin(t)])*r*(.8+.2*math.cos(n*t))
            if YOL.contains_point(p,radius=-3):q=yer(p,-1);o=lathe([(.0001,.0001),(.00036,.0)],q[0],q[1],float(kz(*q))+.0005,dl,10)
for C in SAP:
    for p in C[::13]:
        if p[1]>KES+12 and YOL.contains_point(p,radius=-3):q=yer(p,-1);lathe([(.0001,.0001),(.00036,.0)],q[0],q[1],float(kz(*q))+.0005,dl,10)
# --- toplu iğneler
pir=simple('pirinc',(.80,.58,.24),.22,1);ce=simple('celik',(.70,.70,.72),.2,1);inci=simple('inci',(.80,.77,.70),.18,0,Coat_Weight=.6)
def toplu(x,y,m,r=.0011):
    z=float(kz(x,y));dx,dy=R.gauss(0,.0016),R.gauss(.0012,.0014);h=R.uniform(.0065,.0085);strand([(x,y,z-.001),(x+dx*.5,y+dy*.5,z+h*.5),(x+dx,y+dy,z+h)],.00022,ce);bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=r,location=(x+dx,y+dy,z+h));o=bpy.context.object;o.data.materials.append(m);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
s=np.arange(0,len(HP),17)
for i in s:
    p=HP[i];c=np.array([300,p[1]]);y_=p+(p-c)/np.linalg.norm(p-c)*3.5
    if p[1]<KES+4:toplu(*yer(y_,-1),pir)
for i in s[::3]:
    p=HP[i];c=np.array([300,p[1]]);toplu(*yer(p+(p-c)/np.linalg.norm(p-c)*3.5,1),pir)
# --- iğler (kopanaki)
ag=[]
for k,(c0,c1) in enumerate((((.30,.14,.06),(.48,.26,.12)),((.42,.24,.11),(.62,.40,.21)),((.12,.045,.02),(.24,.10,.045)))):
    m,nt,b=mat('ig%d'%k);nt.links.new(mixc(nt,noisen(nt,90,6,.2,4),c0,c1),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.35;b.inputs['Coat Weight'].default_value=.35;ag.append(m)
bon=[simple('bon%d'%k,c,.08,0,Coat_Weight=1) for k,c in enumerate(((.60,.02,.03),(.02,.07,.30),(.75,.72,.66),(.02,.02,.022)))]
def ig(x,y,z,rot,m,eg=0.,bn=0):
    A=boru([(0,.0002),(.0004,.0017),(.0016,.0021),(.0028,.0017),(.0034,.0012),(.0044,.0013),(.0054,.0022),(.0062,.0022),(.0066,.0013),(.0205,.0013),(.0210,.0024),(.0222,.0029),(.0234,.0022),(.0250,.0021),(.034,.0026),(.044,.0024),(.0500,.0019),(.0512,.0027),(.0526,.0019),(.0550,.0020),(.0562,.0002)],m,28);P=[(.0070,.0013)]
    B=boru([(.0068,.0013)]+[(.0070+.0132*i/40,.0021+.0004*math.sin(math.pi*i/40)+.00012*(i%2)) for i in range(41)]+[(.0204,.0013)],SIY,28);C=[A,B]
    for j in range(3):
        a=.0568+j*.0002;bpy.ops.mesh.primitive_uv_sphere_add(segments=18,ring_count=10,radius=.0016);o=bpy.context.object;o.location=(a+(.0016 if j==1 else 0),(j-1)*.0028,-.0006);o.data.materials.append(bon[(bn+j%2)%4]);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));C.append(o)
    bpy.context.view_layer.update()
    from mathutils import Matrix
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Rotation(math.radians(eg),4,'Y')
    for o in C:o.matrix_world=M@o.matrix_world
# örgü kenarı: iplerin çıktığı noktalar
uc=[]
for x in np.linspace(190,385,26):
    if YOL.contains_point((x,KES-4)):uc.append(yer((x,KES+10*math.sin(x*.09)-3),-1))
uc=sorted(uc,key=lambda q:q[0]);nB=10;me_=np.mean(uc,0)
for k in range(nB):
    f=k/(nB-1);an=math.radians(-124+66*f);r0=.057+(.006 if k%2 else 0);hx,hy=me_[0]+r0*math.cos(an),me_[1]-.004+r0*math.sin(an);rot=math.degrees(an)+R.gauss(0,2.5);ex,ey=hx+.058*math.cos(math.radians(rot)),hy+.058*math.sin(math.radians(rot));z0=float(kz(hx,hy))+.0028;rr=np.hypot(ex,ey);z1=float(kz(ex,ey))+.0028 if rr<YR else .0165;eg=math.degrees(math.asin(np.clip((z0-z1)/.058,-.5,.5)));tt=np.linspace(.0,.056,30);ca,sa=math.cos(math.radians(rot)),math.sin(math.radians(rot));z0=max(z0,float(np.max(np.where(np.hypot(hx+tt*ca,hy+tt*sa)<YR*.995,kz(hx+tt*ca,hy+tt*sa),0)+.0027-tt/.058*(z1-z0))));ig(hx,hy,z0,rot,ag[k%3],eg,k%4)
    for j in range(2):
        a=uc[min(len(uc)-1,int((k+.5*j)/nB*len(uc)))];b_=(hx+.0085*math.cos(math.radians(rot))+.0012*(j-.5),hy+.0085*math.sin(math.radians(rot)));P=[]
        for t in np.linspace(0,1,14):x,y=a[0]*(1-t)+b_[0]*t,a[1]*(1-t)+b_[1]*t;P.append((x,y,max(float(kz(x,y))+.0012,(1-t)*(kz(*a)+.0012)+t*(z0+.0018))))
        strand(P,.00014,SIY)
bpy.context.view_layer.update();TX,TY,TR=-.062,-.088,1.0;yerles([o for o in sc.objects if o not in bas],TX,TY,.0006,TR)
# --- yedek iğler, makara
for k in range(5):ig(.112+k*.0002,.040-k*.0125,.0035,-6+R.gauss(0,3),ag[(k*2)%3],0,(k+1)%4)
makara(.206,.020,(.010,.010,.011),20);makara(.212,-.036,(.010,.010,.011),20,H=.044)
# --- iğnelik: küçük yastık
kf=simple('kadife',(.085,.007,.013),.85,0,Sheen_Weight=.6);bas2=(.170,-.110)
lathe([(.0001,.0190)]+[(.0235*math.sin(t),.0085+.0105*math.cos(t)) for t in np.linspace(.08,2.6,30)],*bas2,.0006,kf,72)
for i in range(16):
    a=R.uniform(0,6.28);q=.018*math.sqrt(R.random());x,y=bas2[0]+q*math.cos(a),bas2[1]+q*math.sin(a);z=.0085+.0105*math.sqrt(max(0,1-(q/.0235)**2));dx,dy=(x-bas2[0])*.35+R.gauss(0,.0012),(y-bas2[1])*.35+R.gauss(0,.0012);h=R.uniform(.007,.010);strand([(x,y,z-.001),(x+dx,y+dy,z+h)],.00022,ce);bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=.0012,location=(x+dx,y+dy,z+h));o=bpy.context.object;o.data.materials.append(R.choice([pir,pir,inci]));o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
for i in range(9):
    x,y,a=R.uniform(.112,.215),R.uniform(-.235,-.150),R.uniform(0,6.28);l=.024;strand([(x,y,.0014),(x+l*math.cos(a),y+l*math.sin(a),.0009)],.00024,ce);bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=.0012,location=(x,y,.0018));o=bpy.context.object;o.data.materials.append(pir);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
for i in range(12):
    x,y=R.uniform(.09,.23),R.uniform(-.25,-.14);a=R.uniform(0,6.28);l=R.uniform(.004,.012);strand([(x+l*u*math.cos(a+.9*u),y+l*u*math.sin(a+.7*u),.0009) for u in(0,.35,.7,1)],.00014,SIY)
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k61f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.06')),f=10)
