import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from mathutils import Matrix
R=random.Random(4);SL='dragoon-oversize-zipp-hoodie'
cel=simple('celik',(.45,.45,.46),.25,1);sy=simple('siyah',(.014,.014,.015),.45);kir=simple('deri',(.30,.010,.012),.28);bey=simple('beyaz',(.72,.69,.63),.5);bor=simple('bordo',(.16,.008,.014),.5)
for m in(kir,sy):
    nt=m.node_tree;b=nt.nodes['Principled BSDF'];bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.10;bu.inputs['Distance'].default_value=.002;nt.links.new(noise(nt,170,4),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
# --- salon: tuğla duvar, beton zemin (ring platformu 1 m yukarıda, z=0 minder)
dv=kaplama('duvar','brick_wall_001',2.6,(.1,.2),.55,.55,1.3,0);yuzey((-9,3.4,-1),(9,3.4,-1),(9,3.4,8),(-9,3.4,8),dv,18,9)
zm=kaplama('zemin','concrete_floor_worn_001',3,(.3,.1),.3,.5,.7,.1);yuzey((-9,-9,-1),(9,-9,-1),(9,3.4,-1),(-9,3.4,-1),zm,18,12.4)
# --- minder: 45° dönük kare
mn=kaplama('minder','rough_linen',.7,(0,0),.25,1.25,.5,.1);Q=6.2;A_=.42*math.sqrt(2);q=lambda s:[(0,s,0),(-Q,s-Q,0),(0,s-2*Q,0),(Q,s-Q,0)]
c=q(A_);gen('minder',[*c],[(0,1,2,3)],mn,[(p[0],p[1]) for p in c],False)
for a,b_ in((c[0],c[1]),(c[0],c[3])):gen('etek',[a,b_,(b_[0],b_[1],-1),(a[0],a[1],-1)],[(0,1,2,3)],bor,None,False);tel([(a[0],a[1],-.01),(b_[0],b_[1],-.01)],.022,bor)
# mindere baskı logo
PL,o_=logo_cizgi(SL);mb=simple('mbaski',(.045,.010,.012),.75);lw=2.3
for P in PL:
    c=bpy.data.curves.new('h','CURVE');c.dimensions='2D';c.fill_mode='BOTH';p=c.splines.new('POLY');p.points.add(len(P)-1);[setattr(a,'co',(-lw/2+u*lw,o_*lw/2-v*lw,0,1)) for a,(u,v) in zip(p.points,P)];p.use_cyclic_u=True;c.materials.append(mb);o=bpy.data.objects.new('h',c);o.location=(.10,-1.18,.0015);o.scale=(.50,.86,1);sc.collection.objects.link(o)
# --- köşe direği ve ipler
tel([(0,.12,-1),(0,.12,1.44)],.055,cel);tel([(0,.12,1.44),(0,.12,1.47)],.062,sy)
IP=[(.42,sy),(.74,bey),(1.06,bey),(1.36,kir)];
for z,M_ in IP:
    for s in(-1,1):
        d=Vector((s,-1,0)).normalized();a=Vector((0,.02,z));p=[a+d*(.22+t*7.5) for t in np.linspace(0,1,40)];tel([(v.x,v.y,v.z-.05*math.sin(math.pi*i/39)) for i,v in enumerate(p)],.021,M_)
        tel([tuple(a+d*.02),tuple(a+d*.26)],.011,cel);tel([tuple(a+d*.10),tuple(a+d*.19)],.019,cel)
        for t in(1.55,3.4):v=a+d*t;tel([(v.x,v.y,z-.022-.02),(v.x,v.y,z+.004)],.024,sy)
for s in(-1,1):
    d=Vector((s,-1,0)).normalized()
    for t in(1.55,3.4):v=Vector((0,.02,0))+d*t;tel([(v.x,v.y,.37),(v.x,v.y,1.37)],.006,bey)
# köşe yastığı: dolgun, dikişli
def yastik(cx,cy,z0,z1,w,d,M_):
    n,k=60,48;V=[]
    for i in range(n):
        u=i/(n-1);z=z0+u*(z1-z0);e=min(1,(math.sin(math.pi*u))*5)**.5 if 0<u<1 else 0
        for j in range(k):
            a=2*math.pi*j/k;ca,sa=math.cos(a),math.sin(a);r=(abs(ca)**4+abs(sa)**4)**-.25;V.append((cx+w/2*ca*r*(.90+.10*e),cy+d/2*sa*r*(.55+.45*e),z))
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k))[::-1],tuple(range((n-1)*k,n*k))];gen('ys',V,F,M_)
yastik(0,-.08,.32,1.46,.30,.17,kir)
for i,P in enumerate(PL):       # yastıkta dikey logo
    c=bpy.data.curves.new('h2','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.0006;p=c.splines.new('POLY');p.points.add(len(P)-1);w_=.62;[setattr(a,'co',(-w_/2+u*w_,o_*w_/2-v*w_,0,1)) for a,(u,v) in zip(p.points,P)];p.use_cyclic_u=True;c.materials.append(bey);o=bpy.data.objects.new('h2',c);o.matrix_world=Matrix.Translation((0,-.1665,.89))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(math.pi/2,4,'Z');sc.collection.objects.link(o)
# --- eldivenler: metaball gövde
def eldiven(loc,rz,ay,M_):
    mb_=bpy.data.metaballs.new('e');mb_.resolution=mb_.render_resolution=.012;mb_.threshold=.35
    for (x,y,z),r in(((0,0,0),.125),((0,-.02,-.075),.130),((0,-.035,-.14),.120),((0,.0,.085),.100),((ay*.085,-.045,-.045),.062),((ay*.088,-.055,-.095),.058)):e=mb_.elements.new();e.co=(x,y,z);e.radius=r
    o=bpy.data.objects.new('e',mb_);o.matrix_world=Matrix.Translation(loc)@Matrix.Rotation(math.radians(rz),4,'Z');sc.collection.objects.link(o);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));me.materials.clear();me.materials.append(M_);[setattr(p,'use_smooth',True) for p in me.polygons];n=bpy.data.objects.new('em',me);n.matrix_world=o.matrix_world.copy();sc.collection.objects.link(n);bpy.data.objects.remove(o)
    t=np.linspace(0,2*np.pi,48,endpoint=False);V=[];pr=((.058,.10),(.066,.115),(.068,.19),(.064,.20),(.056,.20),(.054,.12))
    for r,z in pr:V+=[(r*math.cos(a),r*.86*math.sin(a),z) for a in t]
    k=48;g=gen('ms',V,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(5) for i in range(k)],bey);g.matrix_world=n.matrix_world.copy();return n
z0=1.36;d=Vector((1,-1,0)).normalized();v=Vector((0,.02,0))+d*.78
for off,h,rz,ay in((-.10,.98,28,-1),(.11,.90,64,1)):
    p=v+d*off+Vector((.0,-.05,0));eldiven((p.x,p.y,h),rz,ay,kir);w=v+d*(off*.35);tel(egri([(p.x,p.y,h+.19),(p.x-.01,p.y,h+.28),(w.x,w.y-.026,z0-.02),(w.x,w.y,z0+.027),(w.x,w.y+.026,z0-.03)]),.0045,bey)
# --- köşe taburesi + kova
sx,sy_=-1.02,-1.42
t=np.linspace(0,2*np.pi,56,endpoint=False);gen('ot',[(sx+r*math.cos(a),sy_+r*math.sin(a),z) for r,z in((.001,.52),(.15,.525),(.175,.51),(.18,.485),(.172,.46),(.001,.455)) for a in t],[(j*56+i,j*56+(i+1)%56,(j+1)*56+(i+1)%56,(j+1)*56+i) for j in range(5) for i in range(56)],kir);tel([(sx+.178*math.cos(a),sy_+.178*math.sin(a),.462) for a in t],.008,cel,True)
for a in(.4,1.97,3.54,5.11):tel([(sx+.12*math.cos(a),sy_+.12*math.sin(a),.46),(sx+.20*math.cos(a),sy_+.20*math.sin(a),.012)],.011,cel);tel([(sx+.20*math.cos(a),sy_+.20*math.sin(a),0),(sx+.205*math.cos(a),sy_+.205*math.sin(a),.03)],.016,sy)
tel([(sx+.168*math.cos(a),sy_+.168*math.sin(a),.20) for a in t],.008,cel,True)
hv=kaplama('havlu','rough_linen',.35,(0,0),.1,1.7,1,.3);n=30;V=[];uv=[]
for i in range(n):
    u=i/(n-1)
    for j in range(16):
        w=(j/15-.5)*.20;a=(u-.42)*.62;y=sy_-.0+a if abs(a)<.17 else sy_+math.copysign(.186,a);z=.532 if abs(a)<.165 else .532-(abs(a)-.165)*1.0;V.append((sx+.02+w*(1+.05*math.sin(u*9)),y+.006*math.sin(j*1.1+u*3)*(abs(a)>.17),z+.003*math.sin(j*.9)));uv.append((w,u*.6))
gen('havlu',V,[(i*16+j,i*16+j+1,(i+1)*16+j+1,(i+1)*16+j) for i in range(n-1) for j in range(15)],hv,uv)
# --- kum torbaları
def torba(x,y,zb,H_,r,M_):
    k=64;pr=[(.001,0),(r*.9,.01),(r,.05),(r,H_*.97),(r*.93,H_),(.001,H_)];t=np.linspace(0,2*np.pi,k,endpoint=False);gen('tb',[(x+a*math.cos(u),y+a*math.sin(u),zb+z) for a,z in pr for u in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(5) for i in range(k)],M_)
    for z in(.07,.33,.66,.94):tel([(x+(r+.001)*math.cos(u),y+(r+.001)*math.sin(u),zb+H_*z) for u in t],.006,sy if M_ is kir else bey,True)
    tz=zb+H_+.55
    for i in range(4):
        a=i*1.571+.6;P0=np.array((x+r*.9*math.cos(a),y+r*.9*math.sin(a),zb+H_));P1=np.array((x,y,tz));L_=np.linalg.norm(P1-P0);m_=int(L_/.045)
        for j in range(m_):
            c=P0+(P1-P0)*(j+.5)/m_;dd=(P1-P0)/L_;s1=np.cross(dd,(0,0,1) if j%2 else (math.cos(a),math.sin(a),0));s1/=np.linalg.norm(s1);tel([tuple(c+dd*.030*math.cos(u)+s1*.012*math.sin(u)) for u in np.linspace(0,2*np.pi,14,endpoint=False)],.0045,cel,True)
    tel([(x,y,tz),(x,y,8)],.010,cel)
torba(-2.35,2.0,.85,1.35,.20,sy);torba(2.45,2.2,1.0,1.25,.20,kir)
# --- afiş pankartı
f=urun(SL,0);bh=int(f.width*.13);A=Image.new('RGB',(f.width,f.height+bh),(120,18,34));A.paste(f,(0,0));c_,al=logo(SL,int(f.width*.30),(246,240,230));A.paste(c_,((A.width-c_.width)//2,f.height+(bh-c_.height)//2),al);A.save('tex/bk.png')
PW=2.15;PH=PW*A.height/A.width;zb=1.72;yp=1.25;m,nt,b=mat('af');tx=nt.nodes.new('ShaderNodeTexImage');tx.image=bpy.data.images.load(K+'tex/bk.png');nt.links.new(tx.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6
KS=[(-PW/2,yp,zb+PH),(PW/2,yp,zb+PH),(PW/2,yp,zb),(-PW/2,yp,zb)];yuzey(KS[3],KS[2],KS[1],KS[0],m,1,1)
for z in(zb-.02,zb+PH+.02):tel([(-PW/2-.06,yp,z),(PW/2+.06,yp,z)],.026,sy)
for x in(-PW/2+.15,PW/2-.15):tel([(x,yp,zb+PH+.02),(x,yp,8)],.006,cel)
# --- ışık: tepede iki sanayi lambası + afiş ışığı
def spot(loc,to,e,ang,col,r=.08):l=bpy.data.lights.new('s','SPOT');l.energy=e;l.spot_size=math.radians(ang);l.spot_blend=.6;l.shadow_soft_size=r;l.color=col;o=bpy.data.objects.new('s',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
spot((0,-1.9,5.8),(0,-1.1,0),1500,62,(1,.86,.68),.22);spot((-3.6,-1.6,4.8),(0,1.2,3.0),420,46,(1,.88,.74));spot((-4.6,1.6,6.4),(-1.6,3.4,1.6),720,70,(1,.48,.25));spot((4.6,1.6,6.4),(1.8,3.4,1.6),660,70,(1,.48,.25))
alan((0,3.0,-.5),(0,0,1.2),4,.6,50,(1,.55,.35));alan((3.5,-4.5,2.2),(0,0,.9),1.2,1.8,34,(.62,.76,1)).visible_glossy=False
dunya((.5,.6,.8),.05)
cek((.0,-5.6,1.62),(0,0,2.03),44,float(os.environ.get('EX','.1')),6.3,5.9)
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
