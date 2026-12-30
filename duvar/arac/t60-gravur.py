from masa import *
random.seed(460);R=random.Random(60);rng=np.random.default_rng(60)
duvar(os.environ.get('DV','wood_table_001'),1.2,(.15,.45),.35,1.15,.6,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k60',-.001,.197,PW,PH,.9,.0010,(.0,.0,.006,.0),.0005)
def gen(n,V,F,m,sm=True):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in V],[],[tuple(f) for f in F]);me.materials.append(m);me.polygons.foreach_set('use_smooth',[sm]*len(F));me.update();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
bas=set(sc.objects)
# --- deri altlık
der,nt,b=mat('deri');v=noisen(nt,420,5,1,1,.6);nt.links.new(mixc(nt,noisen(nt,18,4),(.012,.011,.011),(.030,.027,.026)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55;bumps(nt,b,[(v,.45,.0006)]);LW=.212;LH=.0
hh=np.load('tex/k60h.npy');ny,nx=hh.shape;LH=LW*ny/nx;print(LH)
box(-LW/2-.012,LW/2+.012,-LH/2-.012,LH/2+.012,0,.0042,der,.0022)
# --- bakır levha: gerçek kabartma
st=1;hh=cv2.resize(hh,(1000,int(1000*ny/nx)),interpolation=cv2.INTER_AREA);ny,nx=hh.shape;X,Y=np.meshgrid(np.linspace(-LW/2,LW/2,nx),np.linspace(LH/2,-LH/2,ny));d=np.minimum(LW/2-abs(X),LH/2-abs(Y));Z=.0062+.00042*hh-.0012*np.clip(1-d/.0014,0,1)**2+.00025*np.sin(X*17+.6)*np.sin(Y*14)
V=np.c_[X.ravel(),Y.ravel(),Z.ravel()].astype('f4');I=np.arange(nx*ny).reshape(ny,nx);F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4)
me=bpy.data.meshes.new('levha');me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel().astype('i4'));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4'));me.polygons.foreach_set('loop_total',np.full(len(F),4,'i4'));me.update(calc_edges=True)
uv=me.uv_layers.new(name='UVMap');vi=F.ravel();uv.data.foreach_set('uv',np.c_[V[vi,0]/LW+.5,V[vi,1]/LH+.5].astype('f4').ravel());me.polygons.foreach_set('use_smooth',[True]*len(F))
ba,nt,b=mat('bakir');u_=nt.nodes.new('ShaderNodeUVMap')
def tx(n,cs):
    t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{os.getcwd()}/tex/{n}.png');t.image.colorspace_settings.name=cs;t.interpolation='Cubic';nt.links.new(u_.outputs[0],t.inputs[0]);return t.outputs[0]
nt.links.new(tx('k60c','sRGB'),b.inputs['Base Color']);nt.links.new(tx('k60r','Non-Color'),b.inputs['Roughness']);b.inputs['Metallic'].default_value=.92;bumps(nt,b,[(noisen(nt,1100,3,1,.12),.10,.0001)]);me.materials.append(ba);o=bpy.data.objects.new('levha',me);sc.collection.objects.link(o)
kn=simple('bakirk',(.55,.22,.12),.3,1)
for s in(-1,1):box(-LW/2+.0004,LW/2-.0004,s*(LH/2-.0008)-.0006,s*(LH/2-.0008)+.0006,.0042,.0051,kn,.0001);box(s*(LW/2-.0008)-.0006,s*(LW/2-.0008)+.0006,-LH/2+.0004,LH/2-.0004,.0042,.0051,kn,.0001)
bpy.context.view_layer.update();TX,TY,TR=-.074,-.084,1.6;yerles([o for o in sc.objects if o not in bas],TX,TY,.0006,TR)
def dun(x,y):
    a=math.radians(TR);return(TX+x*math.cos(a)-y*math.sin(a),TY+x*math.sin(a)+y*math.cos(a))
# --- gravür kalemleri: mantar sap, dört köşe çelik
ce=simple('celik',(.62,.62,.64),.2,1);pir=simple('pirinc',(.72,.50,.20),.24,1)
def sapm(n,c0,c1):
    m,nt,b=mat(n);g=noisen(nt,70,7,.2,4);nt.links.new(mixc(nt,ramp(nt,g,.3,.7,0,1),c0,c1),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.32;b.inputs['Coat Weight'].default_value=.4;return m
S1=sapm('sap1',(.17,.055,.022),(.32,.12,.05));S2=sapm('sap2',(.36,.20,.09),(.56,.34,.17));S3=sapm('sap3',(.035,.020,.014),(.085,.045,.028))
def kalem(x,y,rot,m,L=.066,w=.0016,z=.0,tilt=0):
    s=boru([(0,.0002),(.0006,.0060),(.003,.0098),(.008,.0118),(.013,.0112),(.018,.0085),(.024,.0062),(.031,.0052),(.036,.0050)],m,64);f=boru([(.0355,.0052),(.0360,.0056),(.0430,.0052),(.0440,.0040),(.0441,.0002)],pir,48)
    v=[];a0,a1=.043,.043+L
    for xx,k in((a0,1),(a1-.004,.82)):v+=[(xx,-w*k,-w*k),(xx,w*k,-w*k),(xx,w*k,w*k),(xx,-w*k,w*k)]
    v+=[(a1,-w*.1,-w*.82),(a1,w*.1,-w*.82)];o=obj('uc',v,[(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(6,7,8,9),(5,6,9),(7,4,8)],ce);q=o.modifiers.new('b','BEVEL');q.width=.00012;yerles([s,f,o],x,y,.0122+z,rot)
kalem(.106,.024,-20,S1);kalem(.112,-.018,-26,S2,.060);kalem(.106,-.060,-17,S3,.068,.0013)
# --- büyüteç
bas=set(sc.objects);cam,nt,b=mat('cam');b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=0;b.inputs['IOR'].default_value=1.5;b.inputs['Base Color'].default_value=(.97,.985,.98,1);RL=.030
lathe([(.0001,.0098)]+[(RL*t,.0060+.0038*(1-t*t)) for t in np.linspace(.05,1,24)]+[(RL*t,.0060-.0030*(1-t*t)) for t in np.linspace(1,.05,24)]+[(.0001,.0030)],0,0,0,cam,128)
lathe([(RL-.0006,.0028),(RL+.0022,.0028),(RL+.0030,.0040),(RL+.0030,.0082),(RL+.0022,.0092),(RL-.0006,.0092),(RL-.0002,.0060),(RL-.0006,.0028)],0,0,0,pir,128)
o1=boru([(RL+.002,.0024),(RL+.010,.0024),(RL+.0102,.0040),(RL+.013,.0044),(RL+.016,.0040)],pir,40);o2=boru([(RL+.016,.0040),(RL+.020,.0052),(RL+.040,.0062),(RL+.062,.0056),(RL+.072,.0060),(RL+.076,.0042),(RL+.077,.0002)],S3,56)
for o in(o1,o2):o.location=(0,0,.0062)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],.142,-.150,.0006,-52)
# --- bakır talaşları: kıvrık incecik şeritler
tal=simple('talas',(.80,.36,.19),.26,1);V=[];F=[]
def talas(x,y,z,s=1.):
    n=R.randint(14,46);r=R.uniform(.0006,.0016)*s;ad=R.uniform(.0004,.0011);w=R.uniform(.00025,.00055);a0=R.uniform(0,6.28);yon=R.uniform(0,6.28);c,s_=math.cos(yon),math.sin(yon);rr=r;b0=len(V)
    for i in range(n):
        t=i*.42;q=rr*(1-.35*i/n);px,py,pz=ad*t/1.6,q*math.cos(a0+t),q*(1+math.sin(a0+t))+.0002
        for k in(-1,1):X_=px+k*w;V.append((x+X_*c-py*s_,y+X_*s_+py*c,z+pz))
        if i:j=b0+2*i;F.append((j-2,j-1,j+1,j))
for i in range(135):
    if i<62:
        q=dun(R.gauss(.066,.016),R.gauss(-.070,.016));talas(*q,.0072)
    elif i<115:talas(R.gauss(.092,.018)+.01,R.gauss(-.216,.016),.0008)
    else:
        x,y=R.uniform(.075,.23),R.uniform(-.255,.05);talas(x,y,.0008,.8)
gen('talas',V,F,tal)
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k60f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.06')),f=10)
