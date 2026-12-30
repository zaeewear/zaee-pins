from masa import *
from mathutils import Matrix
from scipy.interpolate import PchipInterpolator as PI
import cv2
random.seed(449);R=random.Random(49);rng=np.random.default_rng(49)
duvar('dark_wood',1.1,(.2,.5),.42,.80,.6,kab=.05)
PW=.436;PH=PW*1850/3500;e=kagit('k49',.000,.180,PW,PH,-1.1,.0010,(.0,.006,.0,.0),.0005)
SW,SH=.425,.425*1180/3000;T=.019;BX,BY,RO=0,-.098,1.4
# --- mermer levha: kenarı murçla kırılmış
nx,ny=1500,590;D=cv2.resize(np.load('tex/k49d.npy'),(nx,ny),interpolation=cv2.INTER_AREA)[::-1]*(SW/3000);X,Y=np.meshgrid(np.linspace(-SW/2,SW/2,nx),np.linspace(-SH/2,SH/2,ny))
def gur(s,a=1.):g=cv2.GaussianBlur(rng.normal(0,1,(ny,nx)).astype('f4'),(0,0),s);return a*g/g.std()
ken=np.minimum(np.minimum(X+SW/2,SW/2-X),np.minimum(Y+SH/2,SH/2-Y));kir=.0034+.0011*gur(22)+.0006*gur(7);t=np.clip(1-ken/np.maximum(kir,.0012),0,1);Z=T-.0052*t**1.3*(1+.18*gur(5))
Z-=np.clip(D*1.05,0,.0052)+.00010*gur(2.2)*(D>.0004);Z+=.00003*gur(1.5)*(t>0)*8
kx=1-.0016*(1+gur(26)[ny//2:ny//2+1,:])*0;V=np.c_[X.ravel(),Y.ravel(),Z.ravel()];I=np.arange(nx*ny).reshape(ny,nx)
# kenar çizgisi düz kalmasın
kay=.0015*gur(46)+.00045*gur(11);W_=np.exp(-ken/.004);V[:,0]-=(np.sign(X)*np.exp(-(SW/2-abs(X))/.004)*(abs(kay)+.0002)).ravel();V[:,1]-=(np.sign(Y)*np.exp(-(SH/2-abs(Y))/.004)*(abs(kay)+.0002)).ravel()
F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4);rim=np.r_[I[0,:],I[1:,-1],I[-1,-2::-1],I[-2:0:-1,0]];b0=len(V);Vb=V[rim].copy();Vb[:,2]=0;V=np.r_[V,Vb];n=len(rim);q=np.arange(n);F=np.r_[F,np.stack([rim,b0+q,b0+(q+1)%n,rim[(q+1)%n]],-1)]
mm,nt,b=mat('mermer');L=nt.links;tc=nt.nodes.new('ShaderNodeTexCoord')
bu=noisen(nt,7,9,1,1);da=nt.nodes.new('ShaderNodeTexNoise');da.inputs['Scale'].default_value=9;da.inputs['Detail'].default_value=12;da.inputs['Roughness'].default_value=.62;da.inputs['Distortion'].default_value=1.6;mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,.6);mp.inputs['Scale'].default_value=(1,2.3,1);L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],da.inputs['Vector'])
def math_(op,a,c):
    m=nt.nodes.new('ShaderNodeMath');m.operation=op;(L.new(a,m.inputs[0]) if hasattr(a,'links') else setattr(m.inputs[0],'default_value',a));(L.new(c,m.inputs[1]) if hasattr(c,'links') else setattr(m.inputs[1],'default_value',c));return m.outputs[0]
dv=math_('ABSOLUTE',math_('SUBTRACT',da.outputs['Fac'],.5),0);damar=ramp(nt,dv,.0,.035,.75,0)
c0=mixc(nt,ramp(nt,bu,.35,.72,0,1),(.80,.79,.775),(.60,.60,.605));m1=nt.nodes.new('ShaderNodeMixRGB');L.new(damar,m1.inputs[0]);L.new(c0,m1.inputs[1]);m1.inputs[2].default_value=(.27,.28,.30,1)
ti=nt.nodes.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(f'{os.getcwd()}/tex/k49t.png');ti.image.colorspace_settings.name='Non-Color';ti.extension='EXTEND';L.new(tc.outputs['Generated'],ti.inputs[0])
m2=nt.nodes.new('ShaderNodeMixRGB');L.new(ti.outputs[0],m2.inputs[0]);L.new(m1.outputs[0],m2.inputs[1]);m2.inputs[2].default_value=(.012,.012,.013,1);L.new(m2.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.22;b.inputs['Subsurface Weight'].default_value=.0
me=bpy.data.meshes.new('levha');me.from_pydata(V.tolist(),[],F.tolist());me.materials.append(mm);me.polygons.foreach_set('use_smooth',[True]*len(F));me.update();o=bpy.data.objects.new('levha',me);sc.collection.objects.link(o)
grup=set(sc.objects)-{o}
# --- yaprak: testere kenar, damar, orta kıvrım
def yesil(n,c1,c2):
    m,nt,b=mat(n);nn=noisen(nt,60,6);nt.links.new(mixc(nt,nn,c1,c2),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42;b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Radius'].default_value=(.002,.004,.001);b.inputs['Coat Weight'].default_value=.15;return m
YE=[yesil('y%d'%i,*c) for i,c in enumerate((((.060,.170,.028),(.13,.30,.055)),((.085,.22,.035),(.18,.38,.075)),((.045,.135,.025),(.10,.24,.045))))]
DM=simple('dal',(.085,.045,.022),.7)
def yaprak(x,y,z,rot,L_,en=.36,egri=.010,tw=0,m=None):
    nu,nv=150,36;V=[];F=[];dis=17
    for i in range(nu+1):
        u=i/nu;w=en*L_*(math.sin(math.pi*u**.80))**.85*(1-.25*u);sh=((u*dis)%1);w*=1+.13*(sh-.5)*(1 if .04<u<.97 else 0)
        for j in range(nv+1):
            v=2*j/nv-1;yan=abs(v);vd=math.sin((u*dis*.62-yan*.9)*math.pi*2);pz=.0060*yan*(L_/.05)-.0036*yan**2*(L_/.05)+egri*(u*(1-u)*4*.45-u**3*.5)+.00034*max(0,vd)**2*yan**.5*(1-yan)*2-(.0007*math.exp(-(v/.05)**2))
            V.append((u*L_-.10*yan*w,v*w*.96,pz+tw*v*w*u))
    F=[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)];o=obj('yap',V,F,m or R.choice(YE));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.00025
    z0=min(v[2] for v in V);s=strand([(-.012,.001,.0010-z0*0),(-.005,0,.0010),(0,0,.0004),(L_*.55,0,egri*(.55*.45*4*.45-.166*.5)-.0002),(L_*.93,0,egri*(.93*.07*4*.45-.80*.5)-.0003)],.00050,simple('sap',(.20,.34,.09),.5));yerles([o,s],x,y,z-z0,rot)
# --- kiraz çiçeği: beş taç yaprak, ince damar, ercikler
cb,nt,b=mat('cicek');lw=nt.nodes.new('ShaderNodeTexCoord');nn=noisen(nt,200,3);nt.links.new(mixc(nt,nn,(.80,.76,.765),(.90,.88,.875)),b.inputs['Base Color']);vl=nt.nodes.new('ShaderNodeVectorMath');vl.operation='LENGTH';nt.links.new(lw.outputs['Object'],vl.inputs[0]);mr=ramp(nt,vl.outputs['Value'],.0012,.0085,.85,0);mx=nt.nodes.new('ShaderNodeMixRGB');nt.links.new(mr,mx.inputs[0]);nt.links.new(b.inputs['Base Color'].links[0].from_socket,mx.inputs[1]);mx.inputs[2].default_value=(.62,.30,.36,1);nt.links.new(mx.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55;b.inputs['Subsurface Weight'].default_value=.25;b.inputs['Subsurface Radius'].default_value=(.004,.003,.003)
GO=simple('gobek',(.36,.42,.10),.6);ER=simple('ercik',(.80,.78,.66),.6);UC=simple('ercuc',(.72,.46,.09),.6)
def cicek(x,y,z,r,egx=0,egy=0):
    P=[];a0=R.uniform(0,6.28)
    for k in range(5):
        nr,nt_=16,44;V=[];cup=R.uniform(.20,.40);dz=.0005*(k%2);ge=R.uniform(.44,.50)
        for i in range(nr+1):
            for j in range(nt_):
                th=6.28318*j/nt_;q=i/nr;px=.60+.42*q*math.cos(th);px-=.07*q**3*math.exp(-(th if th<3.14 else th-6.28318)**2/.05);py=ge*q*math.sin(th)*(.34+.66*min(1,max(0,px-.10)/.50)**.8);v=py/ge
                V.append((r*px,r*py,dz+r*(cup*px**1.7-.13*(1-v*v)*px*(1-px)+.030*math.sin(v*5+k*2)*px*px+.045*v*v*px)+.00010*math.sin(v*26)*px))
        F=[(i*nt_+j,(i+1)*nt_+j,(i+1)*nt_+(j+1)%nt_,i*nt_+(j+1)%nt_) for i in range(nr) for j in range(nt_)];o=obj('tac',V,F,cb);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.00016;o.matrix_world=Matrix.Rotation(a0+k*1.2566+R.gauss(0,.05),4,'Z');P.append(o)
    bas=set(sc.objects);lathe([(.0001,.0011),(.0008,.0010),(.0013,.0004),(.0015,0)],0,0,.0002,GO,20)
    for k in range(15):
        a=k*2.4+R.gauss(0,.15);q=r*R.uniform(.26,.46);h=r*R.uniform(.30,.46);strand([(0,0,.0006),(q*.4*math.cos(a),q*.4*math.sin(a),h*.6),(q*math.cos(a),q*math.sin(a),h)],.00010,ER);bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=6,radius=.00036,location=(q*math.cos(a),q*math.sin(a),h));bpy.context.object.data.materials.append(UC)
    bpy.context.view_layer.update();P+=[o for o in sc.objects if o not in bas];M=Matrix.Translation((x,y,z+.0008+abs(egx)*r*.5+abs(egy)*r*.5))@Matrix.Rotation(egx,4,'X')@Matrix.Rotation(egy,4,'Y')
    for o in P:o.matrix_world=M@o.matrix_world
def tomur(x,y,z,rot):
    bas=set(sc.objects);lathe([(.0001,.0086),(.0016,.0078),(.0032,.0052),(.0030,.0024),(.0012,.0004),(.0001,0)],0,0,0,cb,30);lathe([(.0026,.0030),(.0024,.0012),(.0010,-.0008),(.0001,-.0010)],0,0,0,YE[0],24);bpy.context.view_layer.update();o=[q for q in sc.objects if q not in bas];M=Matrix.Translation((x,y,z+.0032))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Rotation(math.radians(88),4,'Y')
    for q in o:q.matrix_world=M@q.matrix_world
Tz=T+.0004
# dallar (nakıştaki yerleşim)
def dal(P,r=.0011):strand([(x,y,Tz+r+dz) for x,y,dz in P],r,DM)
dal([(.012,.046,0),(-.010,.050,.0006),(-.034,.047,0),(-.058,.041,.0004),(-.084,.046,0)],.0013);dal([(-.034,.047,0),(-.040,.056,.001),(-.050,.064,.002)],.0008)
dal([(-.176,-.044,0),(-.150,-.050,.0006),(-.122,-.052,0),(-.104,-.045,.0004)],.0013);dal([(.150,-.040,0),(.126,-.048,.0005),(.098,-.050,0),(.070,-.044,0)],.0012);dal([(.082,.046,0),(.104,.052,.001),(.128,.050,0),(.146,.042,0)],.0011)
for a in((-.172,.042,160,.044),(-.128,-.044,236,.052),(-.012,-.040,292,.044),(.002,.044,58,.040),(.040,.036,42,.052),(.078,-.044,-64,.044),(.186,-.012,6,.046),(-.056,.036,128,.034)):yaprak(a[0],a[1],Tz+.0004,a[2]+R.gauss(0,4),a[3],R.uniform(.34,.40),R.uniform(.004,.010),R.uniform(-.8,.8))
for c in((-.052,.062,.0150),(-.030,.070,.0140),(-.078,.058,.0120),(-.018,.053,.0120),(-.180,-.042,.0145),(-.158,-.058,.0125),(.120,.056,.0155),(.144,.046,.0140),(.100,.062,.0120),(.150,-.046,.0150),(.128,-.056,.0125),(-.092,.042,.0110),(-.046,.044,.0105),(-.138,-.046,.0115),(.108,.040,.0105),(.100,-.046,.0110)):cicek(c[0],c[1],Tz+.0016,c[2],R.gauss(0,.13),R.gauss(0,.13))
tomur(-.196,-.066,Tz,150);tomur(.168,-.060,Tz,-40);tomur(-.010,.066,Tz,50)
bpy.context.view_layer.update();yerles([o]+[q for q in sc.objects if q not in grup and q is not o and q is not e and q.type in('MESH','CURVE')],BX,BY,.0006,RO)
# --- taşçı kalemi, tokmak, kırıklar
ce,nt,b=mat('kalem');cn=noisen(nt,300,6);nt.links.new(mixc(nt,cn,(.16,.16,.17),(.40,.40,.41)),b.inputs['Base Color']);b.inputs['Metallic'].default_value=1;nt.links.new(ramp(nt,cn,.2,.8,.25,.5),b.inputs['Roughness'])
k=boru([(-.078,.0002),(-.078,.0052),(-.0765,.0062),(-.070,.0055),(.030,.0052),(.045,.0050),(.0451,.0002)],ce,8,smooth=False)
V=[];K=[(.045,.0048,.0048),(.058,.0056,.0034),(.074,.0072,.0010),(.0765,.0074,.0002)]
for x,wy,wz in K:V+=[(x,-wy,-wz),(x,wy,-wz),(x,wy,wz),(x,-wy,wz)]
F=[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(3) for j in range(4)]+[(12,13,14,15),(3,2,1,0)];u=obj('uc',V,F,ce,smooth=False);yerles([k,u],-.060,-.238,.0066,14)
ah,nt,b=mat('tsap');cr=noisen(nt,60,7,1.2,12);nt.links.new(mixc(nt,cr,(.26,.13,.055),(.46,.27,.13)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45
P=np.array([(-.110,.0002),(-.109,.0072),(-.095,.0090),(-.060,.0082),(-.020,.0070),(.000,.0075)]);xs=np.linspace(-.110,0,60);s=boru(list(zip(xs,PI(P[:,0],P[:,1])(xs))),ah,48);kf=boru([(-.002,.0002),(-.002,.0165),(.001,.0190),(.030,.0225),(.052,.0225),(.055,.0200),(.055,.0002)],ce,72);kf.modifiers.new('k','EDGE_SPLIT').split_angle=math.radians(35);yerles([s,kf],.130,-.250,.0228,-7)
km=mm.copy();n=km.node_tree
for l in list(n.links):
    if l.to_node.type=='BSDF_PRINCIPLED' and l.to_socket.name=='Base Color':n.links.remove(l)
[q for q in n.nodes if q.type=='BSDF_PRINCIPLED'][0].inputs['Base Color'].default_value=(.78,.77,.75,1)
for i in range(190):
    if i<120:x,y=R.gauss(.010,.055),R.gauss(-.222,.018)
    else:x,y=R.uniform(-.23,.23),R.gauss(-.194,.006)
    if y>-.188 or y<-.30 or abs(x)>.24:continue
    r=min(.0050,.0009*math.exp(abs(R.gauss(0,.75))));V=[(r*R.uniform(.6,1.2)*math.cos(a+R.gauss(0,.2)),r*R.uniform(.5,1.1)*math.sin(a),z) for z in(0,r*R.uniform(.25,.7)) for a in np.arange(0,6.28,1.257)];c=5;o=obj('kirik',V,[tuple(range(c))[::-1],tuple(range(c,2*c))]+[(i_,(i_+1)%c,c+(i_+1)%c,c+i_) for i_ in range(c)],km,smooth=False);yerles([o],x,y,.0008,R.uniform(0,360),R.uniform(-12,12))
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.2,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k49f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.10')),f=10)
