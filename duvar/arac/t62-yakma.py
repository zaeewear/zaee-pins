from masa import *
import cv2
random.seed(462);R=random.Random(62);rng=np.random.default_rng(62)
duvar(os.environ.get('DV','concrete_wall_006'),1.3,(.3,.2),.5,float(os.environ.get('BR','.70')),.5,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k62',.0,.197,PW,PH,.8,.0010,(.0,.0,.006,.0),.0005)
def gen(n,V,F,m,uv=None):
    V=np.asarray(V,'f4');F=np.asarray(F,'i4');me=bpy.data.meshes.new(n);me.from_pydata(V.tolist(),[],F.tolist());me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(F));me.update()
    if uv is not None:u=me.uv_layers.new(name='UVMap');vi=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',vi);u.data.foreach_set('uv',np.asarray(uv,'f4')[vi].ravel())
    o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
def resim(n,c,h,g,r_=.55):
    m,nt,b=mat(n);u_=nt.nodes.new('ShaderNodeUVMap')
    def tx(f,cs):
        t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{os.getcwd()}/tex/{f}.png');t.image.colorspace_settings.name=cs;t.interpolation='Cubic';nt.links.new(u_.outputs[0],t.inputs[0]);return t.outputs[0]
    nt.links.new(tx(c,'sRGB'),b.inputs['Base Color']);b.inputs['Roughness'].default_value=r_;b.inputs['Specular IOR Level'].default_value=.3;bumps(nt,b,[(tx(h,'Non-Color'),.9,g),(noisen(nt,900,3),.12,.0002)]);return m
bas=set(sc.objects)
# --- kütük dilimi
MX=.1445;MY=MX*2380/3400;T_=.015;nt_=720;th=np.linspace(-np.pi,np.pi,nt_,endpoint=False);f=1+.016*np.sin(2*th+.7)+.014*np.sin(3*th+2)+.009*np.sin(5*th+1)+.004*np.sin(11*th)
# açı, eliptik koordinatta tanımlı
ex,ey=.137*np.cos(th)*f,.094*np.sin(th)*f
nr=90;t=np.linspace(0,1,nr)**.9;Xp=(t[:,None]*ex).ravel();Yp=(t[:,None]*ey).ravel();Z=T_+.0003*np.sin(Xp*31)*np.cos(Yp*40);I=np.arange(nr*nt_).reshape(nr,nt_);J=np.roll(I,-1,1);F=np.stack([I[:-1],I[1:],J[1:],J[:-1]],-1).reshape(-1,4)
odun=resim('odun','k62c','k62h',.0010);gen('dilim',np.c_[Xp,Yp,Z],F,odun,np.c_[Xp/MX/2+.5,Yp/MY/2+.5])
# kabuk: çatlaklı, kalın
ka,nt,b=mat('kabuk');v=noisen(nt,150,6,1,.35);nt.links.new(mixc(nt,ramp(nt,v,.35,.7,0,1),(.022,.014,.010),(.150,.098,.066)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;bumps(nt,b,[(noisen(nt,420,5),.8,.0010)])
def gur(n,s):a=cv2.GaussianBlur(np.tile(rng.normal(0,1,(n,nt_)).astype('f4'),(1,3)),(0,0),sigmaX=s,sigmaY=1.6)[:,nt_:2*nt_];return a/a.std()
pr=[(1.000,T_-.0002),(1.004,T_+.0002),(1.012,T_+.0001),(1.024,T_-.0004),(1.034,T_-.0018),(1.040,T_-.0045),(1.042,T_*.5),(1.040,.003),(1.034,.0004)];K=len(pr);g1,g2=gur(K,5),gur(K,1.6);V=[]
for k,(s,z) in enumerate(pr):
    w=0 if k==0 else min(1,k/3);d=(g1[k]*.0009+g2[k]*.0006)*w-.0016*w*np.clip(np.sin(th*46+3*np.sin(th*7))-.6,0,1)*2;nx,ny=np.cos(th),np.sin(th);V.append(np.c_[ex*s+nx*d,ey*s+ny*d+ (s-1)*ny*.04*0,np.full(nt_,z)+(g2[k]*.0003*w)])
V=np.concatenate(V);I=np.arange(K*nt_).reshape(K,nt_);J=np.roll(I,-1,1);gen('kabuk',V,np.stack([I[:-1],I[1:],J[1:],J[:-1]],-1).reshape(-1,4),ka)
bpy.context.view_layer.update();TX,TY,TR=-.078,-.056,1.4;yerles([o for o in sc.objects if o not in bas],TX,TY,.0006,TR)
# --- deneme çubuğu
bas=set(sc.objects);cu=resim('cubuk','k62d','k62e',.0007);LX,LY=.105,.020;o=gen('cubuk',[(-LX,-LY,.0051),(LX,-LY,.0051),(LX,LY,.0051),(-LX,LY,.0051)],[(0,1,2,3)],cu,[(0,0),(1,0),(1,1),(0,1)])
kn=simple('cubukk',(.46,.30,.16),.7);box(-LX,LX,-LY,LY,0,.00505,kn,.0002);yerles([o for o in sc.objects if o not in bas],-.076,-.212,.0006,-1.2)
# --- yakma kalemi (sapı mantar kılıflı, ucu tel)
bas=set(sc.objects);ce=simple('celik',(.62,.62,.64),.24,1);pir=simple('pirinc',(.76,.54,.22),.24,1);sy=simple('siyahp',(.012,.012,.013),.42)
ma,nt,b=mat('mantar');v=noisen(nt,300,6);nt.links.new(mixc(nt,ramp(nt,v,.42,.60,0,1),(.20,.105,.050),(.56,.37,.21)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.88;bumps(nt,b,[(v,.6,.0008)])
boru([(-.045,.0002),(-.0448,.0040),(-.043,.0048),(.0,.0052),(.002,.0052)],sy,64);boru([(.0015,.0052),(.0018,.0078),(.0030,.0086),(.030,.0088),(.038,.0084),(.045,.0074),(.0462,.0066),(.0464,.0040)],ma,72)
boru([(.0460,.0050),(.0466,.0052),(.0560,.0040),(.0600,.0037),(.0602,.0002)],sy,48)
for s in(-1,1):boru([(.0595,.0002),(.0596,.0013),(.0690,.0013),(.0692,.0002)],pir,24).location=(0,s*.0019,0);bpy.ops.mesh.primitive_cylinder_add(radius=.0008,depth=.0010,location=(.0665,s*.0019,.0014));bpy.context.object.data.materials.append(ce)
kor,nt,b=mat('kor');b.inputs['Base Color'].default_value=(.16,.07,.04,1);b.inputs['Roughness'].default_value=.4;b.inputs['Metallic'].default_value=.8;b.inputs['Emission Color'].default_value=(1,.16,.025,1);b.inputs['Emission Strength'].default_value=1.6
strand([(.0685,-.0019,0),(.0735,-.0018,0),(.0775,-.0010,0)],.00048,ce);strand([(.0685,.0019,0),(.0735,.0018,0),(.0775,.0010,0)],.00048,ce);strand([(.0773,-.0010,0),(.0790,-.0005,0),(.0797,0,0),(.0790,.0005,0),(.0773,.0010,0)],.00050,kor)
bpy.context.view_layer.update();kal=[o for o in sc.objects if o not in bas];AX,AY,AR=.156,-.052,146.;yerles(kal,AX,AY,.0094,AR)
a=math.radians(AR);sx,sy_=AX-.045*math.cos(a),AY-.045*math.sin(a);dx,dy=-math.cos(a),-math.sin(a)
strand([(sx-dx*.002,sy_-dy*.002,.0094),(sx+dx*.012,sy_+dy*.012,.0085),(sx+dx*.026+.002,sy_+dy*.024,.0050),(.226,-.108,.0026),(.236,-.140,.0024),(.226,-.172,.0024),(.232,-.205,.0024),(.262,-.225,.0024),(.33,-.232,.0024)],.0021,sy);
bo=[boru([(.0,.0002),(.0002,.0034),(.004,.0033),(.014,.0024),(.0142,.0002)],sy,32)];yerles(bo,sx-dx*.001,sy_-dy*.001,.0094,AR+180)
# --- pirinç yakma uçları
def torna(P,m,sg=56):
    # keskin kenarlı torna: her halka çift yazılır
    V=[];F=[];n=0
    for (x0,r0),(x1,r1) in zip(P[:-1],P[1:]):
        if abs(x0-x1)+abs(r0-r1)<1e-7:continue
        for x,r in((x0,r0),(x1,r1)):V+=[(x,r*math.cos(t),r*math.sin(t)) for t in np.arange(sg)*2*math.pi/sg]
        F+=[(n+k,n+(k+1)%sg,n+sg+(k+1)%sg,n+sg+k) for k in range(sg)];n+=2*sg
    return gen('torna',V,F,m)
def uc(x,y,rot,k):
    dis=[(.0004+i*.0004+d,.0018-.0003*(d>.0001)) for i in range(17) for d in(0,.0002)]
    P=[(0,0),(0,.0015),(.0004,.0018)]+dis+[(.0074,.0018),(.0074,.0034),(.0078,.0037),(.0104,.0037),(.0108,.0034),(.0108,.0024)]
    P+=[[(.0130,.0024),(.0235,.0002),(.0236,0)],[(.0130,.0024),(.0175,.0016),(.0205,.0030),(.0225,.0030),(.0245,.0004),(.0246,0)],[(.0225,.0024),(.0230,.0019),(.0230,0)],[(.0130,.0024),(.0165,.0015),(.0190,.0015),(.0190,.0038),(.0212,.0038),(.0216,.0034),(.0216,0)]][k]
    yerles([torna(P,pir)],x,y,.0043,rot)
for i,(x,y,r_) in enumerate(((.112,-.128,78),(.127,-.131,95),(.142,-.127,84),(.157,-.132,102),(.172,-.128,88))):uc(x,y,r_,i%4)
# --- kurşun kalem
bas=set(sc.objects);boy=simple('boya',(.030,.045,.075),.3,0,Coat_Weight=.7);ah=simple('ahsap',(.66,.47,.29),.7);gr=simple('grafit',(.05,.05,.055),.35)
boru([(0,.0002),(.0003,.0034),(.092,.0036),(.0921,.0036)],boy,6);boru([(.0920,.00355),(.1040,.0014)],ah,40);boru([(.1036,.00146),(.1041,.00142),(.1100,.0003),(.1102,.0001)],gr,24);boru([(-.0004,.0030),(-.0003,.0036),(.004,.00375),(.0045,.0036)],pir,40)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],.108,-.236,.0040,14)
# --- silgi + kırıntı
si=simple('silgi',(.62,.60,.56),.85);bas=set(sc.objects);box(-.014,.014,-.009,.009,0,.009,si,.0022);yerles([o for o in sc.objects if o not in bas],.134,-.186,.0006,-24)
for i in range(26):
    x,y=.134+R.gauss(.0,.026),-.186+R.gauss(-.004,.016);a=R.uniform(0,6.28);l=R.uniform(.0012,.0034);strand([(x,y,.0011),(x+l*.5*math.cos(a),y+l*.5*math.sin(a),.0012),(x+l*math.cos(a+.7),y+l*math.sin(a+.7),.0011)],R.uniform(.00022,.00042),gr if R.random()<.35 else si)
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k62f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.06')),f=10)
