import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw
R=random.Random(15);rng=np.random.default_rng(15);SL='arch-baskili-oversize-parcali-premium-tisort'
f=urun(SL,0);w,h=f.size;bh=int(w*.24);A=Image.new('RGB',(w,h+bh),(40,58,150));A.paste(f,(0,0));c,a=logo(SL,int(w*.50),(246,244,238));A.paste(c,((w-c.width)//2,h+(bh-c.height)//2),a);A.save('tex/saha.png')
# --- zemin: boyalı asfalt
S=4096;W_=12.;C=Image.new('RGB',(S,S),(22,98,104));d=ImageDraw.Draw(C);P=lambda x,y:((x+6)/W_*S,(-y)/W_*S)
hx=1.5;lw=int(.05/W_*S)
def dik(x0,y0,x1,y1,**k):d.rectangle((*P(x0,y0),*P(x1,y1)),**k)
def yay(cx,cy,r,**k):a=P(cx-r,cy+r);b=P(cx+r,cy-r);d.ellipse((*a,*b),**k)
yay(hx,-1.6,6.2,fill=(203,84,36),outline=(236,233,224),width=lw);dik(hx-1.85,-.9,hx+1.85,-6.4,fill=(228,166,52),outline=(236,233,224),width=lw);yay(hx,-6.4,1.8,fill=(22,98,104),outline=(236,233,224),width=lw);dik(-6,-.9,6,-.95,fill=(236,233,224));dik(-6,-.0,6,-.9,fill=(22,98,104))
q=np.array(C).astype('f4');n=cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(1024,1024)).astype('f4'),(0,0),6)*18,(S,S));n2=cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(2048,2048)).astype('f4'),(0,0),1.3)*4,(S,S));as_=np.array((92,90,86),'f4');m_=(np.clip((n*.5+n2*.8-1.75)*2.2,0,1)*.8)[...,None];q=q*(1+.035*n[...,None])*(1-m_)+as_*m_;Image.fromarray(np.uint8(np.clip(q,0,255))).save('tex/saha-z.png')
m=kaplama('saha','asphalt_02',2.1,(.1,.2),0,1.,1.,.45);nt=m.node_tree;b=nt.nodes['Principled BSDF'];l0=b.inputs['Base Color'].links[0].from_socket;tx=nt.nodes.new('ShaderNodeTexImage');tx.image=bpy.data.images.load(K+'tex/saha-z.png');uv=nt.nodes.new('ShaderNodeUVMap');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/W_,)*3;nt.links.new(uv.outputs[0],mp.inputs[0]);nt.links.new(mp.outputs[0],tx.inputs[0])
g=nt.nodes.new('ShaderNodeRGBToBW');nt.links.new(l0,g.inputs[0]);mr=ramp(nt,g.outputs[0],.02,.42,.45,1.35);mx=nt.nodes.new('ShaderNodeVectorMath');mx.operation='SCALE';nt.links.new(tx.outputs[0],mx.inputs[0]);nt.links.new(mr,mx.inputs['Scale']);nt.links.new(mx.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.8
yuzey((-6,-12,0),(6,-12,0),(6,0,0),(-6,0,0),m,12,12)
# --- tel örgü
gl=simple('galv',(.50,.52,.53),.38,.9);pl=simple('tel',(.10,.20,.15),.45);dir_=simple('direk',(.05,.13,.10),.35,.2)
ad=.062;ZT=4.6
for i in range(int(10/ad)):
    x=-5+i*ad;n=int(ZT/ad);tel([(x+ad*.51*(1 if (k+i)%2 else -1),.003*(1 if (k+i)%2 else -1),.05+k*ad) for k in range(n)],.0019,pl)
for x in(-4.15,-1.65,.85,3.35):tel([(x,.035,0),(x,.035,ZT)],.030,dir_)
for z in(.06,2.35,ZT-.02):tel([(-5,.035,z),(5,.035,z)],.021,dir_)
yuzey((-7,0,-.002),(7,0,-.002),(7,3,-.002),(-7,3,-.002),simple('toprak',(.20,.17,.12),.9),1,1);yuzey((-30,3,-.002),(30,3,-.002),(30,30,-.002),(-30,30,-.002),simple('cim',(.09,.16,.045),.9),1,1)
# --- branda: kuşgözleri ve kelepçeler
BW=1.62;BH=BW*A.height/A.width;x0=-1.42;z0=.62;x1,z1=x0+BW,z0+BH;yb=-.020;F=.055
br=simple('branda',(.80,.79,.76),.42)
kutu(x0-F,x1+F,yb+.0006,yb+.0022,z0-F,z1+F,br,0);yuzey((x0,yb,z0),(x1,yb,z0),(x1,yb,z1),(x0,yb,z1),br,1,1)
for i in range(6):
    for z,s in((z1+F*.5,1),(z0-F*.5,-1)):
        X=x0-F*.4+(BW+F*.8)*i/5;t=np.linspace(0,2*np.pi,24,endpoint=False);tel([(X+.011*math.cos(a),yb-.001,z+.011*math.sin(a)) for a in t],.0035,gl,True);tel(egri([(X,yb-.002,z),(X+.004,yb-.012,z+s*.022),(X,yb+.01,z+s*.046),(X-.003,.012,z+s*.02)]),.0022,simple('kelepce',(.01,.01,.01),.4));tel([(X,yb-.010,z+s*.026),(X+.020,yb-.045,z+s*.045)],.0016,bpy.data.materials['kelepce'])
for i in range(1,7):
    for x in(x0-F*.5,x1+F*.5):Z=z0+(BH)*i/7;t=np.linspace(0,2*np.pi,24,endpoint=False);tel([(x+.011*math.cos(a),yb-.001,Z+.011*math.sin(a)) for a in t],.0035,gl,True)
# --- pota
px,py=hx,-.42;gri=simple('potadirek',(.035,.04,.05),.35,.2);tel([(px,py,0),(px,py,3.55)],.075,gri);kutu(px-.16,px+.16,py-.16,py+.16,0,.025,gri)
for s in(-.28,.28):
    tel([(px,py,3.45),(px+s,-1.42,3.62)],.028,gri);tel([(px,py,2.95),(px+s,-1.42,3.10)],.028,gri)
pb=simple('pano',(.80,.80,.78),.3);bw,b0,b1,by=1.32,2.90,3.85,-1.46;kutu(px-bw/2,px+bw/2,by-.02,by+.02,b0,b1,pb,.012);ko=simple('turuncu',(.62,.10,.018),.35);bl=simple('mavi',(.02,.035,.22),.35)
def cer(a,b_,c_,d_,k,m):
    for q in((a,b_,c_,c_+k),(a,b_,d_-k,d_),(a,a+k,c_+k,d_-k),(b_-k,b_,c_+k,d_-k)):kutu(q[0],q[1],by-.0225,by-.0195,q[2],q[3],m,0)
cer(px-bw/2+.02,px+bw/2-.02,b0+.02,b1-.02,.045,bl);cer(px-.28,px+.28,b0+.16,b0+.56,.040,ko)
rc=(px,by-.02-.15-.228,3.05);t=np.linspace(0,2*np.pi,64,endpoint=False);tel([(rc[0]+.228*math.cos(a),rc[1]+.228*math.sin(a),rc[2]) for a in t],.0095,ko,True);kutu(px-.08,px+.08,by-.18,by-.02,3.03,3.055,ko,.004);kutu(px-.09,px+.09,by-.03,by-.02,2.95,3.07,ko,.004)
ip=simple('file',(.78,.77,.74),.8);nn=12;kat=[(3.04,.226),(2.95,.200),(2.86,.172),(2.77,.150),(2.68,.142),(2.60,.150)]
for i in range(nn):
    for s in(-1,1):tel(egri([(rc[0]+r*math.cos((i+s*k*.5)/nn*2*math.pi),rc[1]+r*math.sin((i+s*k*.5)/nn*2*math.pi),z) for k,(z,r) in enumerate(kat)],5),.0034,ip)
# --- top
TR=.121;tx_,ty=.42,-3.05;m,nt,b=mat('top');b.inputs['Base Color'].default_value=(.50,.135,.028,1);b.inputs['Roughness'].default_value=.55;c_=nt.nodes.new('ShaderNodeTexCoord');v=nt.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=230;nt.links.new(c_.outputs['Object'],v.inputs['Vector']);bu=nt.nodes.new('ShaderNodeBump');bu.invert=True;bu.inputs['Strength'].default_value=.6;bu.inputs['Distance'].default_value=.0012;nt.links.new(v.outputs['Distance'],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
bpy.ops.mesh.primitive_uv_sphere_add(radius=TR,segments=96,ring_count=48);T=bpy.context.object;T.data.materials.append(m);[setattr(p,'use_smooth',True) for p in T.data.polygons]
si=simple('dikis',(.012,.011,.010),.6);t=np.linspace(0,2*np.pi,120,endpoint=False);r=TR-.0008;G=[[(r*math.cos(a),r*math.sin(a),0) for a in t],[(0,r*math.cos(a),r*math.sin(a)) for a in t]]
for s in(-1,1):G.append([tuple(r*np.array(v)/np.linalg.norm(v)) for v in [(s*(.62+.36*math.cos(2*a)),.72*math.cos(a),.72*math.sin(a)) for a in t]])
E=(math.radians(28),math.radians(24),math.radians(20))
for q in G:o=tel(q,.0024,si,True);o.location=(tx_,ty,TR);o.rotation_euler=E
T.location=(tx_,ty,TR);T.rotation_euler=E
# --- arkada tuğla bina ve ağaçlar
bn=kaplama('bina','brick_wall_001',2.2,(.1,.1),.75,1.25,1,0);yuzey((-22,17,0),(22,17,0),(22,17,13),(-22,17,13),bn,44,13);cm=simple('pencere',(.03,.045,.06),.12);de=simple('denizlik',(.62,.58,.50),.7)
for i in range(-7,8):
    for j in range(4):x=i*2.7;z=1.2+j*3.1;kutu(x-.55,x+.55,16.93,17,z,z+1.75,cm,0);kutu(x-.66,x+.66,16.84,17,z-.14,z,de,0);kutu(x-.62,x+.62,16.90,17,z+1.75,z+1.95,de,0);kutu(x-.03,x+.03,16.9,16.95,z,z+1.75,de,0);kutu(x-.55,x+.55,16.9,16.95,z+.85,z+.90,de,0)
ga=simple('govde',(.10,.07,.045),.9)
def agac(x,y,h,r,n=5200):
    tel(egri([(x,y,0),(x+.08,y,h*.35),(x-.05,y+.1,h*.7)]),.13,ga);V=[];Fc=[]
    K_=[(x+R.gauss(0,r*.5),y+R.gauss(0,r*.5),h+R.gauss(0,r*.38),R.uniform(.45,.8)*r*.62) for _ in range(16)]
    for a_ in K_[:9]:tel(egri([(x-.05,y+.1,h*.55),(x+(a_[0]-x)*.5,y+(a_[1]-y)*.5,h*.75),a_[:3]]),.035,ga)
    for i in range(n):
        k=R.choice(K_);d_=rng.normal(0,1,3);d_/=np.linalg.norm(d_);p=np.array(k[:3])+d_*k[3]*R.uniform(.55,1)**.5;u=rng.normal(0,1,3);u/=np.linalg.norm(u);v=np.cross(u,rng.normal(0,1,3));v/=np.linalg.norm(v);s=R.uniform(.045,.085);b_=len(V);V+=[p-u*s,p+v*s*.45,p+u*s,p-v*s*.45];Fc.append((b_,b_+1,b_+2,b_+3))
    m=R.choice(LM);gen('yaprak',V,Fc,m,None,False)
LM=[]
for c in((.10,.21,.035),(.15,.25,.04),(.07,.16,.035)):
    m=simple('yaprak',c,.5);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Transmission Weight'].default_value=0;b.inputs['Subsurface Weight'].default_value=0;LM.append(m)
for x,y,h,r in((-4.4,4.5,3.6,1.7),(-1.2,7.5,4.0,1.9),(3.3,6.0,3.8,1.8),(6.2,8.5,4.4,2.2),(-7.6,8.0,4.5,2.3)):agac(x,y,h,r)
agac(-6.4,-6.6,5.2,1.8,3800)   # gölgesi sahaya düşen ağaç (kadraj dışında)
# --- güneş ve gök
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];c=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,math.radians(float(os.environ.get('RZ','5'))));nt.links.new(c.outputs['Generated'],mp.inputs[0]);e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(K+'ph/kloofendal_48d_partly_cloudy_puresky.hdr');nt.links.new(mp.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1.15
l=bpy.data.lights.new('g','SUN');l.energy=5.5;l.angle=math.radians(.6);l.color=(1,.90,.74);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-.62,-.62,.62))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cek((.62,-6.3,.42),(.12,0,1.98),43,float(os.environ.get('EX','-.42')),8,5.6)
D=oku();D,_=yapistir(D,[(x0,yb,z1),(x1,yb,z1),(x1,yb,z0),(x0,yb,z0)],A,OUT);yaz(D)
