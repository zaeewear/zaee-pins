from masa import *
from mathutils import Matrix
random.seed(428)
duvar('concrete_floor_worn_001',1.5,(.35,.2),.70,.9,.5,kab=.06)
PW=.322;PH=PW*2900/2700;e=kagit('k28',-.104,.138,PW,PH,2.1,.0010,(.003,.007,.0,.006),.0007)
import cv2
h=np.load('tex/k28h.npy');rd=np.load('tex/k28c.npy').astype('f4')
# kenar payı + çerçeve
pw=110;h=np.pad(h,pw);rd=np.pad(rd,pw);H1,W1=h.shape;NX=900;NY=int(NX*H1/W1);h=cv2.resize(cv2.GaussianBlur(h,(0,0),1),(NX,NY),interpolation=cv2.INTER_AREA);rd=cv2.resize(rd,(NX,NY),interpolation=cv2.INTER_AREA)
BW=.252;BH=BW*NY/NX;CX,CY,RO=.120,-.150,-2.8;TB=.0165;print('blok',BW,BH)
yy,xx=np.mgrid[:NY,:NX].astype('f4');r=np.random.default_rng(3);kn=np.minimum(np.minimum(xx,NX-1-xx),np.minimum(yy,NY-1-yy));cer=np.clip((26-kn)/2.2,0,1)
def gur2(s):g=cv2.GaussianBlur(r.normal(0,1,(NY,NX)).astype('f4'),(0,0),s);return g/g.std()
# oyma izleri: desenin çevresini izleyen yivler
ds=cv2.distanceTransform(np.uint8(h<.4),cv2.DIST_L2,5)+gur2(14)*2.5;yiv=np.abs(np.sin(ds*math.pi/8.5));yiv=yiv**.7*(.75+.25*np.sin((xx*.7+yy)*.05+gur2(20)*2));dz=np.clip(ds/9,0,1)
z=np.where(h>.4,1,0)*0+h*.0026+(1-h)*(-.0014*dz+.0015*yiv*dz)
z=np.maximum(z,cer*.0026)+gur2(1.2)*.00002
V=np.stack([(xx/(NX-1)-.5)*BW,(.5-yy/(NY-1))*BH,TB+z],2).reshape(-1,3);i=(np.arange(NY-1)[:,None]*NX+np.arange(NX-1)[None]).ravel();F=np.stack([i,i+NX,i+NX+1,i+1],1)
mur=np.clip((h-.46)*5,0,1)*(1-cer);benek=np.clip(1-np.clip(gur2(1.4)-1.7,0,1)*1.2-np.clip(gur2(9)-1.9,0,1)*.7,.25,1);mur=mur*benek
C=np.stack([mur,rd*np.ones_like(mur),np.clip(1-h,0,1)*dz,np.ones_like(mur)],2).reshape(-1,4)
me=bpy.data.meshes.new('kalip');me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype('f4').ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.astype('i4').ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4'));me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.update(calc_edges=True)
at=me.color_attributes.new('m','FLOAT_COLOR','POINT');at.data.foreach_set('color',C.astype('f4').ravel())
def ahsap(n,a,b_,ink=False,rough=.55,sc_=(7,150,150)):
    m,nt,b=mat(n);N=nt.nodes;co=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sc_;t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1;t.inputs['Detail'].default_value=7;t.inputs['Distortion'].default_value=.4;nt.links.new(co.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],t.inputs[0]);w=mixc(nt,ramp(nt,t.outputs[0],.30,.72,0,1),a,b_);b.inputs['Roughness'].default_value=rough
    if ink:
        v=N.new('ShaderNodeVertexColor');v.layer_name='m';s=N.new('ShaderNodeSeparateColor');nt.links.new(v.outputs[0],s.inputs[0]);mur=mixc(nt,s.outputs[1],(.012,.012,.014),(.27,.006,.012));x=N.new('ShaderNodeMix');x.data_type='RGBA';nt.links.new(s.outputs[0],x.inputs['Factor']);nt.links.new(w,x.inputs['A']);nt.links.new(mur,x.inputs['B']);nt.links.new(x.outputs['Result'],b.inputs['Base Color']);nt.links.new(ramp(nt,s.outputs[0],0,1,.62,.30),b.inputs['Roughness'])
    else:nt.links.new(w,b.inputs['Base Color'])
    bumps(nt,b,[(t.outputs[0],.30,.0003)]);return m
def mixfix():pass
ka=ahsap('kalipA',(.30,.135,.058),(.48,.25,.115),True);me.materials.append(ka);yan=ahsap('kalipY',(.27,.12,.05),(.44,.22,.10))
bas=set(sc.objects);sc.collection.objects.link(bpy.data.objects.new('kalip',me));box(-BW/2,BW/2,-BH/2,BH/2,0,TB+.0004-.001,yan,.0006)
# yan yüz üstü: çerçeve ile gövdeyi kapatan ince duvar
for a in((-BW/2-.0002,-BW/2+.0006,-BH/2,BH/2),(BW/2-.0006,BW/2+.0002,-BH/2,BH/2),(-BW/2,BW/2,-BH/2-.0002,-BH/2+.0006),(-BW/2,BW/2,BH/2-.0006,BH/2+.0002)):box(*a,.001,TB+.0026,yan,.0003)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],CX,CY,.0004,RO)
# oyma bıçakları
cel=simple('celik',(.66,.67,.69),.20,1);prc=simple('pirinc',(.72,.50,.20),.28,1)
def bicak(x,y,rot,tip,c1,c2):
    sp=ahsap('sap%f'%x,c1,c2,rough=.32,sc_=(12,220,220));bas=set(sc.objects)
    boru([(0,.0008),(.0012,.0062),(.004,.0086),(.010,.0100),(.018,.0094),(.030,.0066),(.042,.0058),(.056,.0062),(.060,.0056)],sp,48);boru([(.0598,.0061),(.0605,.0064),(.069,.0062),(.0697,.0056)],prc,48)
    n=30;V=[];F=[];S=12
    for i in range(n+1):
        u=i/n;X=.069+u*.062;w=.0022+.0022*min(1,max(0,(u-.35)/.4));k={'u':.8,'v':1,'d':0}[tip]*min(1,max(0,(u-.3)/.4))
        for side in(0,1):
            for j in range(S+1):
                t=2*j/S-1;prof=(t*t if tip=='u' else abs(t))*k*.0036;V.append((X-(.004*abs(t) if u==1 and tip!='d' else (.004*(t+1)/2 if u==1 else 0)),t*w,prof-k*.0012+(.0008*(1-u*.75) if side else 0)))
    M=2*(S+1)
    for i in range(n):
        for j in range(S):F+=[(i*M+j,(i+1)*M+j,(i+1)*M+j+1,i*M+j+1),(i*M+S+1+j,i*M+S+2+j,(i+1)*M+S+2+j,(i+1)*M+S+1+j)]
        F+=[(i*M,i*M+S+1,(i+1)*M+S+1,(i+1)*M),(i*M+S,(i+1)*M+S,(i+1)*M+2*S+1,i*M+2*S+1)]
    obj('agz',V,F,cel,smooth=True).modifiers.new('e','EDGE_SPLIT').split_angle=math.radians(35);yerles([o for o in sc.objects if o not in bas],x,y,.0098,rot,0)
bicak(.106,.300,-84,'u',(.50,.27,.11),(.70,.43,.21));bicak(.155,.292,-92,'v',(.24,.08,.04),(.40,.16,.08));bicak(.200,.302,-88,'d',(.50,.27,.11),(.70,.43,.21));bicak(.240,.288,-95,'u',(.05,.04,.035),(.12,.09,.07))
# merdane
def merdane(x,y,rot):
    bas=set(sc.objects);lst=simple('lastik',(.016,.016,.018),.22,0,Coat_Weight=.5);dm=simple('dem',(.60,.61,.63),.25,1);sp=ahsap('msap',(.24,.08,.04),(.40,.16,.08),rough=.3,sc_=(12,220,220))
    o=boru([(0,.004),(.0003,.0148),(.001,.0155),(.079,.0155),(.0797,.0148),(.080,.004)],lst,96);o.matrix_world=Matrix.Translation((0,-.040,0))@Matrix.Rotation(math.radians(90),4,'Z')@o.matrix_world
    o=boru([(-.004,.0026),(.084,.0026)],dm,24);o.matrix_world=Matrix.Translation((0,-.040,0))@Matrix.Rotation(math.radians(90),4,'Z')@o.matrix_world
    def tel(P,r=.0021):
        cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=6;s=cu.splines.new('BEZIER');s.bezier_points.add(len(P)-1)
        for b,p in zip(s.bezier_points,P):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
        cu.materials.append(dm);sc.collection.objects.link(bpy.data.objects.new('tel',cu))
    tel([(0,-.0432,0),(.004,-.0445,.001),(.022,-.0435,.004),(.031,-.030,.005),(.034,-.006,.005),(.040,0,.005),(.052,0,.005)]);
    o=boru([(0,.0052),(.001,.0066),(.012,.0070),(.030,.0088),(.060,.0096),(.078,.0084),(.086,.0062),(.0885,.002)],sp,48);o.matrix_world=Matrix.Translation((.050,0,.005))@o.matrix_world
    o=boru([(0,.0060),(.0005,.0068),(.007,.0068),(.0075,.0060)],prc,48);o.matrix_world=Matrix.Translation((.045,0,.005))@o.matrix_world
    bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],x,y,.0159,rot,0)
merdane(-.205,-.170,-24)
# mürekkep kâsesi
kase(-.095,-.135,.0004,r=.030,h=.012,col=(.80,.79,.76))
km,nt,b=mat('kmur');b.inputs['Base Color'].default_value=(.25,.006,.012,1);b.inputs['Roughness'].default_value=.18;b.inputs['Coat Weight'].default_value=.5;n=70;V=[]
for i in range(n+1):
    for j in range(n+1):
        X,Y=2*i/n-1,2*j/n-1;X,Y=X*math.sqrt(1-Y*Y/2)*.0268,Y*math.sqrt(1-X*X/2)*.0268;q=math.hypot(X,Y);V.append((-.095+X,-.135+Y,.0078+.0007*math.sin(q*330+2*math.atan2(Y,X))*(1-(q/.0268)**4)+.0010*noise.noise(Vector((X*80,Y*80,2)))))
obj('m',V,[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)],km,smooth=True)
# talaş kıvrımları
tm=[ahsap('tls%d'%k,(.40,.20,.09),(.60,.35,.17),rough=.65,sc_=(60,60,60)) for k in range(2)]
def kivrim(x,y,z0,rot):
    n=36;L=R(.007,.020);w=R(.0010,.0026);tur=R(.6,2.6);rr=L/(tur*2*math.pi)*1.3;hel=R(.0,.004);V=[]
    for i in range(n+1):
        u=i/n;a=u*tur*2*math.pi;ra=rr*(1+.35*u);ww=w*math.sin(min(1,max(.05,u*1.05))*math.pi)**.5 if 0<u<1 else w*.2
        for s in(-1,1):V.append((ra*math.sin(a),s*ww+hel*u,rr*1.35-ra*math.cos(a)))
    o=obj('tls',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],random.choice(tm),smooth=True);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.00018;yerles([o],x,y,z0,rot,R(-50,50))
for i in range(46):
    x,y=random.gauss(-.055,.055),random.gauss(-.262,.034)
    if x>-.015 or y<-.335 or y>-.18 or math.hypot(x+.095,y+.135)<.036:continue
    kivrim(x,y,.0006,R(0,360))
for i in range(16):kivrim(R(.055,.255),R(.018,.150),.0006,R(0,360))
for i in range(9):kivrim(CX+R(-.10,.10),CY+R(-.13,.13),TB+.0034,R(0,360))
area((-.95,.70,.42),(0,0,0),.40,.6,24,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.5,(1,.97,.93),False);isik('photo_studio_loft_hall',.45,1.0)
cek2(e,'k28f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.20')),f=10)
