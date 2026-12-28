from atolye import *
random.seed(139)
for o in [o for o in sc.objects if o.name.split('.')[0]=='box']:bpy.data.objects.remove(o)
HW='hoolywood-nakisli-oversize-sweatshirt';LJ='deri-ceket';HJ='heaven-jj-oversize-parcali-sweatshirt';KB='kislik-kumas-oversize-premium-basic-fermuarli-sweatshirt';SH='premium-nakisli-shadow-oversize-zipp-hoodie';NM='acid-wash-nmtnakisli-oversize-zipp-hoodie';ES='essence-baskili-serit-detayli-oversize-double-zip-hoodie';AB='a-baskili-oversize-premium-sweatshirt';BE='bere';EA='kislik-star-nakisli-ayarlanabilir-paca-baggy-esofman-alti'
decocard('k0',HW,0,900,1220,'Hollywood Nakışlı',1);decocard('k1',LJ,6,900,1220,'Deri Ceket',2,(.04,.02,.96,.98));decocard('k2',SH,8,900,1220,'Shadow Zipp',3,(.03,.02,.97,1));decocard('k3',AB,8,900,1220,'A Baskılı',4,(.03,.02,.97,1))
ticket('t0',HJ,8,'Heaven JJ','A','07',(.08,.05,.92,1),seed=1);ticket('t1',KB,6,'Basic Fermuarlı','B','12',(.08,.05,.92,1),(226,186,176),(70,8,20),seed=2);ticket('t2',EA,8,'Star Eşofman','C','03',None,(232,204,140),(72,10,22),seed=3);ticket('t3',NM,0,'Acid Wash NMT','D','21',(.08,.05,.92,1),(238,224,196),(84,12,24),seed=4);ticket('t4',ES,8,'Essence Zip','E','09',None,(226,186,176),(70,8,20),seed=5)
stitched('ad','bordo','InstrumentSerif_400Regular_Italic.ttf',980,2200,1000,2500)
def H(x,y):
    v=noise.noise(Vector((x*1.3,y*1.1,3)));u=x*.86+y*.42+.10*v;r1=noise.noise(Vector((u*5.5,y*.7,1)));r2=noise.noise(Vector((u*9.5+4,y*.9-x*.5,7)))
    e=min(1,max(0,(abs(x)-.38)/.35))+min(1,max(0,(-y-.42)/.3))+min(1,max(0,(y-.55)/.2));a=.026+.050*min(1,e)
    return a*(1-abs(r1)*2.1)+a*.45*r2+.010*v
velvet(-1.1,1.1,-1.0,1.1,H)
gm=gildmat('ad',.4,.55,.36,.0022);nt=gm.node_tree;grid('ad',-.03,.415,.82,.373,math.radians(3),lambda u,t,px,py:H(-.03+px*.9986-py*.0523,.415+px*.0523+py*.9986)+.0012,gm,220,110)
def kc(n,x,y,w,rot):card3(n,x,y,w,w*1220/900,rot,H,gildmat(n,.42,.35,.30,.0006),bend=.003,th=.0012,extra=.007)
def tk(n,x,y,w,rot,ex=.0006):card3(n,x,y,w,w*600/1400,rot,H,bend=.010,th=.0005,extra=ex)
kc('k0',-.385,.065,.235,-6);kc('k1',-.125,.045,.235,3);kc('k2',.140,.065,.235,-3);kc('k3',.400,.045,.235,7)
tk('t0',-.305,-.225,.345,7);tk('t1',.085,-.215,.345,-5);tk('t2',-.225,-.405,.345,-6,.007);tk('t3',.175,-.390,.345,8,.004);tk('t4',.02,-.560,.345,-3,.016)
# inci kolye
PR,nt,b=mat('inci');b.inputs['Base Color'].default_value=(.86,.78,.68,1);b.inputs['Roughness'].default_value=.18;b.inputs['Coat Weight'].default_value=.6;b.inputs['Subsurface Weight'].default_value=.2;b.inputs['Subsurface Radius'].default_value=(.01,.006,.004)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=24,ring_count=14,location=(0,0,-9));sp=bpy.context.object;sp.data.materials.append(PR);sp.data.polygons.foreach_set('use_smooth',[True]*len(sp.data.polygons))
C=[(.60,.64),(.48,.55),(.42,.42),(.50,.31),(.62,.24),(.66,.05),(.62,-.13),(.50,-.17),(.41,-.25),(.475,-.36),(.42,-.47),(.29,-.55),(.34,-.67),(.52,-.74)];Q=[]
for i in range(len(C)-1):
    p0,p1,p2,p3=[Vector(C[min(max(j,0),len(C)-1)]) for j in(i-1,i,i+1,i+2)]
    for k in range(60):t=k/60;Q.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
ac=0;rad=.0085;last=Q[0]
dg=bpy.context.evaluated_depsgraph_get();bpy.context.view_layer.update();dg.update()
def top(x,y):
    h=sc.ray_cast(dg,Vector((x,y,.5)),Vector((0,0,-1)));return h[1].z if h[0] else H(x,y)
Z=[]
for p in Q:
    if (p-last).length>=rad*2.06 or p is Q[0]:Z.append((p.x,p.y,top(p.x,p.y)));last=p
zs=[max(z[2] for z in Z[max(0,i-1):i+2]) for i in range(len(Z))]
for (x,y,_),z in zip(Z,zs):o=bpy.data.objects.new('i',sp.data);r_=rad*R(.96,1.03);o.scale=(r_,)*3;o.location=(x,y,z+rad*.93);o.rotation_euler=(R(0,6),R(0,6),0);sc.collection.objects.link(o)
# altın kordon
GD,nt,b=mat('kordon');b.inputs['Metallic'].default_value=.6;b.inputs['Base Color'].default_value=(.62,.36,.10,1);b.inputs['Roughness'].default_value=.42;w=nt.nodes.new('ShaderNodeTexNoise');bumps(nt,b,[(noisen(nt,700,2),.6,.0008)])
K=[Vector((-.575+.05*math.sin(t*7),.75-t*1.55)) for t in np.linspace(-.35,1,350)]
for s in range(3):
    P=[]
    for i,p in enumerate(K):a=(i-90)*.62+s*2.094;P.append((p.x+.0062*math.cos(a),p.y,H(p.x,p.y)+.011+.0062*math.sin(a)))
    strand(P,.0062,GD)
# sıcak masa lambası, sol üstten alçak
area((-1.05,.95,.75),(-.02,-.02,0),.20,.20,30,(1,.66,.36));area((1.2,-.7,1.5),(0,-.1,0),.9,.9,5,(1,.80,.62),False)
world('hall.exr',.22,.6)
shoot((.10,-.38,1.40),(.0,-.028,.01),51,roll=-1.6,exp=.55,fstop=2.4,focus=1.42)
