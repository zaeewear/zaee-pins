from masa import *
random.seed(456);R=random.Random(56);rng=np.random.default_rng(56)
duvar(os.environ.get('DV','plastered_wall'),1.3,(.3,.2),.6,.95,.5,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k56',-.002,.197,PW,PH,.9,.0010,(.006,.0,.0,.0),.0005)
def iplik(n,c0,c1,r=.85,sh=.5):
    m,nt,b=mat(n);o=nt.nodes.new('ShaderNodeObjectInfo');nt.links.new(mixc(nt,ramp(nt,noisen(nt,700,4),.3,.7,0,1),c0,c1),b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;b.inputs['Sheen Weight'].default_value=sh;b.inputs['Sheen Roughness'].default_value=.4;b.inputs['Specular IOR Level'].default_value=.12;bumps(nt,b,[(noisen(nt,2600,3),.5,.0002)]);return m
IN=[iplik('in0',(.010,.018,.040),(.024,.040,.078),sh=.2),iplik('in1',(.016,.028,.058),(.036,.058,.108),sh=.2),iplik('in2',(.050,.080,.130),(.095,.140,.200),sh=.2)]
BU=iplik('bukle',(.20,.29,.38),(.70,.74,.72));
def tel(L,r,m,bv=2,ad='tel',cyc=False):
    cu=bpy.data.curves.new(ad,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=bv
    for P in L:
        P=np.asarray(P,'f4');sp=cu.splines.new('POLY');sp.points.add(len(P)-1);sp.points.foreach_set('co',np.c_[P,np.ones(len(P),'f4')].ravel())
    cu.materials.append(m);o=bpy.data.objects.new(ad,cu);sc.collection.objects.link(o);return o
def bukle(P,ad=.00105,adim=.00042,s=0):
    # havlı bukle: yol boyunca rastgele ilmekler
    r=np.random.default_rng(s);P=np.asarray(P,'f8');d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=int(d[-1]/adim*9);t=np.linspace(0,d[-1],n);Q=np.stack([np.interp(t,d,P[:,k]) for k in range(3)],1)
    T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;N=np.stack([-T[:,1],T[:,0],0*T[:,0]],1);k=max(4,n//9)
    am=np.interp(np.arange(n),np.linspace(0,n,k),np.abs(r.normal(0,1,k))**.8);f=np.cumsum(np.interp(np.arange(n),np.linspace(0,n,k),r.uniform(.35,1.15,k)))
    A=ad*(.25+.80*am)[:,None];return Q+N*(np.sin(f)[:,None]*A)+T*(np.cos(f*.93)[:,None]*A*.8)+np.array([0,0,1.])*((.5+.5*np.sin(f*.61+1))[:,None]*A*.75)
def dal(n,s):
    # bukle yer yer kumaşın içine dalar, yer yer kabarır
    r=np.random.default_rng(s);k=max(4,n//5);return ZU+.00052+np.clip(np.interp(np.arange(n),np.linspace(0,n,k),r.normal(0,1,k)),-1.5,1.3)*.00050
bas=set(sc.objects)
# --- ahşap tezgâh
ah,nt,b=mat('kayin');g=noisen(nt,34,8,.16,3,.6);nt.links.new(mixc(nt,ramp(nt,g,.3,.7,0,1),(.40,.235,.115),(.62,.42,.24)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.48;b.inputs['Coat Weight'].default_value=.12;bumps(nt,b,[(g,.18,.0006)])
ah2,nt,b=mat('kayin2');g=noisen(nt,34,8,3,.16,.6);nt.links.new(mixc(nt,ramp(nt,g,.3,.7,0,1),(.40,.235,.115),(.62,.42,.24)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.48;b.inputs['Coat Weight'].default_value=.12;bumps(nt,b,[(g,.18,.0006)])
W,H=.262,.296;K=.017;ZU=.0205
def kiris(x0,x1,y0,y1,z0,z1,m,bv=.0016):o=box(x0,x1,y0,y1,z0,z1,m,bv);return o
for s in(-1,1):
    kiris(min(s*W/2,s*(W/2-K)),max(s*W/2,s*(W/2-K)),-H/2+.004,H/2-.004,0,.0135,ah)
    kiris(-W/2-.004,W/2+.004,min(s*H/2,s*(H/2-K)),max(s*H/2,s*(H/2-K)),.0138,ZU-.0012,ah2)
pir=simple('pirinc',(.72,.50,.20),.28,1)
for sx in(-1,1):
    for sy in(-1,1):
        o=lathe([(.0001,.0016),(.0018,.0014),(.0028,.0006),(.0030,0)],sx*(W/2-K/2),sy*(H/2-K/2),ZU-.0012,pir,40);box(sx*(W/2-K/2)-.0022,sx*(W/2-K/2)+.0022,sy*(H/2-K/2)-.0003,sy*(H/2-K/2)+.0003,ZU+.0002,ZU+.0006,simple('yarik',(.02,.015,.01),.7),.00005)
# --- çözgü + atkı (3/1 dimi)
NX=161;DX=.00126;X=(np.arange(NX)-(NX-1)/2)*DX;Y0,Y1=-H/2+K+.007,.045;DY=.00108;NY=int((Y1-Y0)/DY);YY=Y0+np.arange(NY)*DY;r0=.00056;am=.00042
kx=set(np.cumsum([7]+[int(R.choice([13,14,14,15])) for _ in range(20)]));ky=set(np.cumsum([8]+[int(R.choice([15,16,16,17])) for _ in range(20)]))
ust=lambda i,j:((i+j)%4)!=0   # çözgü üstte mi
yt=H/2-.0075;zt=ZU+.0002
CO=[[],[],[]];BC=[]
cit=.088 # aralama çıtası
for i in range(NX):
    x=X[i];P=[(x+R.gauss(0,.00008),-H/2-.0006,ZU-.0050),(x,-H/2-.0004,zt-.0012),(x,-H/2+.0014,zt),(x,-H/2+K-.001,zt),(x,Y0-.003,zt)]
    for j in range(NY):P.append((x+R.gauss(0,.00005),YY[j],ZU+(am if ust(i,j) else -am)))
    s=1 if i%2 else -1
    P+=[(x,Y1+.006,ZU),(x,cit-.0062,ZU+s*.0024+.0004),(x,cit+.0062,ZU+s*.0024+.0004),(x,yt-.008,zt),(x,H/2-.0014,zt),(x,H/2+.0004,zt-.0012),(x+R.gauss(0,.00008),H/2+.0006,ZU-.0050)]
    if i in kx:BC.append(P)
    else:CO[R.choices((0,1,2),(.45,.45,.10))[0]].append(P)
for m,L in zip(IN,CO):tel(L,r0,m,3,'cozgu')
for q,P in enumerate(BC):
    P=np.array(P);tel([P],.00040,BU,2);A=P[(P[:,1]>Y0-.004)&(P[:,1]<Y1+.004)].copy();A[:,2]=dal(len(A),q);tel([bukle(A,.00135,s=q)],.00026,BU,2,'bukle');B=P[P[:,1]>=Y1+.004].copy();B=B[B[:,1]<H/2-.002]
    tel([bukle(B+np.array([0,0,.0003]),.00050,s=q+50)],.00022,BU,1)
AT=[[],[],[]]
for j in range(NY):
    sg=1 if j%2 else -1;xs=X[::sg]
    P=[(xs[0]-sg*.0010,YY[j]-DY*.38,ZU)]+[(xs[a],YY[j]+R.gauss(0,.00004),ZU-(am if ust(a if sg>0 else NX-1-a,j) else -am)) for a in range(NX)]+[(xs[-1]+sg*.0010,YY[j]+DY*.38,ZU),(xs[-1]+sg*.0013,YY[j]+DY*.5,ZU)]
    P[0:0]=[(xs[0]-sg*.0013,YY[j]-DY*.5,ZU)]
    if j in ky:
        A=np.array(P[2:-2]);A[:,2]=dal(len(A),700+j);u=R.uniform(.004,.010);A=np.r_[[(A[0,0]-sg*u,A[0,1]-.001,ZU-.002)],A,[(A[-1,0]+sg*R.uniform(.004,.009),A[-1,1]+.0015,ZU-.002)]];tel([bukle(A,.00135,s=300+j)],.00026,BU,2,'bukle')
    AT[R.choices((0,1,2),(.5,.4,.10))[0]].append(P)
for m,L in zip(IN,AT):tel(L,r0,m,3,'atki')
# çözgü ipleri alt/üst kirişte küçük çivilerle ayrılmış
# --- aralama çıtası
o=boru([(-.122,.0012),(-.1212,.0060),(-.117,.0074),(.117,.0074),(.1212,.0060),(.122,.0012)],ah2,48);o.scale=(1,1,.20);bpy.context.view_layer.update();yerles([o],0,cit,ZU+.0004,0)
bpy.context.view_layer.update();TX,TY,TR=-.066,-.078,-1.6;yerles([o for o in sc.objects if o not in bas],TX,TY,.0006,TR)
def dun(p):
    a=math.radians(TR);return(TX+p[0]*math.cos(a)-p[1]*math.sin(a),TY+p[0]*math.sin(a)+p[1]*math.cos(a),p[2])
# --- mekik: ağzı çatallı tahta, indigo ip sarılı
def mekik(x,y,rot,m,L=.128,w=.0125,t=.0042,sar=46,buk=False):
    bas=set(sc.objects);n=22;U=[]
    for i in range(n+1):a=math.pi*i/n;U.append((L/2-.0165+.0165*math.sin(a)*1.0+0*(a),0))
    # gövde dış hattı: uçlarda V çentik
    D=[(-L/2,-w),(-L/2+.004,-w-.0006),(L/2-.004,-w-.0006),(L/2,-w),(L/2+.0015,-w+.004),(L/2-.004,-w+.0068),(L/2-.0145,-.0028),(L/2-.0165,0),(L/2-.0145,.0028),(L/2-.004,w-.0068),(L/2+.0015,w-.004),(L/2,w),(L/2-.004,w+.0006),(-L/2+.004,w+.0006),(-L/2,w),(-L/2-.0015,w-.004),(-L/2+.004,w-.0068),(-L/2+.0145,.0028),(-L/2+.0165,0),(-L/2+.0145,-.0028),(-L/2+.004,-w+.0068),(-L/2-.0015,-w+.004)]
    n=len(D);v=[(a,b,0) for a,b in D]+[(a,b,t) for a,b in D];o=obj('mekik',v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],ah2);q=o.modifiers.new('b','BEVEL');q.width=.0009;q.segments=3
    P=[];X0=L/2-.0165
    for i in range(sar):
        yy=((i*.618)%1-.5)*.0125*(.6+.4*(i/sar))+R.gauss(0,.0004);k=t+.0006+.0030*(i/sar)*(1-(yy/.0085)**2);s=1 if i%2 else -1
        for u in np.linspace(-1,1,14):P.append((s*u*X0,yy+.0004*math.sin(u*3+i),k+.0005*(1-u*u)))
        P.append((s*(X0+.0014),yy*.5,t*.5));P.append((s*(X0+.0010),yy*.5,-.0002));P.append((s*(X0-.001),yy*.5,-.0004));P.append((-s*(X0-.001),yy*.5,-.0004));P.append((-s*(X0+.0010),yy*.5,-.0002));P.append((-s*(X0+.0014),yy*.5,t*.5))
    tel([P if not buk else bukle(P,.0006,.0009,s=9)],.00056 if not buk else .00034,m,2);bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],x,y,.0014,rot)
mekik(.166,-.012,78,IN[1]);mekik(.206,-.020,83,BU,.112,.0115,sar=30,buk=True)
# mekikten kumaşa giden ip
a=dun((X[-1]+.001,Y1+.0005,ZU))
strand([a,(a[0]+.016,a[1]+.004,.0195),(.094,.012,.004),(.112,.040,.0012),(.140,.072,.0012),(.170,.074,.0016),(.181,.058,.0040),(.1765,.040,.0078),(.1735,.020,.0082)],.00056,IN[1])
# --- dokuma tarağı
def tarak(x,y,rot):
    bas=set(sc.objects);w=.062;kiris(-w/2,w/2,.0,.020,0,.0062,ah2,.0018)
    n=17
    for i in range(n):
        a=-w/2+.002+(w-.004)*i/(n-1);o=boru([(0,.0014),(.020,.0012),(.027,.0008),(.0285,.0002)],ah,14);o.scale=(1,1.0,1.3);bpy.context.view_layer.update();yerles([o],a,.0006,.0031,-90)
    P=[];o=boru([(0,.0062),(.008,.0056),(.020,.0050),(.040,.0064),(.056,.0068),(.064,.0052),(.067,.0008)],ah,40);o.scale=(1,1,.62);bpy.context.view_layer.update();yerles([o],0,.018,.0040,90)
    bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],x,y,.0010,rot)
tarak(.150,-.160,-38)
makara(.110,-.106,(.022,.036,.070),20);makara(.204,-.130,(.60,.67,.70),60,H=.044)
# --- iplik kırpıkları
for i in range(16):
    x,y=(R.uniform(.09,.23),R.uniform(-.25,-.10)) if i%2 else (R.uniform(-.20,.05),R.uniform(-.262,-.242));a=R.uniform(0,6.28);l=R.uniform(.004,.011);strand([(x+l*u*math.cos(a+.7*u*R.uniform(.5,1.5)),y+l*u*math.sin(a+.7*u),.0011+.0008*R.random()) for u in(0,.35,.7,1)],.00045,R.choice([IN[0],IN[1],BU]))
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k56f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.08')),f=10)
