import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw
from mathutils import Matrix, noise as mn
R=random.Random(31);SL='borderless-oversize-tisort'
def kaydet(M,f):
    once=set(sc.collection.objects);f()
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
TR=lambda *a:Matrix.Translation(a);RO=lambda d,e:Matrix.Rotation(math.radians(d),4,e)
def mix(nt,f,a,b,bl='MIX'):
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type=bl
    for i,v in((0,f),(6,a),(7,b)):
        if isinstance(v,(int,float)):x.inputs[i].default_value=v
        elif isinstance(v,tuple):x.inputs[i].default_value=(*v,1)
        else:nt.links.new(v,x.inputs[i])
    return x.outputs[2]
# ---------- mağara duvarı: güneşin oyduğu çukurlu buz
mb,nt,b=mat('duvar');n=noise(nt,.9,8);n2=noise(nt,5,8,(1,1,2.4));ge=nt.nodes.new('ShaderNodeNewGeometry');at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='kal'
kal=nt.nodes.new('ShaderNodeMath');kal.operation='MULTIPLY_ADD';nt.links.new(n,kal.inputs[0]);kal.inputs[1].default_value=.55;nt.links.new(at.outputs['Fac'],kal.inputs[2])
cr=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(kal.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.28;e[0].color=(.004,.050,.17,1);e[1].position=1.12 if 0 else 1.;e[1].color=(.50,.84,.97,1)
for p,c in((.48,(.008,.17,.42)),(.66,(.02,.34,.66)),(.82,(.12,.58,.86))):q=e.new(p);q.color=(*c,1)
nt.links.new(cr.outputs[0],b.inputs['Base Color']);nt.links.new(cr.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.20;b.inputs['Roughness'].default_value=.16;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.04;b.inputs['IOR'].default_value=1.31
bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.35;bu.inputs['Distance'].default_value=.02;nt.links.new(n2,bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
na,ny=420,560;V=[];KL=[]
def eks(y):return .55*math.sin((y+1)*.20)+.012*max(0,y)**2,0
for j in range(ny+1):
    y=-6+21*(j/ny);cx,_=eks(y);sR=1+.10*math.sin(y*.9)-.012*max(0,y)
    for i in range(na+1):
        a=-.55+ (math.pi+1.10)*i/na;ca,sa=math.cos(a),math.sin(a);p=Vector((ca*2.3+cx,y*.80,sa*2.3))
        d1=mn.voronoi(p*1.05)[0];h=1-min(1,(d1[0]/.75))**2;d2=mn.voronoi(p*2.6+Vector((9,0,0)))[0];h2=1-min(1,d2[0]/.7)**2
        r=1+.115*h+.035*h2+.12*mn.noise(p*.35)-.05
        x,z=cx+2.45*sR*r*ca,.55+2.65*sR*r*sa;V.append((x,y,z));KL.append(.26+.30*(1-h)+.10*(1-h2)+.018*max(0,y)+.10*sa-.10)
o=gen('mag',V,[(j*(na+1)+i,j*(na+1)+i+1,(j+1)*(na+1)+i+1,(j+1)*(na+1)+i) for j in range(ny) for i in range(na)],mb);A=o.data.attributes.new('kal','FLOAT','POINT');A.data.foreach_set('value',KL)
# ---------- kar zemin
kar,nt,b=mat('kar');b.inputs['Base Color'].default_value=(.86,.92,.97,1);b.inputs['Roughness'].default_value=.7;b.inputs['Subsurface Weight'].default_value=.4;b.inputs['Subsurface Radius'].default_value=(.02,.05,.09);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.6;bu.inputs['Distance'].default_value=.006;nt.links.new(noise(nt,140,4),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
def zk(x,y):cx,_=eks(y);return .05*mn.fractal(Vector((x*.8,y*.8,2)),1.,2.,5)+.10*abs(x-cx)**2*.35+.012*mn.noise(Vector((x*7,y*7,0)))
nx,nz=360,520;V=[]
for j in range(nz+1):
    y=-6+22*(j/nz);cx,_=eks(y)
    for i in range(nx+1):x=cx-3.6+7.2*i/nx;V.append((x,y,zk(x,y)))
gen('kar',V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)],kar)
# ---------- buz malzemesi (saydam)
def buz(ad,c1,r=.06,bmp=.5,sc_=3.,isi=.0):
    m,nt,b=mat(ad);b.inputs['Base Color'].default_value=(*c1,1);b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.31;b.inputs['Roughness'].default_value=r;b.inputs['Emission Color'].default_value=(.10,.55,.90,1);b.inputs['Emission Strength'].default_value=isi;n=noise(nt,sc_,8);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bmp;bu.inputs['Distance'].default_value=.03;nt.links.new(n,bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);return m
b1=buz('b1',(.34,.76,.93),.05,.55,4.,.10);b2=buz('b2',(.12,.56,.86),.04,.35,6.,.16);b3=buz('b3',(.72,.93,1.),.03,.6,5.,.05)
# ---------- ürünün donduğu buz levhası
f=urun(SL,2);w=1.36;h=w*f.height/f.width
if h>w*1.36:f=f.crop((0,0,f.width,int(f.width*1.36)));h=w*1.36
f.save('tex/bz_af.png');e_=.17;zb=.33;MS=TR(-.34,.15,0)@RO(7,'Z')@RO(-3,'X')@RO(-1.6,'Y')
def blok(W,H,DD,m,sd,z0=0,cx=0,amp=.05):
    """kenarları kırık buz kalıbı; ön yüz düz kalır"""
    N=70;V=[];F=[];pr=[(1.,-DD/2),(1.028,-DD/2+.05),(1.045,-DD*.12),(1.04,DD*.2),(1.01,DD/2-.04),(.97,DD/2)]
    P=[]
    for i in range(4*N):
        t=(i%N)/N;k=i//N;a,b_=[(-1,-1),(1,-1),(1,1),(-1,1)][k],[(1,-1),(1,1),(-1,1),(-1,-1)][k];P.append((a[0]+(b_[0]-a[0])*t,a[1]+(b_[1]-a[1])*t))
    k=len(P)
    for s_,y in pr:
        for (u,v) in P:
            q=Vector((u*2.2+sd,v*2.2,y*3));d=amp*(.55*mn.fractal(q*1.4,1.,2.,5)+.5*abs(mn.noise(q*2.7)));ro=(max(0,abs(u)-.86)/.14)*(max(0,abs(v)-.90)/.10)*.05;V.append((cx+(u*W/2)*s_+(d-ro)*(1 if u>0 else -1)*(abs(u)>.93),y+(.02*mn.noise(q) if y>-DD/2+.01 else 0),z0+H/2+(v*H/2)*(1+(s_-1)*.6)+(d-ro)*(1 if v>0 else -1)*(abs(v)>.93)))
    F=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr)-1) for i in range(k)]+[tuple(range(k))[::-1],tuple((len(pr)-1)*k+i for i in range(k))];return gen('blk',V,F,m)
def levha_():
    blok(w+2*e_,h+zb+e_+.05,.42,b1,3,-.10,0,.07)
    # donmuş kenar: fotoğrafın çevresinde kırağı çerçevesi
    kr,nt,b=mat('kiragi');b.inputs['Base Color'].default_value=(.90,.96,1,1);b.inputs['Roughness'].default_value=.6;b.inputs['Emission Color'].default_value=(.6,.85,1,1);b.inputs['Emission Strength'].default_value=.12;V=[];F=[];N=90;q=[(-w/2,zb),(w/2,zb),(w/2,zb+h),(-w/2,zb+h)]
    for s_ in range(4):
        a,b_=q[s_],q[(s_+1)%4];dx,dz=b_[0]-a[0],b_[1]-a[1];L=math.hypot(dx,dz);nx_,nz_=dz/L,-dx/L;b0=len(V)
        for i in range(N+1):
            t=i/N;x,z=a[0]+dx*t,a[1]+dz*t;g=.018+.030*abs(mn.noise(Vector((x*6,z*6,s_))))+.018*abs(mn.noise(Vector((x*21,z*21,s_))));V+=[(x,-.2135,z),(x+nx_*g*.5,-.224,z+nz_*g*.5),(x+nx_*g,-.2125,z+nz_*g)]
        F+=[(b0+i*3+k,b0+i*3+k+1,b0+i*3+k+4,b0+i*3+k+3) for i in range(N) for k in(0,1)]
    gen('krg',V,F,kr)
kaydet(MS,levha_);KS=[tuple(MS@Vector(p)) for p in((-w/2,-.214,zb+h),(w/2,-.214,zb+h),(w/2,-.214,zb),(-w/2,-.214,zb))];yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/bz_af.png',.85),1,1)
# dip karı
def yigin(x,y,sx,sy,h_,sd):
    n=40;V=[]
    for j in range(13):
        q=j/12
        for i in range(n):a=2*math.pi*i/n;g=1+.25*mn.noise(Vector((math.cos(a)*1.5+sd,math.sin(a)*1.5,0)));X,Y=x+sx*q*g*math.cos(a),y+sy*q*g*math.sin(a);V.append((X,Y,zk(X,Y)-.012+h_*(1-q*q)**1.4*(1+.3*mn.noise(Vector((X*5,Y*5,sd))))))
    gen('yg',V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(12) for i in range(n)],kar)
yigin(-.95,-.05,.45,.30,.22,1);yigin(.35,.0,.40,.26,.17,2);yigin(-.35,-.12,.9,.22,.10,3)
# ---------- buzdan ZAEE harfleri
P,hr=logo_cizgi(SL);LW=1.42
def harfler():
    for p in P:
        c=bpy.data.curves.new('hf','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.085;c.bevel_depth=.010;c.bevel_resolution=3;c.materials.append(b2);s=c.splines.new('POLY');s.points.add(len(p)-1);s.use_cyclic_u=True
        for i,(x,y) in enumerate(p):s.points[i].co=((x-.5)*LW,(hr-y)*LW,0,1)
        o=bpy.data.objects.new('hf',c);sc.collection.objects.link(o);o.matrix_world=RO(90,'X')
kaydet(TR(.33,-1.22,.035)@RO(-5,'Z'),harfler)
# ---------- sarkıtlar ve kristaller
def sarkit(x,y,z,L,r,m=b3):
    k=18;N=30;V=[]
    for j in range(N+1):
        t=j/N;q=r*((1-t)**.85*(1+.13*math.sin(t*26+x*9)+.15*mn.noise(Vector((x*3,t*7,y))))+.02)
        for i in range(k):a=2*math.pi*i/k;V.append((x+.03*mn.noise(Vector((t*2,x,y)))+q*math.cos(a),y+q*math.sin(a),z-L*t))
    gen('srk',V,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(N) for i in range(k)]+[tuple(N*k+i for i in range(k))],m)
for cx_,cy,n_,s in((-1.35,-.6,16,.30),(1.35,-.2,18,.32),(.25,1.9,16,.5),(-.3,-1.5,9,.35),(1.5,2.4,14,.4),(-1.6,1.4,12,.3)):
    for _ in range(n_):
        x,y=cx_+R.gauss(0,s),cy+R.gauss(0,.35);c0,_=eks(y);q=min(.98,abs(x-c0)/2.55);zt=.55+2.80*math.sqrt(1-q*q);sarkit(x,y,zt+.10,R.uniform(.18,.75),R.uniform(.018,.055))
def kristal(x,y,s,sd,m=b1):
    q=random.Random(sd)
    for _ in range(5):
        L=s*q.uniform(.5,1.2);r=s*q.uniform(.10,.19);V=[(r*math.cos(a),r*math.sin(a),0) for a in np.linspace(0,6.283,6,endpoint=False)]+[(r*.9*math.cos(a),r*.9*math.sin(a),L*.75) for a in np.linspace(0,6.283,6,endpoint=False)]+[(r*.2,0,L)];F=[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)]+[(6+i,6+(i+1)%6,12) for i in range(6)];kaydet(TR(x+q.gauss(0,.10*s),y+q.gauss(0,.08*s),zk(x,y)-.05)@RO(q.uniform(0,360),'Z')@RO(q.uniform(0,38),'X'),lambda:gen('kr',V,F,m,None,False))
for a in((-1.55,-.75,.42,1),(1.62,-.55,.34,2),(-1.75,.6,.6,3),(1.75,.75,.55,4),(1.45,2.4,.6,7)):kristal(*a)
for _ in range(60):
    x,y=R.uniform(-1.6,1.7),R.uniform(-2.2,.8)
    if abs(x-.33)<.85 and -1.5<y<-1.0:continue
    s=R.uniform(.012,.05);V=[(s*q[0]*R.uniform(.6,1.2),s*q[1]*R.uniform(.6,1.2),s*q[2]*R.uniform(.5,1.)) for q in((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1))];kaydet(TR(x,y,zk(x,y)+s*.4)@RO(R.uniform(0,360),'Z'),lambda:gen('pc',V,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],R.choice((b1,b3)),None,False))
# ---------- ZAEE snowboard
c_,al=logo(SL,1500,(255,255,255));T=Image.new('RGB',(700,3600),(228,30,26));D=ImageDraw.Draw(T)
for i in range(9):D.polygon([(0,2500+i*150),(700,2150+i*150),(700,2210+i*150),(0,2560+i*150)],fill=(18,20,26) if i%2 else (240,236,228))
D.rectangle((0,0,700,240),fill=(18,20,26));L_=al.rotate(90,expand=True);L_=L_.resize((430,int(430*L_.height/L_.width)),3);T.paste((248,246,240),(135,430),L_);D.ellipse((290,90,410,210),outline=(248,246,240),width=16);T.save('tex/bz_sb.png')
def tahta():
    L,W=1.56,.29;N=90;k=16;V=[];uv=[];F=[]
    m,nt,b=mat('sb');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/bz_sb.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.22;b.inputs['Coat Weight'].default_value=1
    for y0 in(0,.011):
        for i in range(N+1):
            t_=.5-.5*math.cos(math.pi*i/N);z=L*t_;d=min(z,L-z);hw=W/2*(math.sqrt(max(0,1-(1-min(1,d/(W*.62)))**2)))*(1-.10*math.sin(math.pi*t_));by=-.085*max(0,1-d/.24)**2
            for j in range(k+1):u=-1+2*j/k;V.append((hw*u,by+y0,z));uv.append((.5+hw*u/W,t_))
    q=(N+1)*(k+1);F=[(i*(k+1)+j,i*(k+1)+j+1,(i+1)*(k+1)+j+1,(i+1)*(k+1)+j) for i in range(N) for j in range(k)];F+=[tuple(v+q for v in f_)[::-1] for f_ in F];gen('sb',V,F,m,uv);tel([V[i*(k+1)] for i in range(N+1)]+[V[i*(k+1)+k] for i in range(N,-1,-1)],.006,simple('cl',(.75,.77,.8),.2,1),True)
kaydet(TR(1.20,-.10,.02)@RO(-14,'Z')@RO(-13,'X')@RO(7,'Y'),tahta);yigin(1.2,-.12,.30,.22,.13,6)
# ---------- fener
def fener():
    sy=simple('fs',(.03,.03,.035),.4,.8);k=40
    def tn(pr_,m):t=np.linspace(0,6.283,k,endpoint=False);gen('t',[(r*math.cos(a),r*math.sin(a),z) for r,z in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],m)
    tn([(0,0),(.075,0),(.078,.01),(.07,.05),(.058,.06)],sy);tn([(.052,.21),(.066,.215),(.06,.24),(.03,.265),(.03,.285),(0,.29)],sy);cam,nt,b=mat('fc');b.inputs['Base Color'].default_value=(1,1,1,1);b.inputs['Alpha'].default_value=.15;b.inputs['Roughness'].default_value=.02;tn([(.05,.06),(.062,.11),(.062,.16),(.052,.21)],cam);tn([(0,.07),(.012,.085),(.017,.11),(.008,.15),(0,.17)],isikli('al',(1,.50,.14),34))
    for a in(0,1.57,3.14,4.71):tel([(.062*math.cos(a+.7),.062*math.sin(a+.7),.055),(.072*math.cos(a+.7),.072*math.sin(a+.7),.135),(.062*math.cos(a+.7),.062*math.sin(a+.7),.215)],.004,sy)
    tel(egri([(-.066,0,.22),(-.07,0,.32),(0,0,.40),(.07,0,.32),(.066,0,.22)],8),.0035,sy)
FX,FY=-1.02,-1.05;kaydet(TR(FX,FY,zk(FX,FY)-.005),fener);l=bpy.data.lights.new('fn','POINT');l.energy=16;l.color=(1,.46,.15);l.shadow_soft_size=.03;o=bpy.data.objects.new('fn',l);o.location=(FX,FY,.20);sc.collection.objects.link(o)
# ---------- dışarısı: karlı dağ, gökyüzü
V=[];nx,ny=200,120
for j in range(ny+1):
    y=16+90*j/ny
    for i in range(nx+1):x=-60+120*i/nx+4;t=j/ny;V.append((x,y,-1.2+34*t**1.5*(.35+.9*abs(mn.fractal(Vector((x*.035,y*.03,4)),1.,2.,7)))+1.2*mn.noise(Vector((x*.3,y*.3,0)))))
gen('dag',V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],kar)
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],s.inputs[0]);cr=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(s.outputs[2],cr.inputs[0]);e=cr.color_ramp.elements;e[0].color=(.80,.93,1,1);e[1].color=(.10,.30,.72,1);e[1].position=.7;nt.links.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.85
l=bpy.data.lights.new('g','SUN');l.energy=5;l.color=(1,.94,.84);l.angle=.01;o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((2.0,1.0,1.9))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
alan((2.4,9,2.6),(.2,0,.8),2.6,2.4,150,(.80,.94,1)).visible_glossy=True
alan((.3,.9,3.1),(-.2,0,.6),1.4,1.0,12,(.72,.92,1)).visible_glossy=False
alan((.9,-3.6,2.5),(0,0,.7),1.6,1.2,14,(.88,.95,1)).visible_glossy=False
# havada uçuşan kar
kt=isikli('kt',(.85,.96,1),1.0)
for _ in range(260):
    y=R.uniform(-2.6,6);x,z=R.uniform(-1.8,2.6),R.uniform(.2,3.0);t=(y+4.3)/4.3
    if y<.2 and -1.35<x<.75:continue
    r=R.uniform(.002,.006);gen('k',[(x-r,y,z),(x,y,z-r),(x+r,y,z),(x,y,z+r)],[(0,1,2,3)],kt,None,False)
cek((.42,-4.25,1.12),(.05,.0,1.27),42,float(os.environ.get('EX','-.15')),4,4.05);sc.cycles.max_bounces=10;sc.cycles.transmission_bounces=8;sc.cycles.transparent_max_bounces=16
D=oku();D,_=yapistir(D,KS,f,OUT);yaz(D)
