from masa import *
import cv2
random.seed(463);R=random.Random(63);rng=np.random.default_rng(63)
duvar(os.environ.get('DV','dark_wood'),1.3,(.1,.3),.45,float(os.environ.get('BR','.42')),.5,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k63',.001,.197,PW,PH,-.7,.0010,(.0,.006,.0,.0),.0005)
def gen(n,V,F,m,uv=None):
    V=np.asarray(V,'f4');F=np.asarray(F,'i4');me=bpy.data.meshes.new(n);me.from_pydata(V.tolist(),[],F.tolist());me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(F));me.update()
    if uv is not None:u=me.uv_layers.new(name='UVMap');vi=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',vi);u.data.foreach_set('uv',np.asarray(uv,'f4')[vi].ravel())
    o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
bas=set(sc.objects)
# --- ışıklı perde: ahşap kasa + gergin patiska
AX,AY=.122,.132;CK=.014
ah,nt,b=mat('kasa');v=noisen(nt,60,7,1,.06);nt.links.new(mixc(nt,ramp(nt,v,.3,.7,0,1),(.115,.050,.022),(.230,.112,.052)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42;b.inputs['Coat Weight'].default_value=.25;bumps(nt,b,[(v,.25,.0004)])
box(-AX,AX,AY-CK,AY,0,.020,ah,.0016);box(-AX,AX,-AY,-AY+CK,0,.020,ah,.0016)
for s in(-1,1):box(s*(AX-CK/2)-CK/2,s*(AX-CK/2)+CK/2,-AY+CK,AY-CK,0,.020,ah,.0016)
pe,nt,b=mat('perde');w1=noisen(nt,1900,2,1,.04);w2=noisen(nt,1900,2,.04,1);IX,IY=AX-CK,AY-CK
tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/.155,1/.175,0);nt.links.new(tc.outputs['Object'],mp.inputs[0]);gr=nt.nodes.new('ShaderNodeTexGradient');gr.gradient_type='SPHERICAL';nt.links.new(mp.outputs[0],gr.inputs[0])
EM=float(os.environ.get('EM','2.1'));is_=ramp(nt,gr.outputs[0],.05,.92,.13,1.);nt.links.new(mixc(nt,w1,mixc(nt,ramp(nt,gr.outputs[0],.05,.75,0,1),(1,.30,.055),(1,.60,.22)),mixc(nt,ramp(nt,gr.outputs[0],.05,.75,0,1),(1,.36,.075),(1,.68,.28))),b.inputs['Emission Color']);mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';nt.links.new(is_,mu.inputs[0]);mu.inputs[1].default_value=EM;nt.links.new(mu.outputs[0],b.inputs['Emission Strength']);b.inputs['Base Color'].default_value=(.10,.09,.075,1);b.inputs['Roughness'].default_value=.95;bumps(nt,b,[(w1,.3,.0003),(w2,.3,.0003)])
gen('perde',[(-IX,-IY,.0165),(IX,-IY,.0165),(IX,IY,.0165),(-IX,IY,.0165)],[(0,1,2,3)],pe)
ce=simple('celik',(.62,.62,.64),.24,1);pir=simple('pirinc',(.76,.54,.22),.24,1)
for sx in(-1,1):
    for sy in(-1,1):bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=14,radius=.0026,location=(sx*(AX-CK/2),sy*(AY-CK/2),.0200));bpy.context.object.scale=(1,1,.45);bpy.context.object.data.materials.append(pir)
# --- tasvir
PG=.186;PY_=PG*700/610;ox,oy=0,-.0;n=60;X,Y=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,n));Z=.0177+.0007*np.sin(X*5+Y*3+.5)**2+.0005*np.sin(Y*9+X*2)
de,nt,b=mat('deri');u_=nt.nodes.new('ShaderNodeUVMap');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{os.getcwd()}/tex/k63c.png');t.interpolation='Cubic';nt.links.new(u_.outputs[0],t.inputs[0])
tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/.155,1/.175,0);nt.links.new(tc.outputs['Object'],mp.inputs[0]);gr=nt.nodes.new('ShaderNodeTexGradient');gr.gradient_type='SPHERICAL';nt.links.new(mp.outputs[0],gr.inputs[0]);mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';nt.links.new(ramp(nt,gr.outputs[0],.05,.92,.16,1.),mu.inputs[0]);mu.inputs[1].default_value=EM*.80;nt.links.new(mu.outputs[0],b.inputs['Emission Strength']);sc_=nt.nodes.new('ShaderNodeVectorMath');sc_.operation='MULTIPLY';sc_.inputs[1].default_value=(1,.80,.55);ga=nt.nodes.new('ShaderNodeGamma');ga.inputs[1].default_value=1.75;nt.links.new(t.outputs[0],ga.inputs[0]);nt.links.new(ga.outputs[0],sc_.inputs[0]);nt.links.new(sc_.outputs[0],b.inputs['Emission Color']);h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Value'].default_value=.10;nt.links.new(t.outputs[0],h.inputs['Color']);nt.links.new(h.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.5;b.inputs['Specular IOR Level'].default_value=.12;bumps(nt,b,[(noisen(nt,260,5),.25,.0004)])
I=np.arange(n*n).reshape(n,n);xy=lambda u,v:(ox+(u-.5)*PG,oy+(.5-v)*PY_)
gen('tasvir',np.c_[(ox+(X-.5)*PG).ravel(),(oy+(.5-Y)*PY_).ravel(),Z.ravel()],np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4),de,np.c_[X.ravel(),1-Y.ravel()])
# eklem düğümleri
ip=simple('kiris',(.62,.50,.34),.6)
for u,v in np.load('tex/k63j.npy'):
    x,y=xy(u,v)
    for k in range(3):a=k*1.05+R.uniform(0,.4);strand([(x-.0021*math.cos(a),y-.0021*math.sin(a),.0186),(x,y,.0205+k*.0004),(x+.0021*math.cos(a),y+.0021*math.sin(a),.0186)],.00052,ip)
    a=R.uniform(0,6.28);strand([(x,y,.0208),(x+.003*math.cos(a),y+.003*math.sin(a),.0204),(x+.0062*math.cos(a+.5),y+.0062*math.sin(a+.5),.0190)],.00034,ip)
bpy.context.view_layer.update();TX,TY,TR=-.083,-.084,1.2;yerles([o for o in sc.objects if o not in bas],TX,TY,.0006,TR)
def dun(x,y):
    a=math.radians(TR);return(TX+x*math.cos(a)-y*math.sin(a),TY+x*math.sin(a)+y*math.cos(a))
# --- oynatma çubuğu: ucu gövdedeki deliğe girer
j=np.load('tex/k63j.npy');cu,nt,b=mat('cubuk');v=noisen(nt,120,6,.06,1);nt.links.new(mixc(nt,v,(.42,.25,.12),(.60,.40,.22)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.4;b.inputs['Coat Weight'].default_value=.3
bas=set(sc.objects);boru([(0,.0002),(.0004,.0011),(.006,.0014),(.010,.0023),(.03,.0027),(.170,.0029),(.1705,.0040),(.174,.0048),(.178,.0040),(.1795,.0002)],cu,40)
bpy.context.view_layer.update();qx,qy=dun(*xy(*(np.array([(300-80)/610,(1335-930)/700]))));OB=[o for o in sc.objects if o not in bas]
from mathutils import Matrix
for o in OB:o.matrix_world=Matrix.Translation((qx,qy,.0212))@Matrix.Rotation(math.radians(11),4,'Z')@Matrix.Rotation(math.radians(.6),4,'Y')@o.matrix_world
# --- kök boya kâseleri
por=simple('porselen',(.68,.66,.61),.16,0,Coat_Weight=.6)
def kase(x,y,c,r=.0185):
    lathe([(.0001,.0012),(r*.55,.0012),(r*.60,.0),(r*.66,.0002),(r*.68,.0020),(r*.90,.0070),(r,.0135),(r*1.01,.0140),(r*.985,.0143),(r*.955,.0136),(r*.86,.0078),(r*.62,.0034),(.0001,.0028)],x,y,.0006,por,96)
    m,nt,b=mat('boya%d'%int(x*1e4+y*1e5));b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=.06;b.inputs['Coat Weight'].default_value=.4;bumps(nt,b,[(noisen(nt,55,2),.04,.0010)]);lathe([(.0001,.0098),(r*.90,.0098),(r*.925,.0103)],x,y,.0006,m,96)
kase(.098,.066,(.42,.012,.008));kase(.146,.071,(.006,.110,.036));kase(.194,.064,(.60,.27,.012))
# --- fırça
bas=set(sc.objects);boru([(0,.0002),(.0003,.0016),(.010,.0024),(.05,.0032),(.105,.0036),(.128,.0030)],simple('sap',(.045,.012,.010),.25,0,Coat_Weight=.8),40);boru([(.1278,.0031),(.1282,.0034),(.146,.0032),(.1465,.0028)],pir,40)
kil=simple('kil',(.12,.022,.014),.6)
for i in range(240):
    a=R.uniform(0,6.28);q=math.sqrt(R.random())*.0027;l=R.uniform(.013,.0165);strand([(.145,q*math.cos(a),q*math.sin(a)),(.145+l*.5,q*1.15*math.cos(a),q*1.15*math.sin(a)),(.145+l,q*.12*math.cos(a),q*.12*math.sin(a))],.00012,kil)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],.226,-.056,.0044,163)
# --- nevregan bıçakları
sp=[simple('sap%d'%i,c,.35,0,Coat_Weight=.4) for i,c in enumerate(((.26,.11,.045),(.50,.31,.16),(.11,.05,.028)))]
def bicak(x,y,rot,m,k):
    A=[boru([(0,.0002),(.0003,.0034),(.004,.0048),(.030,.0044),(.050,.0052),(.062,.0042),(.0625,.0038)],m,48),boru([(.0620,.0040),(.0624,.0043),(.0690,.0036),(.0694,.0026)],pir,40),boru([(.0690,.0019),(.088,.0016)],ce,24)]
    u=[(.0878,-.0016),(.0878,.0016),(.0980,.0030),(.1080,.0022 if k==0 else .0034),(.1110,-.0030 if k==0 else -.0034),(.0980,-.0030)];h=.0005;V=[(a,b,-h) for a,b in u]+[(a,b,h) for a,b in u];o=obj('agiz',V,[(0,1,2,3,4,5)[::-1],(6,7,8,9,10,11)]+[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)],ce);q=o.modifiers.new('b','BEVEL');q.width=.0003;A.append(o);yerles(A,x,y,.0054,rot)
bicak(.096,-.098,-7,sp[0],0);bicak(.101,-.121,-12,sp[1],1);bicak(.095,-.147,-5,sp[2],0)
# --- kesilmiş deri kırpıntıları + boyasız deri parçası
kr=[simple('kir%d'%i,c,.45) for i,c in enumerate(((.62,.42,.22),(.72,.53,.31),(.50,.31,.15)))]
for i in range(110):
    x,y=(R.gauss(.150,.030),R.gauss(-.196,.014)) if i<80 else (R.uniform(.075,.23),R.uniform(-.245,-.085));a=R.uniform(0,6.28);l=R.uniform(.0014,.0032);w=l*R.uniform(.22,.42);k=10;t=np.linspace(0,math.pi,k);b_=R.uniform(.2,.6)*l;P=[(l*math.cos(u),b_*math.sin(u)+w*math.sin(u)) for u in t]+[(l*math.cos(u)*.9,b_*math.sin(u)*.7-w*.2) for u in t[::-1]]
    c,s=math.cos(a),math.sin(a);z=.0009+R.random()*.0005;V=[(x+p*c-q*s,y+p*s+q*c,z) for p,q in P];n_=len(V);V+=[(p,q,r-.0004) for p,q,r in V];obj('kirp',V,[tuple(range(n_)),tuple(range(n_,2*n_))[::-1]]+[(i_,(i_+1)%n_,n_+(i_+1)%n_,n_+i_) for i_ in range(n_)],R.choice(kr))
area((-.95,.70,.55),(0,0,0),.40,.6,float(os.environ.get('AN','13')),(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.0,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,.9)
cek2(e,'k63f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
