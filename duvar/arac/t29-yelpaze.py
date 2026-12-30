from masa import *
from mathutils import Matrix
random.seed(429)
src=open('t21-kamuflaj.py').read();i=src.index('def boyakase');j=src.index('M=[boyakase');exec(src[i:j]);i=src.index('# yassı uçlu');j=src.index('firca(-.130');exec(src[i:j])
src=open('t20-bere.py').read();exec(src[src.index('def yun'):src.index('PA=yun')])
duvar('beige_wall_001',1.3,(.2,.3),.80,1.0,.5,kab=.08)
PW=.292;PH=PW*3400/2500;e=kagit('k29',-.112,.122,PW,PH,1.6,.0010,(.0,.006,.0,.0),.0003)
# --- yelpaze
SC=.86;R1=.250*SC;R0=.104*SC;AC=math.radians(150);NB=24;NP=NB*2;PX,PY,PR=.044,-.268,3.
UW=.56;UH=2035/4000*.56
bas=set(sc.objects)
def yaprak(m,dz=0,rs=(R0,R1),amp=.0040,sub=6):
    nr=60;na=NP*sub;V=[];uv=[];r=np.random.default_rng(2);jit=r.normal(0,.10,NP+2)
    for a in range(na+1):
        u=a/na;t=u*NP;tri=abs((t%2)-1);an=math.pi/2+AC*(.5-u)+(.0018*math.sin(t*1.7));z_=amp*tri*(1+jit[int(t)]*.5)
        for q in range(nr+1):
            ra=rs[0]+(rs[1]-rs[0])*q/nr;zz=.0042+dz+z_*(ra/R1)*1.15+.0010*math.sin(u*9+1)*q/nr
            x,y=ra*math.cos(an),ra*math.sin(an);V.append((x,y,zz));uv.append((.5+x/SC/UW,(.012+y/SC)/UH))
    F=[(a*(nr+1)+q,a*(nr+1)+q+1,(a+1)*(nr+1)+q+1,(a+1)*(nr+1)+q) for a in range(na) for q in range(nr)]
    me=bpy.data.meshes.new('yel');me.from_pydata(V,[],F);ul=me.uv_layers.new();
    for l in me.loops:ul.data[l.index].uv=uv[l.vertex_index]
    me.materials.append(m);o=bpy.data.objects.new('yel',me);sc.collection.objects.link(o);return o
m,nt,b=mat('ipek');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('tex/k29y.png'));nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.52;b.inputs['Sheen Weight'].default_value=.12;b.inputs['Specular IOR Level'].default_value=.35;bumps(nt,b,[(t.outputs[0],.35,.0004),(noisen(nt,3200,2),.25,.0001)])
yaprak(m)
# altın kenar şeridi
al2=simple('altin',(.72,.49,.17),.38,1);yaprak(al2,.00025,(R1-.0022,R1+.0006));
def bambu(n,a,b_,rough=.35):
    m,nt,b=mat(n);co=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(14,420,420);t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1;t.inputs['Detail'].default_value=5;nt.links.new(co.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],t.inputs[0]);nt.links.new(mixc(nt,ramp(nt,t.outputs[0],.32,.7,0,1),a,b_),b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=.3;bumps(nt,b,[(t.outputs[0],.2,.0002)]);return m
bm=bambu('bam',(.40,.20,.075),(.60,.35,.15));kk=bambu('koyu',(.035,.012,.008),(.10,.035,.020),.25)
def cubuk(prof,h,m,an,z):
    # prof: (uzaklık, yarı genişlik)
    n=len(prof);V=[(x,s*w,zz) for zz in(0,h) for x,w in prof for s in(-1,1)];F=[]
    for i in range(n-1):
        a=2*i;F+=[(a,a+1,a+3,a+2),(2*n+a,2*n+a+2,2*n+a+3,2*n+a+1),(a,a+2,2*n+a+2,2*n+a),(a+1,2*n+a+1,2*n+a+3,a+3)]
    F+=[(0,2*n,2*n+1,1),(2*n-2,2*n-1,4*n-1,4*n-2)];o=obj('cub',V,F,m,smooth=False);o.modifiers.new('b','BEVEL').width=.0004;o.matrix_world=Matrix.Translation((0,0,z))@Matrix.Rotation(an,4,'Z');return o
P_=[(-.0110,.0020),(-.0085,.0046),(-.003,.0056),(.006,.0052),(.018,.0030),(.032,.0034),(.050,.0041),(R0*.80,.0042),(R0+.020,.0030)]
for k in range(1,NB):cubuk(P_,.0007,bm,math.pi/2+AC*(.5-k/NB),.0008+.0035*k/NB*.9)
G_=[(-.0120,.0022),(-.0090,.0052),(-.003,.0064),(.006,.0060),(.018,.0048),(.034,.0054),(.060,.0062),(R0,.0066),(R1*.8,.0070),(R1+.002,.0060),(R1+.005,.0036)]
cubuk(G_,.0022,kk,math.pi/2+AC/2,.0092);cubuk(G_,.0022,kk,math.pi/2-AC/2,.0115)
lathe([(0,.0020),(.0016,.0018),(.0028,.0010),(.0031,0)],0,0,.0138,al2,48);torus(0,0,.0138,.0034,.0005,al2)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],PX,PY,.0030,PR)
# --- püskül
KR=yun('kr',(168,14,24));KR.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.2
def egri(C,n=160):
    C=np.array(C,'f8');Q=[]
    for w in np.linspace(0,len(C)-1,n):
        i=int(min(w,len(C)-1.0001));f=w-i;p=[C[max(0,min(len(C)-1,i+k))] for k in(-1,0,1,2)];Q.append(.5*(2*p[1]+(p[2]-p[0])*f+(2*p[0]-5*p[1]+4*p[2]-p[3])*f*f+(3*p[1]-p[0]-3*p[2]+p[3])*f**3))
    return Q
buk(egri([(PX-.002,PY-.010,.0070),(PX-.020,PY-.022,.0016),(PX-.052,PY-.016,.0014),(PX-.080,PY-.030,.0014),(PX-.112,PY-.026,.0024),(PX-.126,PY-.020,.0050)]),.0011,KR)
buk(egri([(PX+.002,PY-.010,.0070),(PX-.016,PY-.030,.0014),(PX-.050,PY-.032,.0014),(PX-.082,PY-.018,.0034),(PX-.110,PY-.020,.0024),(PX-.126,PY-.018,.0050)]),.0011,KR)
hx,hy=PX-.126,PY-.019;d=np.array([-.93,.36]);nrm=np.array([-.36,-.93]);g=np.random.default_rng(5)
bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=.0068,location=(hx+d[0]*.004,hy+d[1]*.004,.0068));bpy.context.object.data.materials.append(KR)
for k in range(5):
    ax=.0098+k*.0011;pp=[]
    for a in np.linspace(0,2*math.pi,40):pp.append((hx+d[0]*ax+nrm[0]*.0050*math.cos(a),hy+d[1]*ax+nrm[1]*.0050*math.cos(a),.0056+.0050*math.sin(a)))
    ipt(np.array(pp),.0007,al2)
for k in range(230):
    a=g.uniform(0,2*math.pi);q=math.sqrt(g.uniform(0,1));o1=math.cos(a)*q;h1=math.sin(a)*q;L=.058+g.normal(0,.0016);pp=[]
    for u in np.linspace(0,1,14):
        w=.0046+.0085*u**.8+.0010*math.sin(u*9+k);s_=.004+L*u;y_=o1*w+.0012*math.sin(u*5+k*1.3)*u;z_=max(.0010+.0008*(k%4),(.0056+h1*.0046)*(1-u*.72)+.0010);pp.append((hx+d[0]*s_+nrm[0]*y_,hy+d[1]*s_+nrm[1]*y_,z_))
    ipt(np.array(pp),.00055,KR)
# --- boyalar, fırçalar, boş çıtalar
M1=boyakase(.110,.272,(176,16,24),1,r=.030);M2=boyakase(.186,.252,(214,186,40),2,r=.030);M3=boyakase(.244,.300,(226,200,176),3,r=.026)
firca(.196,.180,192,M1,(.02,.02,.022),W_=.010,L=.140,z=.0052);firca(.190,.140,186,M2,(.24,.07,.03),W_=.007,L=.150,z=.0050)
for x,y,r_,mm in((.150,.216,.0030,M1),(.158,.208,.0016,M1),(.226,.206,.0026,M2)):lathe([(0,r_*.35),(r_*.5,r_*.32),(r_*.85,r_*.18),(r_,.0001)],x,y,.0004,mm,40)
for x,y,r_ in((.100,.096,8),(.108,.074,3),(.100,.040,9)):
    o=cubuk([(q_[0]*1.0,q_[1]) for q_ in P_[:-1]]+[(R1*.62,.0030)],.0009,bm,0,0);bpy.context.view_layer.update();yerles([o],x,y,.0006,r_)
area((-.95,.70,.55),(0,0,0),.40,.6,23,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.5,(1,.97,.93),False);isik('photo_studio_loft_hall',.45,1.0)
cek2(e,'k29f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
