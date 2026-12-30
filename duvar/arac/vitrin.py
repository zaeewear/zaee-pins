import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
R=random.Random(21);rng=np.random.default_rng(21);SL='heritage-patch-oversize-premium-tisort'
f=urun(SL,0);A=f
PH=1.62;PW=PH*f.width/f.height;px=-.62;pz=.80;yp=.05   # afiş camın hemen arkasında
x0,x1,z0,z1=-1.55,1.62,.62,2.62
# cephe
bo=simple('cephe',(.028,.045,.075),.28);kr=simple('pirinc',(.62,.42,.17),.28,1);ka_=simple('karanlik',(.02,.02,.02),.7)
tu=kaplama('tugla','brick_wall_001',1.75,(.1,.3),.5,.55,1.1,0);yuzey((-6,-.02,0),(x0-.22,-.02,0),(x0-.22,-.02,6),(-6,-.02,6),tu,4.23,6);yuzey((x1+.22,-.02,0),(6,-.02,0),(6,-.02,6),(x1+.22,-.02,6),tu,4.16,6);yuzey((x0-.22,-.02,3.35),(x1+.22,-.02,3.35),(x1+.22,-.02,6),(x0-.22,-.02,6),tu,3.6,2.65)
kutu(x0-.22,x1+.22,-.10,.1,.0,z0,bo,.006);kutu(x0-.22,x1+.22,-.14,.1,z0-.05,z0,bo,.01);kutu(x0-.22,x0,-.12,.1,z0,2.7,bo,.008);kutu(x1,x1+.22,-.12,.1,z0,2.7,bo,.008)
for a in np.linspace(x0-.12,x1+.12,5)[:-1]:
    w=(x1-x0+.24)/4;kutu(a+.05,a+w-.05,-.115,-.09,.12,z0-.13,bo,.008);kutu(a+.08,a+w-.08,-.125,-.11,.15,z0-.16,bo,.012)
kutu(x0-.28,x1+.28,-.17,.1,2.68,3.30,bo,.012);kutu(x0-.32,x1+.32,-.24,.1,3.28,3.36,bo,.015)
for q in((x0,x0+.045,z0,z1),(x1-.045,x1,z0,z1),(x0,x1,z1-.045,z1),(x0,x1,z0,z0+.045),(.62,.665,z0,z1)):kutu(q[0],q[1],-.045,.03,q[2],q[3],kr,.004)
# tabela: pirinç harfler, üstten lambalı
PL,o_r=logo_cizgi(SL);lw=1.35;lh=lw*o_r;hm=simple('harf',(.83,.56,.24),.3,1)
for P in PL:
    c=bpy.data.curves.new('h','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.016;c.bevel_depth=.002;q=c.splines.new('POLY');q.points.add(len(P)-1);[setattr(a,'co',(-lw/2+u*lw,lh/2-v*lw,0,1)) for a,(u,v) in zip(q.points,P)];q.use_cyclic_u=True;c.materials.append(hm);o=bpy.data.objects.new('h',c);o.location=(0,-.192,2.99);o.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(o)
for x in(-.95,0,.95):
    tel(egri([(x,-.2,3.33),(x,-.36,3.46),(x,-.56,3.44),(x,-.62,3.36)]),.012,kr);k=40;t=np.linspace(0,2*np.pi,k,endpoint=False);gen('sapka',np.r_[np.c_[x+.02*np.cos(t),-.62+.02*np.sin(t),np.full(k,3.37)],np.c_[x+.11*np.cos(t),-.62+.11*np.sin(t),np.full(k,3.28)]],[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],kr);alan((x,-.60,3.29),(x,-.15,2.92),.10,.10,9,(1,.80,.55))
# kaldırım + yol
ka=kaplama('kaldirim','concrete_floor_worn_001',2.4,(.2,.4),.5,.7,.9,.25,(1.7,.40,.52));yuzey((-6,-1.5,0),(6,-1.5,0),(6,0,0),(-6,0,0),ka,12,1.5)
bor=kaplama('bordur','concrete_floor_worn_001',1.,(.2,.4),.4,.55,1,.4);yuzey((-6,-1.66,-.2),(6,-1.66,-.2),(6,-1.66,.003),(-6,-1.66,.003),bor,12,.2);yuzey((-6,-1.66,.003),(6,-1.66,.003),(6,-1.5,.003),(-6,-1.5,.003),bor,12,.16)
asf=kaplama('asfalt','asphalt_02',2.0,(.3,.1),.5,.5,1.2,.5,(.9,.30,.44));yuzey((-7,-9,-.125),(7,-9,-.125),(7,-1.65,-.125),(-7,-1.65,-.125),asf,14,7.3)
for i in range(16):kutu(-6+i*.78-.004,-6+i*.78+.004,-1.5,0,-.01,.0008,ka_,0)
# içerisi: sıcak duvar, raflar, katlı ürünler, askı, sarkıt lambalar
iw=simple('icduvar',(.62,.42,.25),.7);yuzey((x0-1,3.2,0),(x1+1,3.2,0),(x1+1,3.2,3),(x0-1,3.2,3),iw,1,1)
for x in(x0-1,x1+1):yuzey((x,0.1,0),(x,3.2,0),(x,3.2,3),(x,.1,3),iw,1,1)
yuzey((x0-1,.1,2.95),(x1+1,.1,2.95),(x1+1,3.2,2.95),(x0-1,3.2,2.95),iw,1,1);yuzey((x0-1,.1,0),(x1+1,.1,0),(x1+1,3.2,0),(x0-1,3.2,0),simple('parke',(.22,.11,.05),.35),1,1)
ah=simple('raf',(.24,.12,.055),.4);yuzey((x0,.0,z0),(x1,.0,z0),(x1,.75,z0),(x0,.75,z0),ah,1,1)
pal=[(.55,.51,.44),(.05,.05,.055),(.30,.05,.04),(.07,.11,.22),(.50,.33,.10),(.10,.17,.12),(.30,.30,.31),(.66,.63,.57)];PM=[simple('t%d'%i,c,.85) for i,c in enumerate(pal)]
for z in(.75,1.2,1.65,2.1):
    kutu(x0-.8,x1+.8,2.75,3.19,z-.03,z,ah,0);x=x0-.7
    while x<x1+.6:
        for j in range(R.randint(2,5)):kutu(x+R.uniform(0,.01),x+.29+R.uniform(0,.01),2.80,3.12,z+j*.058,z+j*.058+.052,R.choice(PM),.020)
        x+=.37
tel([(.45,1.5,1.95),(2.4,1.5,1.95)],.014,kr);[tel([(x,1.5,0),(x,1.5,1.95)],.014,kr) for x in(.45,2.4)]
for i in range(24):  # askıdaki parçalar: omuzlu, dalgalı kumaş
    x=.55+i*.077;m=R.choice(PM);h=R.uniform(.66,.85);V=[];n=14;q=14
    for sy in(-1,1):
        for u in range(n):
            for v in range(q):a_=(u/(n-1)-.5);w=(v/(q-1))**2;V.append((x+sy*(.020+.012*w)*math.sqrt(max(0,1-(2*a_)**4))*math.sqrt(min(1,w*22))+.006*math.sin(a_*16+i)*w,1.5+a_*(.44+.08*w),1.86-(abs(a_)*2)**2.2*.075*(1-w*.6)-w*h))
    F=[(s*n*q+u*q+v,s*n*q+(u+1)*q+v,s*n*q+(u+1)*q+v+1,s*n*q+u*q+v+1) for s in(0,1) for u in range(n-1) for v in range(q-1)];gen('giysi',V,F,m);tel([(x,1.5,1.85),(x,1.5,1.955)],.003,kr)
am=isikli('ampul',(1,.62,.28),26)
for x,y in((-1.15,1.5),(-.15,1.9),(.95,1.0),(1.5,2.2)):
    tel([(x,y,2.95),(x,y,2.42)],.006,ka_);bpy.ops.mesh.primitive_uv_sphere_add(radius=.055,location=(x,y,2.36),segments=24,ring_count=12);bpy.context.object.data.materials.append(am)
alan((0,1.7,2.85),(0,1.7,0),2.6,1.8,120,(1,.72,.44))
# afişin arkası + bakır askı
kutu(px,px+PW,yp+.002,yp+.012,pz,pz+PH,simple('fon',(.8,.8,.8),.6),0);yuzey((px,yp,pz),(px+PW,yp,pz),(px+PW,yp,pz+PH),(px,yp,pz+PH),simple('af',(.75,.75,.75),.6),1,1)
for x in(px+.12,px+PW-.12):tel([(x,yp+.006,pz+PH),(x,yp+.006,z1)],.002,ka_)
kutu(px-.02,px+PW+.02,yp-.006,yp+.018,pz+PH-.004,pz+PH+.018,kr,.003)
# cam: saydam + yansıma
m=bpy.data.materials.new('cam');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o_=nt.nodes.new('ShaderNodeOutputMaterial');mx=nt.nodes.new('ShaderNodeMixShader');fr=nt.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.45;tr=nt.nodes.new('ShaderNodeBsdfTransparent');gl=nt.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.02;nt.links.new(fr.outputs[0],mx.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(gl.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],o_.inputs[0]);yuzey((x0,0,z0),(x1,0,z0),(x1,0,z1),(x0,0,z1),m,1,1)
su=bpy.data.materials.new('su');su.use_nodes=True;nt=su.node_tree;nt.nodes.clear();o_=nt.nodes.new('ShaderNodeOutputMaterial');g=nt.nodes.new('ShaderNodeBsdfGlass');g.inputs['IOR'].default_value=1.33;g.inputs['Roughness'].default_value=0;nt.links.new(g.outputs[0],o_.inputs[0])
# damlalar: camda serpilmiş, alta doğru büyüyen; bir de süzülen izler
V=[];F=[];ks,kr_=12,4
def damla(x,z,r,uz=1.,yb=-.0005):
    b_=len(V)
    for j in range(kr_):
        a_=j/kr_*math.pi/2
        for i in range(ks):
            t=i/ks*2*math.pi;s=math.sin(t);V.append((x+r*math.cos(a_)*math.cos(t)*(1-.18*max(s,0)*(uz-1)),yb-r*.55*math.sin(a_),z+r*math.cos(a_)*s*(uz if s>0 else 1)))
    V.append((x,yb-r*.55,z))
    for j in range(kr_-1):
        for i in range(ks):F.append((b_+j*ks+i,b_+j*ks+(i+1)%ks,b_+(j+1)*ks+(i+1)%ks,b_+(j+1)*ks+i))
    for i in range(ks):F.append((b_+(kr_-1)*ks+i,b_+(kr_-1)*ks+(i+1)%ks,b_+kr_*ks))
for i in range(5200):damla(R.uniform(x0+.05,x1-.05),R.uniform(z0+.05,z1-.05),.0012+.0062*R.random()**4,R.uniform(1,1.5))
for i in range(46):
    x=R.uniform(x0+.06,x1-.06);z=R.uniform(z0+.1,z1-.4);L_=R.uniform(.15,.7);damla(x,z,R.uniform(.006,.0095),1.9);zz=z+.02
    while zz<min(z+L_,z1-.05):x+=R.uniform(-.0015,.0015);damla(x,zz,R.uniform(.0012,.0035),R.uniform(1.2,3));zz+=R.uniform(.008,.03)
for i in range(1500):damla(R.uniform(x0-.2,x1+.2),R.uniform(.02,z0-.05),.001+.004*R.random()**3,1.3,-.103)
gen('damlalar',V,F,su)
# yağan yağmur çizgileri
ym=isikli('yagmur',(.75,.82,1),.30);Y=[];Fy=[]
for i in range(620):
    x,y,z=R.uniform(-3,3),R.uniform(-3.6,-.35),R.uniform(0,3.8);l=R.uniform(.05,.12);w=.00045;b_=len(Y);Y+=[(x-w,y,z),(x+w,y,z),(x+w-.012,y,z+l),(x-w-.012,y,z+l)];Fy.append((b_,b_+1,b_+2,b_+3))
gen('yagmur',Y,Fy,ym,None,False)
# açık sarı şemsiye, kaldırımda yan yatmış
from mathutils import Matrix
Mx=Matrix.Translation((1.02,-.62,.40))@Matrix.Rotation(math.radians(-62),4,'X')@Matrix.Rotation(math.radians(14),4,'Y')
n8,sg,rn=8,10,14;V2=[];
for j in range(rn+1):
    u=j/rn;a_=u*1.18
    for i in range(n8*sg):
        t=i/(n8*sg)*2*math.pi;ph=(i%sg)/sg;ch=math.cos(math.pi/n8)/math.cos((ph-.5)*2*math.pi/n8);rr=.50*math.sin(a_)*ch*(1-.05*u*u*math.sin(ph*math.pi));V2.append((rr*math.cos(t),rr*math.sin(t),.42*(math.cos(a_)-math.cos(1.18))+.018*u*math.sin(ph*math.pi)))
N=n8*sg;sm=simple('semsiye',(.80,.44,.02),.42);sm.use_backface_culling=False;o=gen('sem',V2,[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(rn) for i in range(N)],sm);o.matrix_world=Mx
o=tel([(0,0,-.42),(0,0,.32)],.006,kr);o.matrix_world=Mx
for i in range(n8):
    t=i/n8*2*math.pi;o=tel([(0.46*math.sin(a_)/.924*math.cos(t),.46*math.sin(a_)/.924*math.sin(t),.42*(math.cos(a_)-math.cos(1.18))-.004) for a_ in np.linspace(0.02,1.18,12)],.0025,kr);o.matrix_world=Mx
o=tel(egri([(0,0,-.40),(0,0,-.46),(.03,0,-.50),(.06,0,-.47),(.06,0,-.44)]),.012,ah);o.matrix_world=Mx
# ışık: mavi akşam, uzaktan sokak lambası
dunya((.16,.24,.42),.22);alan((-5,-6,3.5),(-.5,-1,.5),1.2,1.2,150,(.45,.65,1)).visible_glossy=False;alan((4.5,-4.5,4.2),(1,-.5,.5),.3,.3,90,(1,.62,.32))
cek((1.25,-5.0,1.42),(.10,0,1.50),39,float(os.environ.get('EX','.5')),6.3,5.1)
D=oku();k=[(px,yp,pz+PH),(px+PW,yp,pz+PH),(px+PW,yp,pz),(px,yp,pz)];D,m=yapistir(D,k,A,OUT);yaz(D)
