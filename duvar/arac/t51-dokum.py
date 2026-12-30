from masa import *
from scipy.interpolate import PchipInterpolator as PI
from mathutils import Matrix
import cv2
random.seed(451);R=random.Random(51);rng=np.random.default_rng(51)
duvar('concrete_wall_004',1.5,(.2,.4),.6,.80,.6,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k51',.004,.196,PW,PH,-1.0,.0010,(.0,.0,.006,.0),.0005)
FX,FY,FR=-.062,-.078,1.6
def gen(n,V,F,m,sm=True):
    me=bpy.data.meshes.new(n);me.from_pydata(V.tolist(),[],F.tolist());me.materials.append(m);me.polygons.foreach_set('use_smooth',[sm]*len(F));me.update();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
def izgara(w,l,nx,ny):
    X,Y=np.meshgrid(np.linspace(-w/2,w/2,nx),np.linspace(-l/2,l/2,ny));I=np.arange(nx*ny).reshape(ny,nx);return X,Y,np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1)
bl=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s)
bas=set(sc.objects)
# --- motif: tişörtün sırtındaki yazı
G=np.load('tex/k51.npy');mw=.232;ml=mw*G.shape[0]/G.shape[1];IW,IL,ZS=.262,.224,.0170
px=mw/G.shape[1];D=cv2.distanceTransform(np.uint8(G>.5),cv2.DIST_L2,5)*px;Do=cv2.distanceTransform(np.uint8(G<=.5),cv2.DIST_L2,5)*px
nx=1500;ny=int(nx*G.shape[0]/G.shape[1]);d=bl(cv2.resize(D,(nx,ny),interpolation=cv2.INTER_AREA),.8)[::-1]
X,Y,F=izgara(mw,ml,nx,ny);u=np.clip(d/.0040,0,1);prof=np.sqrt(np.clip(1-(1-u)**2,0,1));dal=bl(rng.normal(0,1,(ny,nx)),22);dal/=dal.std()
Z=ZS-.0016+.0052*prof+.00016*dal*u;k=d>px*.4;f=F[k[:-1,:-1]&k[1:,1:]&k[:-1,1:]&k[1:,:-1]];us,inv=np.unique(f,return_inverse=True)
me,nt,b=mat('dokum');b.inputs['Base Color'].default_value=(.78,.78,.79,1);b.inputs['Metallic'].default_value=1;nn=noisen(nt,120,6);nt.links.new(ramp(nt,nn,.35,.7,.10,.24),b.inputs['Roughness']);bumps(nt,b,[(noisen(nt,260,4),.10,.0003)])
gen('metal',np.c_[X.ravel(),Y.ravel(),Z.ravel()][us],inv.reshape(-1,4),me)
# --- siyah döküm kumu, yazının çevresinde hafif çökmüş
def kummat(n):
    m,nt,b=mat(n);g=noisen(nt,2600,3);nt.links.new(mixc(nt,g,(.006,.006,.0065),(.040,.038,.037)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85;bumps(nt,b,[(noisen(nt,2200,3),.8,.0006),(noisen(nt,300,4),.35,.0010)]);return m
KU=kummat('kum');nx,ny=1200,1026;X,Y,F=izgara(IW,IL,nx,ny)
mx=((X/mw+.5)*G.shape[1]).astype('f4');my=((.5-Y/ml)*G.shape[0]).astype('f4');do=cv2.remap(np.float32(Do),mx,my,cv2.INTER_LINEAR,borderValue=.02);di=cv2.remap(np.float32(D),mx,my,cv2.INTER_LINEAR,borderValue=0)
n1=bl(rng.normal(0,1,(ny,nx)),1.0);n1/=n1.std();n2=bl(rng.normal(0,1,(ny,nx)),14);n2/=n2.std()
Z=ZS+.00024*n1+.00028*n2-.0009*np.exp(-do/.0007)-.0045*np.clip(di/.0006,0,1);kn=np.minimum(IW/2-abs(X),IL/2-abs(Y));Z-=.0022*np.exp(-kn/.0025)
gen('kumy',np.c_[X.ravel(),Y.ravel(),Z.ravel()],F.reshape(-1,4),KU)
# --- ahşap derece (kasa)
ah,nt,b=mat('kasa');cr=noisen(nt,38,8,1.0,11);nt.links.new(mixc(nt,cr,(.13,.062,.026),(.32,.18,.085)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;bumps(nt,b,[(cr,.35,.0008)])
t=.015
for s in(-1,1):
    o=box(-IW/2-t,IW/2+t,-t/2,t/2,0,.024,ah,.0012);yerles([o],0,s*(IL/2+t/2),0,0)
    o=box(-IL/2,IL/2,-t/2,t/2,0,.024,ah,.0012);yerles([o],s*(IW/2+t/2),0,0,90)
ce=simple('celikk',(.55,.55,.56),.32,1)
for sx in(-1,1):
    for sy in(-1,1):
        for q in(-.004,.004):lathe([(.0,.0010),(.0014,.0009),(.0023,.0002),(.0024,0)],sx*(IW/2+t/2)+q*.3,sy*(IL/2+t/2)+q,.024,ce,24)
def taneler(P,m,r0=.0003,r1=.0008):
    n=len(P);O=np.array([(1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1),(0,0,-1)],float);r=rng.uniform(r0,r1,n);V=P[:,None,:]+O[None]*r[:,None,None]*rng.uniform(.6,1.25,(n,6,1));q=np.array([(0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5)]);return gen('tane',V.reshape(-1,3),(q[None]+6*np.arange(n)[:,None,None]).reshape(-1,3),m,False)
n=9000;s=rng.integers(0,4,n);a=rng.uniform(-.5,.5,n);w=rng.normal(0,.0035,n);P=np.zeros((n,3));P[:,0]=np.where(s<2,a*IW,np.where(s==2,1,-1)*(IW/2+.004+w));P[:,1]=np.where(s<2,np.where(s==0,1,-1)*(IL/2+.004+w),a*IL);P[:,2]=.0242;yg=np.sin(P[:,0]*47+1)*np.sin(P[:,1]*39+2)+.35*np.sin(P[:,0]*130);P=P[yg+rng.normal(0,.35,n)>.45];P=P[(np.maximum(abs(P[:,0])-IW/2,abs(P[:,1])-IL/2)>.0004)&(np.maximum(abs(P[:,0])-IW/2,abs(P[:,1])-IL/2)<t-.0006)];taneler(P,KU,.00016,.00040)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],FX,FY,.0006,FR)
# --- masaya dökülen kum
def kume(n,cx,cy,sx,sy,a,us=1.25):
    r=abs(rng.normal(0,1,n))**us;t=rng.uniform(0,6.283,n);x,y=r*np.cos(t)*sx,r*np.sin(t)*sy;c,q=math.cos(a),math.sin(a);return np.c_[cx+c*x-q*y,cy+q*x+c*y]
P=np.r_[kume(90000,.165,-.190,.017,.010,.5),kume(16000,.128,-.200,.022,.007,.2),kume(4500,-.10,-.219,.075,.007,.03,.6),kume(4500,.103,-.120,.006,.050,.03,.6)]
P=P[(P[:,1]>-.30)&(P[:,1]<.088)&(abs(P[:,0])<.26)];hx=np.int32((P[:,0]+.27)/.0008);hy=np.int32((P[:,1]+.32)/.0008);Hh=np.zeros((560,700),'f4');np.add.at(Hh,(hy,hx),1);Hh=bl(Hh,1.6);z=.0006+rng.uniform(0,1,len(P))*np.minimum(.0062,.00036*Hh[hy,hx]);taneler(np.c_[P,z],KU,.00016,.00044)
# --- grafit pota, içinde katılaşmış metal
gr,nt,b=mat('grafit');nt.links.new(mixc(nt,noisen(nt,90,6),(.030,.030,.032),(.085,.082,.080)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55;bumps(nt,b,[(noisen(nt,500,4),.4,.0006)])
CX,CY=.172,.030
lathe([(.0002,.0),(.026,.0),(.029,.004),(.0365,.040),(.0375,.050),(.0365,.0515),(.0335,.0510),(.0320,.040),(.0300,.030)],CX,CY,.0006,gr,96)
lathe([(.0320,.0415),(.0312,.0405),(.0290,.0398),(.016,.0392),(.0002,.0390)],CX,CY,.0006,me,96)
# --- külçeler
def kulce(x,y,rot,z=.0006):
    L,W,H=.056,.022,.012;V=[];r=.80
    bmn=[(-L/2,-W/2,0),(L/2,-W/2,0),(L/2,W/2,0),(-L/2,W/2,0)];V=bmn+[(p[0]*.90,p[1]*r,H) for p in bmn];o=obj('kulce',V,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],me);q=o.modifiers.new('b','BEVEL');q.width=.0022;q.segments=5;yerles([o],x,y,z,rot)
kulce(.150,-.052,12);kulce(.190,-.078,-22);kulce(.166,-.064,-52,.0128)
# --- dökümcü malası
sp=[(0,.0002),(.0004,.0058),(.010,.0078),(.034,.0086),(.056,.0066),(.066,.0056),(.0664,.0002)];xs=np.linspace(0,.0664,70);A=np.array(sp);S_=boru(list(zip(xs,PI(A[:,0],A[:,1])(xs))),ah,56);yz=.0125;S_.location.z=yz
B=boru([(.064,.0050),(.074,.0046),(.0745,.0024),(.088,.0022),(.0885,.0002)],ce,32);B.location.z=yz
m=strand([(.086,0,yz),(.094,0,yz-.001),(.099,0,yz-.007),(.106,0,.0022)],.0020,ce)
cz,nt,b=mat('malac');b.inputs['Base Color'].default_value=(.42,.42,.43,1);b.inputs['Metallic'].default_value=1;nn=noisen(nt,420,6,.04,5);nt.links.new(ramp(nt,nn,.3,.7,.26,.38),b.inputs['Roughness']);bumps(nt,b,[(nn,.12,.0001)])
n=60;V=[];F=[]
for i in range(n+1):
    q=i/n;xx=.098+.066*q;ww=.0165*(math.sin(math.pi*min(1,.18+.82*q)))**.8 if q<1 else .0002;V+=[(xx,-ww,.0012),(xx,ww,.0012)]
F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)];u=obj('mala',V,F,cz,smooth=False);q=u.modifiers.new('s','SOLIDIFY');q.thickness=.0011
bpy.context.view_layer.update();yerles([S_,B,m,u],.222,-.150,.0048,214)
area((-.95,.70,.55),(0,0,0),.40,.6,26,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.6,(1,.97,.93),False);isik('photo_studio_loft_hall',.55,1.0)
cek2(e,'k51f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.14')),f=10)
