import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
from mathutils import Matrix, noise as mn
R=random.Random(14);SL='art-history-kadife-baski-oversize-sweatshirt';F_='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def boya(ad,c,r=.28):m=simple(ad,c,r);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Coat Weight'].default_value=.6;b.inputs['Coat Roughness'].default_value=.08;return m
kir=boya('kir',(.46,.018,.020));krem=boya('krem',(.76,.67,.52));lac=boya('lac',(.015,.030,.10));alt=simple('altin',(.80,.52,.19),.24,1);sy=simple('siyah',(.015,.015,.018),.5);cel=simple('celik',(.35,.36,.40),.35,.9);tk=simple('tentek',(.52,.022,.022),.8);tb=simple('tenteb',(.76,.68,.55),.8)
amp=isikli('amp',(1,.70,.36),9);bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=20,ring_count=12);_o=bpy.context.object;[setattr(p,'use_smooth',True) for p in _o.data.polygons];KU=_o.data;_o.hide_render=True
def kure(p,r,m):
    ad='ku_'+m.name
    if ad not in bpy.data.meshes:d=KU.copy();d.name=ad;d.materials.append(m)
    o=bpy.data.objects.new('k',bpy.data.meshes[ad]);o.location=p;o.scale=(r,)*3;sc.collection.objects.link(o)
def ampul(x,y,z):tel([(x,y,z),(x,y-.022,z)],.013,alt);kure((x,y-.040,z),.024,amp)
def res(ad,im,q,r=.4,em=None):
    fn='tex/lp_%s.png'%ad;im.save(fn)
    if em:return yuzey(q[3],q[2],q[1],q[0],isikli(ad,K+fn,em),1,1)
    m,nt,b=mat(ad);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;return yuzey(q[3],q[2],q[1],q[0],m,1,1)
# ---------- gişe
W2=1.38;DP=1.9;H=2.42
kutu(-W2-.08,W2+.08,-.08,DP+.08,0,.12,lac,.02)
# gövde panelleri: sol pencere boşluğu bırak
WX0,WX1,WZ0,WZ1=-1.20,-.14,1.08,2.14
for q in((-W2,WX0,.12,H),(WX1,W2,.12,H),(WX0,WX1,.12,WZ0),(WX0,WX1,WZ1,H)):kutu(q[0],q[1],0,.06,q[2],q[3],krem,0)
for s in(-1,1):kutu(*sorted((s*W2,s*(W2-.06))),.0605,DP,.12,H,krem,.004)
yuzey((-W2,DP,.12),(W2,DP,.12),(W2,DP,H),(-W2,DP,H),simple('ic',(.30,.045,.035),.7),1,1);kutu(-W2,W2,0,DP,H,H+.04,krem,0);yuzey((-W2,0,1.0),(W2,0,1.0),(W2,DP,1.0),(-W2,DP,1.0),simple('ic2',(.20,.10,.05),.5),1,1)
alan((-.66,.7,2.36),(-.66,.6,1.0),.9,.6,20,(1,.74,.46))
# alt çizgili panel (sol)
n=9
for i in range(n):a=WX0-.10+(WX1-WX0+.16)*i/n;b_=WX0-.10+(WX1-WX0+.16)*(i+1)/n;kutu(a,b_,-.012,.0,.20,.96,kir if i%2==0 else krem,.002)
for q in((WX0-.12,WX1+.08,.17,.20),(WX0-.12,WX1+.08,.96,.99)):kutu(q[0],q[1],-.026,.0,q[2],q[3],alt,.004)
# pencere kasası ve tezgâh
for q in((WX0-.05,WX0,WZ0-.05,WZ1+.05),(WX1,WX1+.05,WZ0-.05,WZ1+.05),(WX0,WX1,WZ1,WZ1+.05),(WX0,WX1,WZ0-.05,WZ0)):kutu(q[0],q[1],-.03,.08,q[2],q[3],kir,.006)
kutu(WX0-.10,WX1+.10,-.22,.10,WZ0-.085,WZ0-.05,alt,.008)
for x in np.linspace(WX0+.13,WX1-.13,7):tel([(x,.03,WZ0),(x,.03,WZ1-.30)],.007,alt)
tel([(WX0,.03,WZ1-.30),(WX1,.03,WZ1-.30)],.010,alt)
T=Image.new('RGB',(1060,300),(122,14,16));D=ImageDraw.Draw(T);g=ImageFont.truetype(F_,190);t='BİLET';sp=26;w=sum(D.textlength(c,font=g)+sp for c in t)-sp;x=(1060-w)/2
for c in t:D.text((x,32),c,font=g,fill=(250,226,170));x+=D.textlength(c,font=g)+sp
res('bilet',T,[(WX0+.0,.02,WZ1),(WX1,.02,WZ1),(WX1,.02,WZ1-.30),(WX0,.02,WZ1-.30)],em=1.5)
# bilet rulosu + zil tezgâhta
def torna(x,y,z,pr_,M_,k=48):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('tn',[(x+r*math.cos(a),y+r*math.sin(a),z+h) for r,h in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],M_)
TZ=WZ0-.05;torna(-.30,-.10,TZ,[(.045,.0),(.045,.012),(.040,.016)],sy);torna(-.30,-.10,TZ+.012,[(.040,0),(.038,.014),(.028,.028),(.010,.035),(.006,.036),(.006,.044),(.009,.046),(.001,.050)],alt)
bil=simple('bilet_',(.80,.44,.10),.7);torna(-1.02,-.08,TZ,[(.022,0),(.062,0),(.062,.034),(.022,.034),(.022,0)],bil);V=[]
for i in range(30):
    u=i/29;p=egri([(-.965,-.11,0),(-.90,-.16,0),(-.86,-.215,0),(-.855,-.228,-.03),(-.85,-.232,-.12),(-.845,-.24,-.24)],6)
P_=egri([(-.963,-.10,.017),(-.91,-.155,.004),(-.87,-.21,.002),(-.862,-.229,-.02),(-.858,-.236,-.12),(-.85,-.245,-.25)],8)
V=[];
for i,p in enumerate(P_):
    e=(.017,-.002,0) if i>14 else (.010,.012,.004);V+=[(p[0]-e[0],p[1]-e[1],TZ+p[2]-e[2]),(p[0]+e[0],p[1]+e[1],TZ+p[2]+e[2])]
gen('ser',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(P_)-1)],bil,None,False)
# ---------- ürün afişi: ampullü çerçeve
f=urun(SL,0);bh=int(f.width*.12);Hh=min(f.height,int(f.width*1.40));A=Image.new('RGB',(f.width,Hh+bh),(122,14,16));A.paste(f.crop((0,0,f.width,Hh)),(0,0));c_,al=logo(SL,int(f.width*.28),(250,232,196));A.paste(c_,((A.width-c_.width)//2,Hh+(bh-c_.height)//2),al);A.save('tex/lp_af.png')
PW=1.10;PH=PW*A.height/A.width;cx=.70;zb=.50;yp=-.030;e=.085
for q in((cx-PW/2-e,cx-PW/2,zb-e,zb+PH+e),(cx+PW/2,cx+PW/2+e,zb-e,zb+PH+e),(cx-PW/2,cx+PW/2,zb+PH,zb+PH+e),(cx-PW/2,cx+PW/2,zb-e,zb)):kutu(q[0],q[1],-.055,.0,q[2],q[3],kir,.008)
for a,b_ in(((-1,0),(-1,1)),((1,0),(1,1)),((-1,0),(1,0)),((-1,1),(1,1))):tel([(cx+a[0]*PW/2,-.056,zb+a[1]*PH),(cx+b_[0]*PW/2,-.056,zb+b_[1]*PH)],.007,alt)
KS=[(cx-PW/2,yp,zb+PH),(cx+PW/2,yp,zb+PH),(cx+PW/2,yp,zb),(cx-PW/2,yp,zb)];yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/lp_af.png',.55),1,1)
nz=11
for i in range(nz+1):
    z=zb-e/2+(PH+e)*i/nz
    for s in(-1,1):ampul(cx+s*(PW/2+e/2),-.055,z)
for i in range(1,8):x=cx-PW/2-e/2+(PW+e)*i/8;ampul(x,-.055,zb-e/2);ampul(x,-.055,zb+PH+e/2)
# ---------- alınlık: ZAEE
kutu(-W2-.12,W2+.12,-.20,.10,H,H+.74,kir,.02);kutu(-W2-.05,W2+.05,-.215,-.19,H+.07,H+.67,krem,.008)
PL,o_=logo_cizgi(SL);lw=1.45;HM=boya('harf',(.40,.012,.014))
for P in PL:
    c=bpy.data.curves.new('h','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.016;c.bevel_depth=.002;p=c.splines.new('POLY');p.points.add(len(P)-1);[setattr(a,'co',(-lw/2+u*lw,o_*lw/2-v*lw,0,1)) for a,(u,v) in zip(p.points,P)];p.use_cyclic_u=True;c.materials.append(HM);o=bpy.data.objects.new('h',c);o.location=(0,-.232,H+.30);o.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(o)
for i in range(23):
    x=-W2-.085+(2*W2+.17)*i/22;ampul(x,-.20,H+.035);ampul(x,-.20,H+.705)
# çatı: çizgili sirk tentesi
Z=H+.74;AP=(0,DP/2,Z+1.15);n=9
kos=[(-W2-.20,-.28),(W2+.20,-.28),(W2+.20,DP+.2),(-W2-.20,DP+.2)]
for k in range(4):
    a,b_=np.array(kos[k]),np.array(kos[(k+1)%4]);nn=n if k%2==0 else 7
    for i in range(nn):
        V=[]
        for u in np.linspace(0,1,12):
            for t in(i/nn,(i+1)/nn):q=a+(b_-a)*t;z=Z+1.15*u-.17*math.sin(math.pi*u);V.append((q[0]*(1-u)+AP[0]*u,q[1]*(1-u)+AP[1]*u,z))
        M_=tk if i%2==0 else tb;gen('cat',V,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(11)],M_)
        q0=a+(b_-a)*i/nn;q1=a+(b_-a)*(i+1)/nn;V=[(*q0,Z),(*q1,Z)]+[(*(q0+(q1-q0)*(.5+.5*math.cos(t))),Z-.09-.075*math.sin(t)) for t in np.linspace(0,math.pi,14)];gen('sac',V,[tuple(range(16))],M_,None,False)
tel([AP,(AP[0],AP[1],AP[2]+.42)],.014,alt);kure((AP[0],AP[1],AP[2]+.44),.032,alt);V=[]
for i in range(16):u=i/15;hh=.13*(1-u);yy=.025*math.sin(u*7);V+=[(.012+u*.46,AP[1]+yy,AP[2]+.27-hh+.01*math.sin(u*6)),(.012+u*.46,AP[1]+yy,AP[2]+.27+hh+.01*math.sin(u*6))]
gen('fl',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(15)],tk)
# ---------- balonlar
bm=[boya('b%d'%i,c,.16) for i,c in enumerate(((.58,.02,.025),(.80,.68,.46),(.02,.05,.20),(.80,.30,.05)))]
bag=(-1.62,-.30,.42);kutu(-1.72,-1.52,-.40,-.20,0,.14,sy,.02);tel([(-1.62,-.30,.14),bag],.006,alt)
for i,(x,y,z) in enumerate(((-1.74,-.42,1.86),(-1.52,-.52,2.12),(-1.95,-.22,2.10),(-1.70,-.28,2.38),(-1.42,-.22,1.80),(-1.98,-.42,1.72))):
    t=np.linspace(0,math.pi,26);V=[];r=.150
    for a in t:
        rr=r*math.sin(a)*(1-.10*(1+math.cos(a))*.5);zz=r*1.22*(-math.cos(a)) if a>math.pi/2 else -r*1.42*math.cos(a)
        for q in range(36):V.append((x+rr*math.cos(q*math.pi/18),y+rr*math.sin(q*math.pi/18),z+zz))
    gen('bl',V,[(p*36+q,p*36+(q+1)%36,(p+1)*36+(q+1)%36,(p+1)*36+q) for p in range(25) for q in range(36)],bm[i%4]);torna(x,y,z-r*1.42-.022,[(.013,0),(.004,.022)],bm[i%4],16);tel(egri([(x,y,z-r*1.42-.02),((x*.7+bag[0]*.3),(y*.7+bag[1]*.3),z*.6+bag[2]*.25),bag]),.0016,tb)
# ---------- dönme dolap
C=np.array((3.2,30.,12.2));RR=10.4;N=20;ren=[isikli('l%d'%i,c,7) for i,c in enumerate(((1,.62,.25),(1,.20,.12),(1,.85,.60)))];th=math.radians(-16);ux=np.array((math.cos(th),math.sin(th),0));uy=np.array((-math.sin(th),math.cos(th),0));pt=lambda r,a,d=0:tuple(C+ux*r*math.cos(a)+np.array((0,0,1))*r*math.sin(a)+uy*d)
for d in(-.8,.8):
    for r,k in((RR,.085),(RR*.86,.05),(RR*.40,.06)):tel([pt(r,a,d) for a in np.linspace(0,2*np.pi,120,endpoint=False)],k,cel,True)
    for i in range(N):a=2*math.pi*i/N;tel([pt(.5,a,d*.6),pt(RR,a,d)],.045,cel);b_=a+math.pi/N;tel([pt(RR*.86,a,d),pt(RR,b_,d),pt(RR*.86,a+2*math.pi/N,d)],.03,cel)
    for s in(-1,1):p0=C+uy*d*1.6;tel([tuple(p0),(p0[0]+ux[0]*s*5.2,p0[1]+ux[1]*s*5.2,-.2)],.24,cel)
tel([pt(0,0,-1.6),pt(0,0,1.6)],.5,cel)
for i in range(N):
    a=2*math.pi*i/N
    for r in np.linspace(1.2,RR,22):kure(pt(r,a,-.88),.075,ren[0 if r<RR*.42 else 1 if i%2 else 2])
for i in range(150):kure(pt(RR+.02,2*math.pi*i/150,-.92),.085,ren[2 if i%3 else 1])
for i in range(90):kure(pt(RR*.40,2*math.pi*i/90,-.9),.07,ren[0])
for i in range(N):
    a=2*math.pi*(i+.5)/N;p=np.array(pt(RR,a));M_=(kir,krem,lac)[i%3];q=p+(0,0,-1.75);torna(*q,[(.001,0),(.62,.0),(.80,.12),(.82,.62),(.78,.62),(.76,.15),(.001,.1)],M_,28);torna(*q,[(.90,1.42),(.70,1.62),(.001,1.86)],M_,28)
    for b_ in(.5,2.07,3.64,5.21):tel([(q[0]+.74*math.cos(b_),q[1]+.74*math.sin(b_),q[2]+.6),(q[0]+.74*math.cos(b_),q[1]+.74*math.sin(b_),q[2]+1.45)],.03,cel)
    tel([pt(RR,a,-.8),pt(RR,a,.8)],.05,cel);kure((q[0],q[1]-.0,q[2]+1.30),.10,ren[0])
# uzak: ağaç silueti, küçük çadırlar
for i in range(46):x=-34+68*i/45+R.uniform(-.6,.6);kure((x,44+R.uniform(-2,2),R.uniform(-.5,1.2)),R.uniform(2.0,3.6),sy)
for x,y,r in((-7.5,19,2.5),(-3.4,24,2.0),(9.6,21,2.4)):
    for i in range(12):
        a,b_=2*math.pi*i/12,2*math.pi*(i+1)/12;M_=(tk if i%2 else tb);p=lambda r_,a_,z:(x+r_*math.cos(a_),y+r_*math.sin(a_),z);gen('cd',[p(r,a,0),p(r,b_,0),p(r,b_,2.1),p(r,a,2.1)],[(0,1,2,3)],M_,None,False);gen('cc',[p(r*1.12,a,2.05),p(r*1.12,b_,2.05),p(r*.4,b_,3.1),p(r*.4,a,3.1),(x,y,4.0)],[(0,1,2,3),(3,2,4)],M_,None,False);kure(p(r*1.12,a,2.0),.05,amp)
    alan((x,y-3.4,2.6),(x,y,1.2),2,.5,120,(1,.70,.42))
# ampul dizileri üstte
def zincir(a,b_,sar,n):
    a,b_=map(np.array,(a,b_));P_=[a+(b_-a)*u-np.array((0,0,sar*4*u*(1-u))) for u in np.linspace(0,1,60)];tel([tuple(q) for q in P_],.006,sy)
    for i in range(1,n):q=P_[int(59*i/n)];tel([tuple(q),(q[0],q[1],q[2]-.05)],.011,sy);kure((q[0],q[1],q[2]-.08),.030,amp)
zincir((-6,5.5,5.2),(-.0,1.0,4.63),.55,15);zincir((0,1.0,4.63),(6,4.0,5.6),.6,15)
# ---------- zemin
zm=kaplama('zemin','asphalt_02',3.0,(.2,.1),.4,.75,.7,.3,islak=(.55,.47,.60));yuzey((-60,-9,0),(60,-9,0),(60,80,0),(-60,80,0),zm,120,89)
# ---------- akşamüstü göğü
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;L=nt.links;b=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],s.inputs[0]);cr_=nt.nodes.new('ShaderNodeValToRGB');L.new(s.outputs[2],cr_.inputs[0]);E=cr_.color_ramp.elements;E[0].position=0;E[0].color=(1.0,.36,.12,1);E[1].position=.75;E[1].color=(.018,.030,.12,1)
for p_,c in((.07,(.86,.27,.17,1)),(.17,(.46,.17,.26,1)),(.34,(.13,.10,.26,1))):e_=E.new(p_);e_.color=c
mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.2,1.2,7);L.new(tc.outputs['Generated'],mp.inputs[0]);n_=nt.nodes.new('ShaderNodeTexNoise');n_.inputs['Scale'].default_value=2.4;n_.inputs['Detail'].default_value=9;L.new(mp.outputs[0],n_.inputs['Vector']);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(1.0,.34,.18,1);L.new(ramp(nt,n_.outputs[0],.50,.76,0,.6),mx.inputs[0]);L.new(cr_.outputs[0],mx.inputs[6]);L.new(mx.outputs[2],b.inputs[0]);b.inputs[1].default_value=.55
# gişe yüzü: ampullerin sıcak ışığı
o=alan((0,-1.6,2.5),(0,0,1.5),2.6,.5,55,(1,.78,.52));o.visible_glossy=False
o=alan((-3.2,-3.6,2.6),(0,0,1.6),1.2,1.2,70,(1,.80,.62));o.visible_glossy=False;alan((3.6,-2.6,2.2),(.4,0,1.4),.8,1.6,40,(.55,.58,1)).visible_glossy=False
cek((-.55,-6.1,1.42),(.10,0,2.05),40.5,float(os.environ.get('EX','.05')),5.6,6.0)
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
