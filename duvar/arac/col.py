import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from mathutils import Matrix, noise as mn
SL='crop-boy-oversize-astarli-kapusonlu-premium-yagmurluk-ceket'
# ---------- kum: keskin sırtlı tepeler
def sirt(x,y):
    v=Vector((x,y,0));wx=mn.noise(v*.021+Vector((3,1,0)))*9;wy=mn.noise(v*.021+Vector((9,7,0)))*9;h=0
    for f,a,o in((.017,1.,0),(.038,.32,5),(.085,.09,11)):
        n=mn.noise(Vector(((x+wx)*f*.8+o,(y+wy)*f*1.5+o,o)));h+=a*(1-abs(n)*2.1)**1.6 if abs(n)<.476 else 0
    return h
def yer(x,y):
    r=math.hypot(x*.8,y+4);k=min(1,max(0,(r-13)/45));k=k*k*(3-2*k);amp=9*(1+max(0,y-60)/120)
    h=k*amp*max(0,sirt(x,y)-.12)+.16*mn.noise(Vector((x*.16,y*.22,2)))+.05*mn.noise(Vector((x*.6,y*.6,4)))
    h+=.62*math.exp(-((max(0,abs(x-.2)-1.7)/1.3)**2+((y+.55)/1.0)**2))    # levhanın dibine yığılan kum
    return h
def ag(xs,ys):
    nx,ny=len(xs),len(ys);return [(x,y,yer(x,y)) for y in ys for x in xs],[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
m,nt,b=mat('kum');L=nt.links;tc=nt.nodes.new('ShaderNodeTexCoord');wv=nt.nodes.new('ShaderNodeTexWave');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,math.radians(66));L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],wv.inputs['Vector']);wv.inputs['Scale'].default_value=1.35;wv.inputs['Distortion'].default_value=5.5;wv.inputs['Detail'].default_value=2.2;wv.inputs['Detail Scale'].default_value=.55
mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.60,.35,.165,1);mx.inputs[7].default_value=(.76,.50,.27,1);L.new(ramp(nt,noise(nt,.35,7),.3,.7),mx.inputs[0]);h=nt.nodes.new('ShaderNodeHueSaturation');L.new(ramp(nt,noise(nt,260,2),.3,.7,.86,1.12),h.inputs['Value']);L.new(mx.outputs[2],h.inputs['Color']);L.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.92
b1=nt.nodes.new('ShaderNodeBump');b1.inputs['Strength'].default_value=.9;b1.inputs['Distance'].default_value=.028;L.new(wv.outputs[1],b1.inputs['Height']);b2=nt.nodes.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.25;b2.inputs['Distance'].default_value=.004;L.new(noise(nt,150,3),b2.inputs['Height']);L.new(b1.outputs[0],b2.inputs['Normal']);L.new(b2.outputs[0],b.inputs['Normal'])
sp=np.sign;g=np.linspace(-1,1,520);xs=np.sign(g)*(np.abs(g)*13+np.abs(g)**3.2*150);ys=np.r_[-160+142*np.linspace(0,1,120)**.6,(lambda g:-18+g*42+g**3.4*250)(np.linspace(0.003,1,640))]
V,F=ag(xs,ys);gen('kum',V,F,m)
# ---------- levha
f=urun(SL,0);bh=int(f.width*.13);A=Image.new('RGB',(f.width,f.height+bh),(236,226,208));A.paste(f,(0,0));c,al=logo(SL,int(f.width*.30),(58,40,26));A.paste(c,((A.width-c.width)//2,f.height+(bh-c.height)//2),al);A.save('tex/cl_af.png')
w=3.75;h_=w*A.height/A.width;zb=1.15;once=set(sc.collection.objects)
kutu(-w/2-.10,w/2+.10,0,.55,-1.,zb+h_+.10,simple('levha',(.55,.53,.50),.55),.02)
ks=[(-w/2,-.012,zb+h_),(w/2,-.012,zb+h_),(w/2,-.012,zb),(-w/2,-.012,zb)];yuzey(ks[3],ks[2],ks[1],ks[0],isikli('af',K+'tex/cl_af.png',.8),1,1)
M=Matrix.Translation((.55,0,0))@Matrix.Rotation(math.radians(9),4,'Z')
for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
KS=[tuple(M@Vector(p)) for p in ks]
# ---------- krom ZAEE, kuma gömülü
kr,nt,b=mat('krom');b.inputs['Base Color'].default_value=(.012,.050,.24,1);b.inputs['Roughness'].default_value=.28;b.inputs['Coat Weight'].default_value=.7;b.inputs['Coat Roughness'].default_value=.04
PL,o_=logo_cizgi(SL);lw=5.4
for P in PL:
    c=bpy.data.curves.new('h','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.17;c.bevel_depth=.022;c.bevel_resolution=4;p=c.splines.new('POLY');p.points.add(len(P)-1);[setattr(a,'co',(-lw/2+u*lw,o_*lw/2-v*lw,0,1)) for a,(u,v) in zip(p.points,P)];p.use_cyclic_u=True;c.materials.append(kr);o=bpy.data.objects.new('h',c);o.matrix_world=Matrix.Translation((-.75,-4.6,o_*lw/2-.02))@Matrix.Rotation(math.radians(-7),4,'Z')@Matrix.Rotation(math.radians(2.0),4,'Y')@Matrix.Rotation(math.radians(87),4,'X');sc.collection.objects.link(o)
for u in(.60,.845):
    x=-lw/2+u*lw;o=tel([(x,o_*lw/2-.06,-.10),(x,-o_*lw/2+.03,-.10)],.022,kr);o.matrix_world=Matrix.Translation((-.75,-4.6,o_*lw/2-.02))@Matrix.Rotation(math.radians(-7),4,'Z')@Matrix.Rotation(math.radians(2.0),4,'Y')@Matrix.Rotation(math.radians(87),4,'X')
# ---------- gök + alçak güneş
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];c=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(c.outputs['Generated'],s.inputs[0]);cr=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(s.outputs[2],cr.inputs[0]);E=cr.color_ramp.elements;E[0].position=0;E[0].color=(.93,.66,.44,1);E[1].position=.8;E[1].color=(.055,.16,.36,1)
for p_,q in((.08,(.80,.66,.54,1)),(.22,(.40,.52,.60,1)),(.45,(.14,.30,.50,1))):e=E.new(p_);e.color=q
nt.links.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.85
l=bpy.data.lights.new('g','SUN');l.energy=6.;l.color=(1,.72,.44);l.angle=math.radians(.6);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-8,-2.0,2.7))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cx,cy=-1.3,-15.2;cek((cx,cy,yer(cx,cy)+1.75),(.12,0,3.05),35.5,float(os.environ.get('EX','.08')),11,15);sc.camera.data.clip_end=900
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
