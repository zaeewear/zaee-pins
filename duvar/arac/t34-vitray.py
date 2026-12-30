from masa import *
from mathutils import Matrix
random.seed(434)
duvar('oak_veneer_01',1.0,(.3,.2),.95,.50,.5,kab=.06)
PW=.292;PH=PW*2900/2700;e=kagit('k34',-.106,.154,PW,PH,1.6,.0010,(.0,.007,.0,.0),.0005)
# --- ışıklı masa + vitray pano
PX,PY,RO=.052,-.150,-4
WP=.316;HP=WP*1272/1472
cer=simple('cerceve',(.018,.018,.020),.38,0,Coat_Weight=.3);em=bpy.data.materials.new('isikli');em.use_nodes=True;nt=em.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.9,.92,.95,1);b.inputs['Emission Color'].default_value=(1,.97,.92,1);b.inputs['Emission Strength'].default_value=.80;b.inputs['Roughness'].default_value=.3
bas=set(sc.objects);box(-WP/2-.021,WP/2+.021,-HP/2-.021,HP/2+.021,0,.0060,cer,.0022);box(-WP/2-.013,WP/2+.013,-HP/2-.013,HP/2+.013,.0040,.0064,em,.0004)
Hm=np.load('tex/k34h.npy');ny,nx=Hm.shape;xx,yy=np.meshgrid((np.arange(nx)/(nx-1)-.5)*WP,(.5-np.arange(ny)/(ny-1))*HP);zz=.0078+Hm*.0021
V=np.c_[xx.ravel(),yy.ravel(),zz.ravel()].astype('f4');I=np.arange(nx*ny).reshape(ny,nx);Q=np.c_[I[:-1,:-1].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel(),I[:-1,1:].ravel()]
me=bpy.data.meshes.new('v');me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(Q.size);me.loops.foreach_set('vertex_index',Q.ravel().astype('i4'));me.polygons.add(len(Q));me.polygons.foreach_set('loop_start',np.arange(0,Q.size,4,dtype='i4'));me.polygons.foreach_set('loop_total',np.full(len(Q),4,'i4'));me.update();me.validate()
ul=me.uv_layers.new();U=np.c_[I.ravel()%nx/(nx-1),1-(I.ravel()//nx)/(ny-1)].astype('f4');ul.data.foreach_set('uv',U[Q.ravel()].ravel());me.polygons.foreach_set('use_smooth',np.ones(len(Q),bool))
m,nt,b=mat('vitray');N=nt.nodes;lk=nt.links
def tx(fn,nc=False):
    t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('tex/'+fn+'.png'))
    if nc:t.image.colorspace_settings.name='Non-Color'
    return t.outputs[0]
cam_=tx('k34v');ku=tx('k34k',True)
def mth(op,a,b_):
    q=N.new('ShaderNodeMath');q.operation=op
    for i,v in enumerate((a,b_)):
        if isinstance(v,(int,float)):q.inputs[i].default_value=v
        else:lk.new(v,q.inputs[i])
    return q.outputs[0]
lk.new(mixc(nt,ku,(.02,.02,.02),(.30,.30,.31)),b.inputs['Base Color']);lk.new(ku,b.inputs['Metallic']);lk.new(cam_,b.inputs['Emission Color']);lk.new(mth('MULTIPLY',mth('SUBTRACT',1,ku),1.25),b.inputs['Emission Strength']);lk.new(mth('ADD',.10,mth('MULTIPLY',ku,.34)),b.inputs['Roughness'])
bumps(nt,b,[(noisen(nt,55,3),.35,.0012),(noisen(nt,700,4),.25,.00025)])
me.materials.append(m);o=bpy.data.objects.new('v',me);sc.collection.objects.link(o)
yerles([o for o in sc.objects if o not in bas],PX,PY,.0004,RO)
# --- kesilmiş renkli camlar
def cammat(n,c):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;N=nt.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');t=N.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(*[v**.5 for v in c],1);d=N.new('ShaderNodeBsdfTranslucent');d.inputs[0].default_value=(*c,1);df=N.new('ShaderNodeBsdfDiffuse');df.inputs[0].default_value=(*c,1);g=N.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.05;f=N.new('ShaderNodeFresnel');f.inputs[0].default_value=1.75
    no=noisen(nt,60,3);bu=N.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.25;bu.inputs['Distance'].default_value=.0012;nt.links.new(no,bu.inputs['Height']);nt.links.new(bu.outputs[0],g.inputs['Normal'])
    a=N.new('ShaderNodeMixShader');a.inputs[0].default_value=.30;nt.links.new(t.outputs[0],a.inputs[1]);nt.links.new(df.outputs[0],a.inputs[2]);x=N.new('ShaderNodeMixShader');nt.links.new(f.outputs[0],x.inputs[0]);nt.links.new(a.outputs[0],x.inputs[1]);nt.links.new(g.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0]);return m
pem=cammat('pembe',(.86,.05,.26));kiz=cammat('kirmizi',(.66,.015,.02));yem=cammat('yesil',(.03,.36,.11));krm=cammat('krem',(.86,.82,.72));mav=cammat('mavi',(.42,.58,.66))
def parca(P,m,x,y,r,z=.0006,h=.003):
    n=len(P);v=[(p[0],p[1],0) for p in P]+[(p[0],p[1],h) for p in P];f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new('p',me);sc.collection.objects.link(o);b=o.modifiers.new('b','BEVEL');b.width=.0004;b.segments=2;o.location=(x,y,z);o.rotation_euler.z=math.radians(r)
s=1e-3
def K(*p):return [(a*s,b*s) for a,b in p]
parca(K((-26,-20),(24,-24),(30,8),(6,26),(-22,18)),pem,.112,.262,12)
parca(K((-22,-24),(16,-22),(26,4),(20,24),(-18,16)),kiz,.170,.262,-14)
parca(K((-9,-34),(10,-30),(13,30),(-7,36)),yem,.216,.250,-9)
parca(K((-24,-16),(22,-18),(26,14),(-10,20)),krm,.116,.200,-7)
parca(K((-30,-18),(26,-22),(20,20),(-20,22)),mav,.190,.186,10)
parca(K((-12,-10),(14,-8),(2,14)),pem,.150,.170,40);parca(K((-9,-8),(10,-9),(6,11)),kiz,.082,.226,70)
# --- cam kesici, havya, kurşun çubuk, lehim
pr=simple('pirinc',(.78,.55,.24),.24,1);ah=simple('sap',(.20,.075,.030),.45,0,Coat_Weight=.35);ce=simple('celik',(.62,.62,.63),.25,1);ba=simple('bakir',(.72,.34,.19),.3,1);ku2=simple('kursun',(.34,.34,.35),.42,1)
def havya(x,y,r):
    bas=set(sc.objects);boru([(0,.006),(.002,.0095),(.012,.0112),(.045,.0118),(.075,.0098),(.090,.0088),(.094,.0100),(.098,.0085)],ah,64);boru([(.0975,.0060),(.099,.0066),(.101,.0060),(.140,.0060),(.141,.0072),(.146,.0072),(.147,.0056)],ce,48);boru([(.146,.0040),(.170,.0040),(.181,.0010),(.1815,.0004)],ba,40);yerles([o for o in sc.objects if o not in bas],x,y,.0122,r)
havya(-.214,-.300,97)
for i,(x,y,r,L) in enumerate(((-.178,-.330,91,.21),(-.157,-.334,87,.18))):
    bas=set(sc.objects);box(0,L,-.0032,.0032,0,.0011,ku2,.0004);box(0,L,-.0008,.0008,.0008,.0042,ku2,.0002);box(0,L,-.0032,.0032,.0040,.0051,ku2,.0005);yerles([o for o in sc.objects if o not in bas],x,y,.0004,r)
P=[]
for i in range(420):t=i/419;a=t*2*math.pi*5.2;R=.0125+.0026*a/(2*math.pi)*.95;P.append((-.194+R*math.cos(a),-.052+R*math.sin(a),.0014+.0003*math.sin(a*1.7)))
for i in range(40):q=P[-1];P.append((q[0]+.0008*math.cos(-.4-i*.012),q[1]-.0008*math.sin(.9-i*.03),.0014))
strand(P,.00105,simple('lehim',(.72,.72,.74),.25,1))
area((-.95,.70,.55),(0,0,0),.40,.6,17,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,3.2,(1,.97,.93),False);isik('photo_studio_loft_hall',.42,1.0)
cek2(e,'k34f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
