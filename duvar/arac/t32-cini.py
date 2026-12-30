from masa import *
from mathutils import Matrix
random.seed(432)
src=open('t21-kamuflaj.py').read();i=src.index('def boyakase');j=src.index('M=[boyakase');exec(src[i:j]);i=src.index('# yassı uçlu');j=src.index('firca(-.130');exec(src[i:j])
duvar('wood_table_001',1.25,(.35,.15),.75,1.0,.4,kab=.08)
PW=.290;PH=PW*3500/2700;e=kagit('k32',-.108,.130,PW,PH,1.7,.0010,(.0,.007,.0,.0),.0005)
# --- sırlı tabak
RT=.126;TX,TY=.112,-.158
m,nt,b=mat('sir');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('tex/k32c.png'));nt.links.new(t.outputs[0],b.inputs['Base Color']);hx=nt.nodes.new('ShaderNodeTexImage');hx.image=bpy.data.images.load(os.path.abspath('tex/k32h.png'));hx.image.colorspace_settings.name='Non-Color'
nt.links.new(ramp(nt,hx.outputs[0],0,1,.52,.20),b.inputs['Roughness']);nt.links.new(ramp(nt,hx.outputs[0],0,1,.10,.85),b.inputs['Coat Weight']);b.inputs['Coat Roughness'].default_value=.05;bumps(nt,b,[(hx.outputs[0],.5,.0004),(noisen(nt,260,3),.10,.0004)])
P=[(0,.0060),(.30,.0060),(.56,.0062),(.66,.0072),(.74,.0104),(.80,.0136),(.88,.0158),(.95,.0176),(.985,.0186),(.997,.0184),(1.0,.0172),(.992,.0160),(.94,.0146),(.80,.0098),(.70,.0050),(.60,.0018),(.56,.0002)]
Q=[]
for (r0,z0),(r1,z1) in zip(P[:-1],P[1:]):
    for k in range(4):Q.append((r0+(r1-r0)*k/4,z0+(z1-z0)*k/4))
Q.append(P[-1]);S=256;V=[];uv=[]
for r,z in Q:
    for k in range(S):a=2*math.pi*k/S;V.append((r*RT*math.cos(a),r*RT*math.sin(a),z));uv.append((.5+.5*.985*r*math.cos(a),.5+.5*.985*r*math.sin(a)))
F=[(i*S+k,i*S+(k+1)%S,(i+1)*S+(k+1)%S,(i+1)*S+k) for i in range(len(Q)-1) for k in range(S)]
F=[f[::-1] for f in F];me=bpy.data.meshes.new('tab');me.from_pydata(V,[],F);ul=me.uv_layers.new()
for l in me.loops:ul.data[l.index].uv=uv[l.vertex_index]
me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.materials.append(m);o=bpy.data.objects.new('tab',me);sc.collection.objects.link(o);o.modifiers.new('s','SUBSURF').render_levels=1;yerles([o],TX,TY,.0004,6)
# --- küçük karolar
def karo(x,y,rot,u0,v0,s,w=.062):
    n=24;H=.0062;V=[];uv=[]
    for i in range(n+1):
        for j in range(n+1):
            a,c=i/n,j/n;d=min(a,1-a,c,1-c);V.append(((a-.5)*w,(c-.5)*w,H-.0010*max(0,1-d/.045)**2));uv.append((u0+s*a,v0+s*c))
    F=[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)];me=bpy.data.meshes.new('kr');me.from_pydata(V,[],F);ul=me.uv_layers.new()
    for l in me.loops:ul.data[l.index].uv=uv[l.vertex_index]
    me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.materials.append(m);o=bpy.data.objects.new('kr',me);sc.collection.objects.link(o);bis=simple('bis%f'%x,(.70,.58,.45),.85);q=box(-w/2,w/2,-w/2,w/2,0,H-.0009,bis,.0006);bpy.context.view_layer.update();yerles([o,q],x,y,.0004,rot)
karo(-.222,-.140,8,.24,.52,.24);karo(-.150,-.146,-7,.38,.70,.24)
# --- sır kâseleri ve fırçalar
M=[boyakase(x,y,c,i+1,r=.027) for i,((x,y),c) in enumerate(zip([(.100,.282),(.170,.292),(.240,.278),(.134,.222)],[(16,26,84),(140,24,22),(84,10,28),(214,118,48)]))]
firca(.198,.176,190,M[0],(.02,.02,.022),W_=.0075,L=.145,z=.0050);firca(.170,.130,184,M[1],(.24,.07,.03),W_=.0055,L=.150,z=.0048);firca(-.100,-.252,168,M[1],(.10,.05,.02),W_=.0045,L=.140,z=.0046) if 0 else None
for x,y,r_,mm in((.186,.232,.0028,M[0]),(.196,.224,.0014,M[0]),(.090,.240,.0018,M[3])):lathe([(0,r_*.35),(r_*.5,r_*.32),(r_*.85,r_*.18),(r_,.0001)],x,y,.0004,mm,40)
# palet niyetine kırık beyaz karo: boya denemeleri
bz,nt,b=mat('bz');b.inputs['Base Color'].default_value=(.84,.82,.76,1);b.inputs['Roughness'].default_value=.22;b.inputs['Coat Weight'].default_value=.5
bas=set(sc.objects);box(-.058,.058,-.040,.040,0,.0062,bz,.0010)
for k,mm in enumerate((M[0],M[1],M[2],M[3])):
    n=18;L=.046;w=.0046;V=[];xx=-.038+k*.025;g=random.Random(k)
    for i in range(n+1):
        u=i/n;ww=w*(1-.35*u)*min(1,(1-u)*9+.1)*min(1,u*8+.3)
        for q in(-1,-.5,0,.5,1):V.append((xx+q*ww+.0016*math.sin(u*3+k),-.023+L*u+g.uniform(-.0006,.0006)*(u>.8),.0062+.00055*(1-q*q)*(1.15-u*.7)+.00006))
    obj('sur',V,[(i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j) for i in range(n) for j in range(4)],mm,smooth=True)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],-.192,-.246,.0004,-5)
kursun(-.070,-.292,-160,z=0) if 0 else None
area((-.95,.70,.55),(0,0,0),.40,.6,23,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.5,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k32f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
