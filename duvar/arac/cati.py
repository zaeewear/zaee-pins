import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
R=random.Random(12);SL='sunset-baskili-oversize-sweatshirt'
f=urun(SL,0);w,h=f.size;y=int(.0*h);k=f.crop((0,y,w,y+w));A=Image.new('RGB',(w*2,w),(46,88,160));A.paste(k,(0,0))
lg=urun(SL,1).convert('L');q=np.array(lg);ys,xs=np.nonzero(q<110);lg=lg.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1));lw=int(w*.66);l2=lg.resize((lw,int(lw*lg.height/lg.width)),Image.LANCZOS).point(lambda v:255-v);A.paste((248,246,240),(w+(w-lw)//2,(w-l2.height)//2),l2);A.save('tex/cati.png')
BW,BH=7.4,3.7;x0,z0=-3.7,2.75;x1,z1=x0+BW,z0+BH
al=simple('celik',(.09,.095,.10),.5,.7);gal=simple('galv',(.42,.43,.44),.42,.9);bz=simple('cerceve',(.82,.81,.78),.45)
m,nt,b=mat('afis');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/cati.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55
yuzey((x0,-.10,z0),(x1,-.10,z0),(x1,-.10,z1),(x0,-.10,z1),m,1,1);kutu(x0,x1,-.095,.10,z0,z1,al,0)
F=.10
for a in((x0-F,x1+F,z0-F,z0),(x0-F,x1+F,z1,z1+F),(x0-F,x0,z0,z1),(x1,x1+F,z0,z1)):kutu(a[0],a[1],-.16,.12,a[2],a[3],bz,.012)
def kiris(p,q,r=.045,m=al):tel([p,q],r,m)
# taşıyıcı: dikmeler, çaprazlar
for x in(-3.1,-1.05,1.05,3.1):
    kutu(x-.09,x+.09,.16,.34,.0,z1-.2,al,.006);kutu(x-.22,x+.22,.03,.47,0,.05,al,.004);kiris((x,2.4,.03),(x,.3,z0+2.4),.05);kiris((x,2.4,.05),(x,.3,.9),.035);kiris((x,1.35,.95),(x,.3,.95),.03)
for a,b_ in((-3.1,-1.05),(-1.05,1.05),(1.05,3.1)):kiris((a,.25,.15),(b_,.25,2.55),.028);kiris((b_,.25,.15),(a,.25,2.55),.028);kiris((a,.25,1.35),(b_,.25,1.35),.03)
# yürüme yolu + korkuluk + lambalar
yz=z0-.32;kutu(x0-.1,x1+.1,-1.0,-.16,yz-.05,yz-.04,simple('izg',(.16,.165,.17),.55,.7),0)
for i in range(76):x=x0-.1+i*.1;kutu(x,x+.012,-1.0,-.16,yz-.045,yz,gal,0)
for y in(-1.0,-.17):kutu(x0-.1,x1+.1,y-.02,y+.02,yz-.10,yz+.01,al,.003)
for x in np.arange(x0,x1+.1,1.2333):kiris((x,.2,yz-.5),(x,-.98,yz-.07),.025)
for x in(-2.75,-.92,.92,2.75):
    tel(egri([(x,-1.0,yz-.02),(x,-1.35,yz-.10),(x,-1.75,yz-.02),(x,-1.9,yz+.12)]),.022,al);o=kutu(-.24,.24,-.10,.10,-.06,.06,al,.02);o.location=(x,-1.93,yz+.17);o.rotation_euler=(math.radians(38),0,0)
# merdiven
for x in(3.42,3.78):kiris((x,.62,0),(x,.62,z1+.6),.022,gal)
for z in np.arange(.3,z1+.5,.3):kiris((3.42,.62,z),(3.78,.62,z),.012,gal)
# --- çatı
ze=kaplama('cati','aerial_asphalt_01',3.2,(.2,.1),.35,1.15,1,.6);yuzey((-14,-16,0),(14,-16,0),(14,5.6,0),(-14,5.6,0),ze,28,21.6)
tg=kaplama('parapet','brick_wall_001',1.9,(.1,.2),.6,.9,1,0);yuzey((-14,5.6,0),(14,5.6,0),(14,5.6,.85),(-14,5.6,.85),tg,28,.85);kutu(-14,14,5.52,6.0,.85,.95,simple('harp',(.42,.40,.37),.7),.015)
# su deposu
def boru_(x,y,z0_,z1_,r0,r1,m,k=48,ka=True):
    t=np.linspace(0,2*np.pi,k,endpoint=False);V=np.r_[np.c_[x+r0*np.cos(t),y+r0*np.sin(t),np.full(k,z0_)],np.c_[x+r1*np.cos(t),y+r1*np.sin(t),np.full(k,z1_)]];return gen('b',V,[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]+([tuple(range(k))[::-1],tuple(range(k,2*k))] if ka else []),m,None,k>60)
wx,wy=5.0,4.0
dm=[simple('fici%d'%i,c,.75) for i,c in enumerate(((.17,.095,.055),(.21,.12,.07),(.14,.08,.05)))]
for i in range(44):a=i/44*6.2832;o=kutu(-.088,.088,-.03,.03,3.0,5.6,R.choice(dm),.006);o.location=(wx+1.25*math.cos(a),wy+1.25*math.sin(a),0);o.rotation_euler=(0,0,a+math.pi/2)
for z in(3.2,3.6,4.05,4.55,5.1,5.45):t=np.linspace(0,2*np.pi,90,endpoint=False);tel([(wx+1.292*math.cos(a),wy+1.292*math.sin(a),z) for a in t],.014,al,True)
boru_(wx,wy,5.58,6.65,1.42,.05,simple('kulah',(.10,.085,.075),.7),30)
for sx in(-.85,.85):
    for s2 in(-.85,.85):kiris((wx+sx,wy+s2,0),(wx+sx,wy+s2,3),.06)
    kiris((wx+sx,wy-.85,.2),(wx+sx,wy+.85,2.8),.025);kiris((wx+sx,wy+.85,.2),(wx+sx,wy-.85,2.8),.025)
kiris((wx-.85,wy-.85,.2),(wx+.85,wy-.85,2.8),.025);kiris((wx+.85,wy-.85,.2),(wx-.85,wy-.85,2.8),.025);kutu(wx-1.15,wx+1.15,wy-1.15,wy+1.15,2.9,3.0,al)
# klima ve havalandırma
kl=simple('klima',(.52,.51,.48),.5);kutu(-4.5,-3.2,-1.3,-.35,.12,1.05,kl,.02);kutu(-4.5,-3.2,-1.2,-.45,0,.12,al,0)
for i in range(16):kutu(-4.42,-3.28,-1.315,-1.30,.20+i*.05,.225+i*.05,al,.002)
for x,y,hh in((2.0,-2.6,.55),(2.5,-1.9,.8),(-1.9,-3.6,.4)):boru_(x,y,0,hh,.085,.085,gal,70);boru_(x,y,hh,hh+.12,.15,.03,gal,70)
tel(egri([(-3.8,-1.3,.25),(-3.8,-1.7,.05),(-2.2,-2.3,.045),(-.2,-1.6,.045),(1.05,.1,.05)]),.022,al)
# --- şehir, uzaklıkla açılan pus
def bina(ad,c,w_):
    m,nt,b=mat(ad);L=nt.links;c_=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');L.new(c_.outputs['Object'],s.inputs[0]);ad_=nt.nodes.new('ShaderNodeMath');L.new(s.outputs[0],ad_.inputs[0]);L.new(s.outputs[1],ad_.inputs[1]);cb=nt.nodes.new('ShaderNodeCombineXYZ');L.new(ad_.outputs[0],cb.inputs[0]);L.new(s.outputs[2],cb.inputs[1]);br=nt.nodes.new('ShaderNodeTexBrick');br.offset=0;br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=w_;br.inputs['Row Height'].default_value=3.2;br.inputs['Mortar Size'].default_value=.62;br.inputs['Mortar Smooth'].default_value=.05;br.inputs['Color1'].default_value=(.035,.045,.06,1);br.inputs['Color2'].default_value=(.10,.11,.13,1);br.inputs['Mortar'].default_value=(*c,1);L.new(cb.outputs[0],br.inputs['Vector']);L.new(br.outputs['Color'],b.inputs['Base Color']);L.new(ramp(nt,br.outputs['Fac'],0,1,.12,.8),b.inputs['Roughness'])
    cd=nt.nodes.new('ShaderNodeCameraData');mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=140;mr.inputs[2].default_value=900;L.new(cd.outputs['View Z Depth'],mr.inputs[0]);e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.95,.62,.48,1);e.inputs[1].default_value=.62;mx=nt.nodes.new('ShaderNodeMixShader');L.new(ramp(nt,mr.outputs[0],0,1,.22,.90),mx.inputs[0]);o=[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0];L.new(b.outputs[0],mx.inputs[1]);L.new(e.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],o.inputs[0]);return m
BM=[bina('bn%d'%i,c,w_) for i,(c,w_) in enumerate((((.34,.27,.22),2.6),((.25,.13,.09),2.2),((.44,.40,.35),3.4),((.20,.22,.25),1.8)))]
for i in range(330):
    d=R.uniform(150,900);x=R.uniform(-.55,.55)*(d+16);w_=R.uniform(12,30);h_=R.uniform(-4,8)+d*R.choice((.02,.035,.05,.07,.10,.14));o=kutu(-w_/2,w_/2,0,R.uniform(10,20),-60,h_,R.choice(BM),0);o.location=(x,d,0)
    if R.random()<.5:o=kutu(-w_/5,w_/6,3,8,h_,h_+R.uniform(2,5),BM[0],0);o.location=(x,d,0)
# --- gün batımı göğü
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;L=nt.links;bg=nt.nodes['Background'];c=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,math.radians(float(os.environ.get('RZ','40'))));L.new(c.outputs['Generated'],mp.inputs[0]);e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(K+'ph/kloofendal_48d_partly_cloudy_puresky.hdr');L.new(mp.outputs[0],e.inputs[0]);s=nt.nodes.new('ShaderNodeSeparateXYZ');L.new(c.outputs['Generated'],s.inputs[0]);cr=nt.nodes.new('ShaderNodeValToRGB');L.new(s.outputs[2],cr.inputs[0]);E=cr.color_ramp.elements;E[0].position=.0;E[0].color=(1.6,.62,.24,1);E[1].position=.62;E[1].color=(.72,.55,.66,1);q=E.new(.16);q.color=(1.6,.72,.36,1);q=E.new(.34);q.color=(1.25,.68,.52,1)
mu=nt.nodes.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;L.new(e.outputs[0],mu.inputs[6]);L.new(cr.outputs[0],mu.inputs[7]);L.new(mu.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=float(os.environ.get('GK','1.15'))
l=bpy.data.lights.new('g','SUN');l.energy=5;l.angle=math.radians(.8);l.color=(1,.62,.34);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-.80,-.62,.30))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cek((-1.9,-12.2,1.35),(.25,0,3.75),float(os.environ.get('FOV','41')),float(os.environ.get('EX','.0')),9,12.2)
D=oku();D,M=yapistir(D,[(x0,-.10,z1),(x1,-.10,z1),(x1,-.10,z0),(x0,-.10,z0)],A,OUT);yaz(D)
