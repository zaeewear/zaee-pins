from masa import *
from mathutils import Matrix
random.seed(437)
duvar('dark_wood',1.1,(.6,.4),.65,.62,.5,kab=.06)
PW=.246;PH=PW*3500/2500;e=kagit('k37',.112,-.137,PW,PH,-2.4,.0010,(.007,.0,.0,.0),.0005)
Hm=np.load('tex/k37h.npy');ny,nx=Hm.shape;WP=.302;HP=WP*ny/nx;CX,CY,RO=-.070,.180,2.6
bas=set(sc.objects)
tah,nt,b=mat('tahta');cr=noisen(nt,14,6,1,16);nt.links.new(mixc(nt,cr,(.075,.036,.016),(.19,.095,.042)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;bumps(nt,b,[(cr,.3,.0005)])
box(-WP/2-.019,WP/2+.019,-HP/2-.019,HP/2+.019,0,.0120,tah,.0018)
KN=9;xs=np.r_[np.linspace(-WP/2-.007,-WP/2,KN)[:-1],(np.arange(nx)/(nx-1)-.5)*WP,np.linspace(WP/2,WP/2+.007,KN)[1:]];ys=np.r_[np.linspace(HP/2+.007,HP/2,KN)[:-1],(.5-np.arange(ny)/(ny-1))*HP,np.linspace(-HP/2,-HP/2-.007,KN)[1:]]
X,Y=np.meshgrid(xs,ys);Hp=np.pad(Hm,KN-1,mode='edge');sol=np.clip(np.minimum(np.minimum(X-xs[0],xs[-1]-X),np.minimum(Y-ys[-1],ys[0]-Y))/.012,0,1);sol=sol*sol*(3-2*sol);Z=.0133+Hp*sol*1e-3+.0004*np.sin(X*31+1)*np.sin(Y*27)
NY,NX=X.shape;V=np.c_[X.ravel(),Y.ravel(),Z.ravel()].astype('f4');I=np.arange(NX*NY).reshape(NY,NX);Q=np.c_[I[:-1,:-1].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel(),I[:-1,1:].ravel()]
me=bpy.data.meshes.new('v');me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(Q.size);me.loops.foreach_set('vertex_index',Q.ravel().astype('i4'));me.polygons.add(len(Q));me.polygons.foreach_set('loop_start',np.arange(0,Q.size,4,dtype='i4'));me.polygons.foreach_set('loop_total',np.full(len(Q),4,'i4'));me.update();me.validate()
U=np.c_[(X.ravel()/WP+.5).clip(0,1),(Y.ravel()/HP+.5).clip(0,1)].astype('f4');me.uv_layers.new().data.foreach_set('uv',U[Q.ravel()].ravel());me.polygons.foreach_set('use_smooth',np.ones(len(Q),bool))
m,nt,b=mat('pirinc');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('tex/k37o.png'));t.image.colorspace_settings.name='Non-Color';t2=nt.nodes.new('ShaderNodeTexImage');t2.image=bpy.data.images.load(os.path.abspath('tex/k37b.png'));t2.image.colorspace_settings.name='Non-Color'
nt.links.new(mixc(nt,ramp(nt,t.outputs[0],.12,.75,0,1),(.80,.50,.19),(.085,.042,.018)),b.inputs['Base Color']);b.inputs['Metallic'].default_value=1
mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=.24;mr.inputs[4].default_value=.62;nt.links.new(t.outputs[0],mr.inputs[0]);nt.links.new(mr.outputs[0],b.inputs['Roughness']);bumps(nt,b,[(noisen(nt,300,4),.12,.0002)])
me.materials.append(m);o=bpy.data.objects.new('v',me);sc.collection.objects.link(o)
ce=simple('celik',(.50,.50,.51),.28,1);pr=simple('civi',(.78,.52,.22),.22,1);sap=simple('sap',(.24,.105,.040),.42,0,Coat_Weight=.35);kc=simple('koyucelik',(.16,.16,.17),.36,1)
for i in range(8):
    for y in(HP/2+.0035,-HP/2-.0035):lathe([(.0002,.0022),(.0014,.0019),(.0023,.0010),(.0025,0)],-WP/2+(i+.5)*WP/8,y,.0134,pr,28)
for i in range(6):
    for x in(WP/2+.0035,-WP/2-.0035):lathe([(.0002,.0022),(.0014,.0019),(.0023,.0010),(.0025,0)],x,-HP/2+(i+.5)*HP/6,.0134,pr,28)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],CX,CY,.0004,RO)
# --- kabartma kalemleri
R=random.Random(7)
for i,(uc,L) in enumerate(((.0004,.112),(.0022,.104),(.0012,.118),(.0030,.100),(.0008,.108))):
    bas=set(sc.objects);boru([(0,.0030),(.0010,.0036),(.010,.0038),(L*.72,.0038),(L*.9,.0022 if uc<.002 else .0032),(L,uc),(L+.0003,uc*.4)],kc if i%2 else ce,6 if i%2 else 40,smooth=not i%2);yerles([o for o in sc.objects if o not in bas],-.232+i*.0215,-.284+R.uniform(-.006,.006),.0040,88+R.uniform(-4,4))
# --- çekiç
bas=set(sc.objects);boru([(0,.0060),(.004,.0098),(.018,.0118),(.038,.0104),(.060,.0068),(.085,.0045),(.120,.0044),(.150,.0052),(.168,.0056),(.170,.0040)],sap,48)
once=set(sc.objects);boru([(-.026,.0002),(-.0255,.0040),(-.023,.0070),(-.019,.0080),(-.014,.0062),(-.010,.0068),(.010,.0068),(.013,.0066),(.017,.0120),(.0185,.0148),(.0225,.0150),(.0235,.0140),(.0236,.0002)],ce,64)
hd=[o for o in sc.objects if o not in once]
for o in hd:o.matrix_world=Matrix.Translation((.158,0,0))@Matrix.Rotation(math.radians(90),4,'Z')@o.matrix_world
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],-.200,-.135,.0152,12)
area((-.95,.70,.55),(0,0,0),.40,.6,26,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.2,(1,.97,.93),False);isik('photo_studio_loft_hall',.6,1.0)
cek2(e,'k37f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
