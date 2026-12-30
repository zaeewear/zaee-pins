from masa import *
from mathutils import Matrix
random.seed(420)
duvar('oak_veneer_01',1.1,(.6,.1),.80,.92,.5,kab=.08)
e2=kagit('k20r',.012,-.176,.480,.480*1150/3300,1.6,.0010,(.003,.006,.003,0),.0006)
PW=.400;PH=PW*3000/2900;e=kagit('k20',.050,.128,PW,PH,-2.3,.0030,(.002,.008,0,.010),.0009)
def yun(n,c):
    m,nt,b=mat('yn'+n);b.inputs['Base Color'].default_value=(*[(v/255)**2.2*.92 for v in c],1);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.6;b.inputs['Sheen Roughness'].default_value=.5;b.inputs['Specular IOR Level'].default_value=.15;bumps(nt,b,[(noisen(nt,2600,3),.5,.0003)]);return m
def ipt(Q,r,m):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=1;cu.resolution_u=1;sp=cu.splines.new('POLY');sp.points.add(len(Q)-1);sp.points.foreach_set('co',np.c_[Q,np.ones(len(Q))].astype('f4').ravel());sp.use_smooth=True;cu.materials.append(m);o=bpy.data.objects.new('c',cu);sc.collection.objects.link(o)
def buk(P,r,m,tur=150):
    # üç kat bükümlü iplik
    P=np.array(P,'f8');T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    U=np.cross(T,[.31,.17,.93]);U/=np.linalg.norm(U,axis=1)[:,None]+1e-9;V=np.cross(T,U)
    for k in range(3):a=s*tur*2*math.pi/1.0*.6+k*2*math.pi/3;Q=P+(U*np.cos(a)[:,None]+V*np.sin(a)[:,None])*r*.52;ipt(Q,r*.56,m)
def yumak(x,y,R0,m,sd,r=.0021,uc=None):
    g=np.random.default_rng(sd);bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=R0*.925,location=(x,y,R0));bpy.context.object.data.materials.append(m)
    B=12
    for b in range(B):
        ax=g.normal(0,1,3);ax/=np.linalg.norm(ax);u=np.cross(ax,[.3,.8,.5]);u/=np.linalg.norm(u);v=np.cross(ax,u);n=9;d0=g.uniform(-.38,.38)*R0;P=[]
        for i in range(n*230):
            t=i/230;d=d0+(t-n/2)*r*2.15;q=math.sqrt(max(1e-9,(R0*(.93+.07*b/B)+.0004*math.sin(t*3))**2-d*d));a=2*math.pi*t;P.append(ax*d+(u*math.cos(a)+v*math.sin(a))*q+np.array([x,y,R0]))
        buk(P,r,m)
    if uc:
        C=np.array(uc,'f8');t=np.linspace(0,len(C)-1,420);Q=[]
        for w in t:
            i=int(min(w,len(C)-1.0001));f=w-i;p=[C[max(0,min(len(C)-1,i+k))] for k in(-1,0,1,2)];Q.append(.5*(2*p[1]+(p[2]-p[0])*f+(2*p[0]-5*p[1]+4*p[2]-p[3])*f*f+(3*p[1]-p[0]-3*p[2]+p[3])*f**3))
        buk(Q,r,m)
PA=yun('a',(243,190,206));KP=yun('k',(228,40,104));LC=yun('l',(26,34,66));BE=yun('b',(236,232,224))
yumak(-.222,.262,.040,KP,1);yumak(-.232,.150,.036,PA,2,uc=[(-.232,.114,.012),(-.236,.095,.002),(-.215,.050,.0014),(-.245,.010,.0014),(-.205,-.030,.0014),(-.238,-.066,.0014)])
yumak(.205,-.312,.037,LC,3);yumak(.118,-.330,.031,BE,4)
# bambu şişler
bm,nt,b=mat('bambu');nt.links.new(mixc(nt,ramp(nt,noisen(nt,90,5,.6,2),.3,.7,0,1),(.62,.42,.20),(.78,.58,.33)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.38;b.inputs['Coat Weight'].default_value=.3
def sis(x,y,rot,z,L=.235,r=.0027):yerles([boru([(0,.0003),(.003,.0010),(.012,r),(L,r)],bm,32),boru([(L-.001,.0030),(L,.0060),(L+.004,.0068),(L+.008,.0060),(L+.0095,.0025),(L+.0097,.0002)],bm,40)],x,y,z,rot,0)
sis(.050,-.300,188,.0070);sis(.040,-.338,171,.0072)
area((-.95,.70,.60),(0,0,0),.40,.6,25,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.45,1.0)
cek2(*((e2,'k20rf') if os.environ.get('IKI') else (e,'k20f')),(.0,-.23,1.12),(.0,-.004,0),34.6,roll=0,exp=float(os.environ.get('EX','.30')),f=10)
