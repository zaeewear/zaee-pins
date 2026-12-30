from masa import *
random.seed(454);R=random.Random(54);rng=np.random.default_rng(54)
duvar('oak_veneer_01',1.2,(.3,.1),.55,.92,.5,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k54',-.004,.197,PW,PH,1.3,.0010,(.0,.0,.006,.0),.0005)
CX,CY=-.066,-.078
al_=simple('altin',(.83,.50,.13),.17,1);ak=simple('altinkoyu',(.62,.35,.09),.30,1);gu=simple('celik',(.62,.62,.64),.24,1)
# --- hoodie kumaşı renginde keçe altlık
ke,nt,b=mat('kece');nt.links.new(mixc(nt,noisen(nt,600,4),(.045,.045,.047),(.085,.084,.084)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.2;bumps(nt,b,[(noisen(nt,1700,3),.7,.0005),(noisen(nt,160,3),.25,.0010)])
o=box(-.128,.128,-.128,.128,0,.0034,ke,.0010);yerles([o],CX,CY,.0006,-2.2)
Z=.0040
# --- emaye göz tablası
def resim(n,ro=.35,ka=.6):
    m,nt,b=mat(n);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{os.getcwd()}/tex/{n}.png');t.interpolation='Cubic';uv=nt.nodes.new('ShaderNodeUVMap');nt.links.new(uv.outputs[0],t.inputs[0]);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=ro;b.inputs['Coat Weight'].default_value=ka;b.inputs['Coat Roughness'].default_value=.05;return m
def tabla(m,x,y,z,r,kub=0,n=128,k=24):
    V=[(x,y,z+kub)];U=[(.5,.5)];F=[]
    for i in range(1,k+1):
        q=i/k
        for j in range(n):a=2*math.pi*j/n;V.append((x+r*q*math.cos(a),y+r*q*math.sin(a),z+kub*(1-q*q)));U.append((.5+.5*q*math.cos(a),.5+.5*q*math.sin(a)))
    F=[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+(i-1)*n+j,1+i*n+j,1+i*n+(j+1)%n,1+(i-1)*n+(j+1)%n) for i in range(1,k) for j in range(n)]
    me=bpy.data.meshes.new('tabla');me.from_pydata(V,[],F);uv=me.uv_layers.new(name='UVMap')
    for l in me.loops:uv.data[l.index].uv=U[l.vertex_index]
    me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(F));o=bpy.data.objects.new('tabla',me);sc.collection.objects.link(o);return o
RD=.0735;GM=resim('k54g',.45,.12);IM=resim('k54i',.5,.0)
lathe([(RD+.0012,0),(RD+.0012,.0052),(RD-.0006,.0056),(RD-.001,.0050)],CX,CY,Z,ak,160);tabla(GM,CX,CY,Z+.0046,RD,.0016)
# --- cam kubbe
def cammat():
    m=bpy.data.materials.new('camgoz');m.use_nodes=True;nt=m.node_tree;N=nt.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');g=N.new('ShaderNodeBsdfGlass');g.inputs['IOR'].default_value=1.27;g.inputs['Roughness'].default_value=.0;t=N.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(.96,.97,.97,1);l=N.new('ShaderNodeLightPath');x=N.new('ShaderNodeMixShader');mx=N.new('ShaderNodeMath');mx.operation='MAXIMUM';nt.links.new(l.outputs['Is Shadow Ray'],mx.inputs[0]);nt.links.new(l.outputs['Is Diffuse Ray'],mx.inputs[1]);nt.links.new(mx.outputs[0],x.inputs[0]);nt.links.new(g.outputs[0],x.inputs[1]);nt.links.new(t.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0]);return m
CM=cammat()
def kubbe(x,y,z,r,h):
    P=[(.00002,0),(r*.98,0),(r,.0005)]+[(r*math.cos(t),.0005+h*math.sin(t)) for t in np.linspace(.04,1.56,40)]+[(.00002,.0005+h)];return lathe(P,x,y,z,CM,160)
IX,IY=CX+68/700*RD,CY-6/700*RD;IR=284/700*RD;ZI=Z+.0066
tabla(IM,IX,IY,ZI,IR*1.0);kubbe(IX,IY,ZI+.0003,IR,.0125)
def halka(P,n):
    P=np.array(P);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];s=np.linspace(0,d[-1],n);return np.c_[[np.interp(s,d,P[:,i]) for i in range(3)]].T,d[-1]
def burgu(P,m,r,a,adim,kat=2,f0=0):
    _,L=halka(P,10);n=int(L/adim*14);Q,_=halka(P,n);T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-12;N=np.cross(T,[0,0,1.]);N/=np.linalg.norm(N,axis=1)[:,None]+1e-12;B=np.cross(N,T);tr=round(L/adim);th=np.linspace(0,2*math.pi*tr,n)
    for k in range(kat):
        f=th+2*math.pi*k/kat+f0;strand([tuple(v) for v in Q+a*(N*np.cos(f)[:,None]+B*np.sin(f)[:,None])],r,m)
    return Q,T,N,B
cem=lambda x,y,z,r,n=400:[(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n),z) for i in range(n+1)]
burgu(cem(IX,IY,ZI+.0011,IR+.0006),al_,.00052,.00052,.0030);burgu(cem(CX,CY,Z+.0060,RD+.0004),al_,.00100,.00098,.0058);burgu(cem(CX,CY,Z+.0058,RD*.922),al_,.00062,.00060,.0036)
# --- altın dikenli tel çelenk
n=720;P=[]
for i in range(n+1):
    a=2*math.pi*i/n;r=.0965+.0050*math.sin(3*a+.6)+.0034*math.sin(5*a+2);P.append((CX+r*math.cos(a)*.99,CY+r*math.sin(a)*1.04,Z+.0030+.0014*(1+math.sin(4*a+1))))
Q,T,N,B=burgu(P,al_,.00125,.00170,.0270)
nb=11
for k in range(nb):
    i=int((k+.5+R.uniform(-.13,.13))/nb*len(Q));c,t,nn,bb=Q[i],T[i],N[i],B[i];tur=3.3;u=np.linspace(0,1,90);th=2*math.pi*tur*u+R.uniform(0,6);ro=.0036;w=c+t*((u-.5)*.0105)[:,None]+ro*(nn*np.cos(th)[:,None]+bb*np.sin(th)[:,None]);w[:,2]=np.maximum(w[:,2],Z+.0009)
    for s,uc in((1,w[-1]),(-1,w[0])):
        a=R.uniform(-.5,.5);y=(nn*(1 if (k+(s>0))%2 else -1)*math.cos(a)+t*s*(.35+.5*abs(math.sin(a))));y/=np.linalg.norm(y);L=R.uniform(.013,.018);pt=[uc+y*L*v+np.array([0,0,.0035*v]) for v in np.linspace(0,1,10)][1:]
        for p in pt:p[2]=max(p[2],Z+.0009)
        g=(list(w) if s==1 else [])+pt if s==1 else [w[0]]+pt
        cu=bpy.data.curves.new('diken','CURVE');cu.dimensions='3D';cu.bevel_depth=.00105;cu.bevel_resolution=4;sp=cu.splines.new('POLY');sp.points.add(len(g)-1)
        for j,(q,p) in enumerate(zip(sp.points,g)):q.co=(*p,1);kl=len(g)-1-j;q.radius=1 if kl>7 else max(.03,kl/8)
        cu.materials.append(al_);sc.collection.objects.link(bpy.data.objects.new('diken',cu))
# --- sağda: yedek cam gözler ahşap tepside
ah,nt,b=mat('tepsi');cr=noisen(nt,40,8,1.0,11);nt.links.new(mixc(nt,cr,(.075,.034,.016),(.17,.085,.042)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42;b.inputs['Coat Weight'].default_value=.2
bas=set(sc.objects);W_,H_=.036,.055;box(-W_,W_,-H_,H_,0,.0022,ah,.0004)
for s in(-1,1):box(s*(W_+.002)-.002,s*(W_+.002)+.002,-H_-.004,H_+.004,0,.0115,ah,.0008);box(-W_,W_,s*(H_+.002)-.002,s*(H_+.002)+.002,0,.0115,ah,.0008)
kd=simple('kadife',(.012,.012,.014),.95);box(-W_+.0006,W_-.0006,-H_+.0006,H_-.0006,.002,.0036,kd,.0004)
def goz(x,y,z,r,rot):
    o=lathe([(.0001,0),(r*.96,0),(r,.0012),(r*1.0,.0022)],0,0,0,simple('beyazcam',(.80,.77,.70),.15),96);t=tabla(IM,0,0,.0024,r*.97);k=kubbe(0,0,.0025,r*.985,r*.46);yerles([o,t,k],x,y,z,rot)
for i,(x,y,r) in enumerate(((-.0175,.036,.0150),(.0175,.037,.0150),(-.0170,.000,.0150),(.0175,.001,.0150),(-.0165,-.0355,.0150))):goz(x,y,.0036,r,R.uniform(-25,25))
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],.168,.016,.0006,-3)
goz(.128,-.076,.0006,.0150,20)
# --- altın tel kangalı ve yan keski
def kangal(x,y,ro,m,n,r):
    P=[]
    for i in range(n*70):
        a=i/70*2*math.pi;q=ro+.0022*math.sin(a*.137+x*90)+.0012*math.sin(a*.41);P.append((x+q*math.cos(a),y+q*math.sin(a)*(1+.02*math.sin(a*.09)),.0016+.0034*(.5+.5*math.sin(a*.21+1))))
    q=P[-1]
    for i in range(30):P.append((q[0]-.0002*i,q[1]-.0012*i,max(.0014,q[2]-.0001*i)))
    strand(P,r,m)
kangal(.196,-.098,.024,al_,9,.00085)
sp=simple('sapkirmizi',(.012,.030,.055),.35)
def pense(x,y,rot):
    bas=set(sc.objects)
    for s in(-1,1):
        V=[(.000,s*.0002),(.000,s*.0062),(.010,s*.0085),(.020,s*.0080),(.045,s*.0030),(.047,s*.0008),(.046,s*.0002)];n=len(V);q=[(a,b_,z) for z in(.002,.0085) for a,b_ in V];F=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)];o=obj('cene',q,F,gu,smooth=False);m=o.modifiers.new('b','BEVEL');m.width=.0012;m.segments=4
        strand([(.004,s*.004,.0052),(-.008,-s*.0045,.0052),(-.022,-s*.0105,.0052)],.0034,gu);strand([(-.018,-s*.0092,.0055),(-.034,-s*.0150,.0055),(-.060,-s*.0195,.0055),(-.088,-s*.0165,.0055),(-.104,-s*.0110,.0055)],.0050,sp)
    lathe([(.0002,.0100),(.0050,.0098),(.0062,.0088),(.0064,.002),(.0062,.001)],-.003,0,0,gu,48)
    bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],x,y,.0004,rot)
pense(.128,-.170,196)
for x,y in((.090,-.142),(.103,-.128),(.226,-.150)):strand([(x,y,.0014),(x+.006,y+.002,.0014),(x+.011,y+.0005,.0014)],.00085,al_)
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k54f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
