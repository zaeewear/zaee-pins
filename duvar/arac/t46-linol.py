from masa import *
from scipy.interpolate import PchipInterpolator as PI
from mathutils import Matrix
import cv2
random.seed(446);R=random.Random(46)
duvar('plywood',1.1,(.1,.4),.55,.80,.6,kab=.05)
PW=.372;PH=PW*1500/3300;e=kagit('k46',.030,-.212,PW,PH,1.6,.0010,(.0,.0,.006,.0),.0005)
kagit('k46p',.129,.164,.208,.205*2850/2700,-3.2,.0010,(.0,.012,.0,.0),.0006)
# --- oyulmuş kalıp
H_=np.load('tex/k46h.npy');nx,ny=1150,908;h=cv2.resize(H_,(nx,ny),interpolation=cv2.INTER_AREA)[::-1];w,l=.232,.232*2130/2700;T=.0036;DR=.0021
X,Y=np.meshgrid(np.linspace(-w/2,w/2,nx),np.linspace(-l/2,l/2,ny));Z=T-DR*(1-h);V=np.c_[X.ravel(),Y.ravel(),Z.ravel()];I=np.arange(nx*ny).reshape(ny,nx)
F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
rim=np.r_[I[0,:],I[1:,-1],I[-1,-2::-1],I[-2:0:-1,0]];b0=len(V);Vb=V[rim].copy();Vb[:,2]=0;V=np.r_[V,Vb];n=len(rim);q=np.arange(n);F=np.r_[F,np.stack([rim,b0+q,b0+(q+1)%n,rim[(q+1)%n]],-1)]
lm,nt,b=mat('linol');tc=nt.nodes.new('ShaderNodeTexCoord')
def tx(f,nc=False):
    t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{os.getcwd()}/tex/{f}.png');t.extension='EXTEND';t.interpolation='Cubic'
    if nc:t.image.colorspace_settings.name='Non-Color'
    nt.links.new(tc.outputs['Generated'],t.inputs[0]);return t.outputs[0]
nt.links.new(tx('k46b'),b.inputs['Base Color']);tm=tx('k46t',True);nt.links.new(ramp(nt,tm,.2,.8,.72,.30),b.inputs['Roughness']);bumps(nt,b,[(noisen(nt,1500,4),.30,.0002)])
def gen(n,V,F,m,sm=True):
    me=bpy.data.meshes.new(n);me.from_pydata(V.tolist(),[],F.tolist());me.materials.append(m);me.polygons.foreach_set('use_smooth',[sm]*len(F));me.update();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
k=gen('kalip',V,F,lm);yerles([k],-.122,.160,.0006,3.5)
# --- cam üstünde açılmış mürekkep
def murekkep(n):
    m,nt,b=mat(n);b.inputs['Base Color'].default_value=(.20,.002,.004,1);b.inputs['Roughness'].default_value=.24;b.inputs['Coat Weight'].default_value=.4;b.inputs['Coat Roughness'].default_value=.1;bumps(nt,b,[(noisen(nt,900,5,1,.25),.55,.0005),(noisen(nt,90,3),.25,.0006)]);return m
MU=murekkep('murekkep')
bas=set(sc.objects)
cm,nt,b=mat('mermer');nn=noisen(nt,14,8);nt.links.new(mixc(nt,nn,(.60,.60,.60),(.80,.80,.79)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.12
box(-.082,.082,-.052,.052,0,.006,cm,.0014)
r_=np.random.default_rng(5);N=700;xs=np.linspace(-.060,.030,N)
# merdaneyle yayılmış film: kenarları kuru fırça gibi kesik
nx2,ny2=360,260;X,Y=np.meshgrid(np.linspace(-.066,.040,nx2),np.linspace(-.038,.038,ny2));g=cv2.GaussianBlur(r_.normal(0,1,(ny2,nx2)).astype('f4'),(0,0),sigmaX=26,sigmaY=1.6);g/=g.std();sol=-.058+.004*g;sag=.030+.006*g[:,::-1];in_=(X>sol)&(X<sag)&(abs(Y)<.033+.0006*g);I2=np.arange(nx2*ny2).reshape(ny2,nx2);c=in_[:-1,:-1]&in_[1:,1:]&in_[:-1,1:]&in_[1:,:-1];F2=np.stack([I2[:-1,:-1],I2[:-1,1:],I2[1:,1:],I2[1:,:-1]],-1)[c];gen('film',np.c_[X.ravel(),Y.ravel(),np.full(X.size,.00625)],F2,MU)
# merdane
ce=simple('celik',(.70,.70,.71),.22,1);ah,nt,b=mat('msap');cr=noisen(nt,60,7,1.2,12);nt.links.new(mixc(nt,cr,(.30,.15,.06),(.52,.31,.15)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.3;b.inputs['Coat Weight'].default_value=.5
zr=.0062+.0148
ro=boru([(-.031,.0002),(-.031,.0140),(-.0304,.0148),(.0304,.0148),(.031,.0140),(.031,.0002)],MU,96);ro.modifiers.new('k','EDGE_SPLIT').split_angle=math.radians(35);ro.matrix_world=Matrix.Translation((.018,0,zr))@Matrix.Rotation(math.radians(90),4,'Z')
strand([(.018,-.038,zr),(.018,.0385,zr)],.0022,ce)
strand([(.018,-.0385,zr),(.030,-.0400,zr+.002),(.044,-.0360,zr+.005),(.058,-.014,zr+.006),(.066,0,zr+.005)],.0021,ce);strand([(.018,.0385,zr),(.030,.0400,zr+.002),(.044,.0360,zr+.005),(.058,.014,zr+.006),(.066,0,zr+.005)],.0021,ce)
P=np.array([(0,.0062),(.006,.0074),(.030,.0098),(.062,.0108),(.090,.0088),(.102,.0050),(.1045,.0002)]);xs=np.linspace(0,.1045,80);sp=boru(list(zip(xs,PI(P[:,0],P[:,1])(xs))),ah,64);sp.matrix_world=Matrix.Translation((.066,0,zr+.004))@Matrix.Rotation(math.radians(6),4,'Y')
bi=boru([(-.004,.0002),(-.004,.0056),(.006,.0078),(.012,.0080),(.0125,.0060)],ce,48);bi.matrix_world=sp.matrix_world.copy()
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],.052,-.046,.0006,3)
# --- oyma kalemleri: mantar gibi sap + V uç
def oyma(x,y,rot,uc,m):
    P=np.array([(0,.0040),(.006,.0052),(.020,.0070),(.036,.0118),(.050,.0142),(.060,.0118),(.0655,.0050),(.0665,.0002)]);xs=np.linspace(0,.0665,70);s=boru(list(zip(xs,PI(P[:,0],P[:,1])(xs))),m,56)
    f=boru([(-.010,.0002),(-.010,.0036),(.002,.0046),(.003,.0002)],ce,40)
    n=40;V=[];F=[]
    for i in range(n+1):
        t=i/n;xx=-.010-.036*t;ww=.0021+uc*t**1.5
        for j in range(17):
            a=-1.15+2.3*j/16;V.append((xx-(.0022*abs(a) if i==n else 0)*-1,ww*math.sin(a),-.0012+ww*(1-math.cos(a))))
    F=[(i*17+j,i*17+j+1,(i+1)*17+j+1,(i+1)*17+j) for i in range(n) for j in range(16)];u=obj('uc',V,F,ce);q=u.modifiers.new('s','SOLIDIFY');q.thickness=.0006
    yerles([s,f,u],x,y,.0136,rot,0)
oyma(-.128,-.012,188,.0020,ah);oyma(-.150,-.056,176,.0034,ah)
# --- talaş: kıvrık linol yongaları
tm=simple('talas',(.47,.33,.21),.75);tk=simple('talask',(.40,.010,.014),.4)
for i in range(120):
    if i<78:x,y=R.gauss(-.135,.050),R.gauss(.036,.016)
    else:
        a=R.uniform(0,6.28);x,y=-.120+.136*math.cos(a)*R.uniform(.98,1.10),.160+.107*math.sin(a)*R.uniform(1.0,1.14)
    if -.24<x<.010 and .062<y<.26 and i<78 or x>.012:continue
    if abs(x+.12)<.122 and abs(y-.16)<.099:continue
    L=R.uniform(.004,.012);cu=R.uniform(.6,3.0);wd=R.uniform(.0007,.0012);n=16;V=[];ra=L/cu
    for j in range(n+1):
        t=j/n;a=cu*t;ws=wd*math.sin(math.pi*min(.97,max(.06,t)))**.6;px,pz=ra*math.sin(a),ra*(1-math.cos(a))
        V+=[(px,-ws,pz),(px,ws,pz)]
    F=[(2*j,2*j+1,2*j+3,2*j+2) for j in range(n)];o=obj('yonga',V,F,tk if i%9==0 else tm);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.00035;yerles([o],x,y,.0008,R.uniform(0,360),R.uniform(-25,25))
area((-.95,.70,.55),(0,0,0),.40,.6,24,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.2,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k46f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
