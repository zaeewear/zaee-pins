import bpy,math,random,sys
from mathutils import Vector,noise
import numpy as np
W0,H0,SPP,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
import os;S=os.path.join(os.getcwd(),'tex')+'/'
random.seed(4);bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;return m,nt,nt.nodes.get('Principled BSDF')
def obj(n,v,f,m,uv=None,smooth=True):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.materials.append(m)
    if uv:
        l=me.uv_layers.new()
        for lp in me.loops:l.data[lp.index].uv=uv[lp.vertex_index]
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(f))
    me.update();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
# ---- steel wall
def steel():
    m,nt,b=mat('steel');N=nt.nodes;L=nt.links
    b.inputs['Metallic'].default_value=1
    tc=N.new('ShaderNodeTexCoord');
    def nz(scale,sx,sy,det=4):
        mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sx,sy,1);L.new(tc.outputs['Object'],mp.inputs[0])
        t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=det;L.new(mp.outputs[0],t.inputs['Vector']);return t.outputs[0]
    def rng(x,a,c):
        r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=a;r.inputs[4].default_value=c;L.new(x,r.inputs[0]);return r.outputs[0]
    cl=nz(3,1,1,8);br=nz(30,1,40);fine=nz(900,1,1,2)
    r1=rng(cl,.36,.5);r2=rng(br,-.03,.03);ad=N.new('ShaderNodeMath');L.new(r1,ad.inputs[0]);L.new(r2,ad.inputs[1]);L.new(ad.outputs[0],b.inputs['Roughness'])
    cr=N.new('ShaderNodeMix');cr.data_type='RGBA';L.new(rng(nz(5,1,.6,10),0,1),cr.inputs['Factor']);cr.inputs['A'].default_value=(.40,.415,.42,1);cr.inputs['B'].default_value=(.50,.51,.51,1);L.new(cr.outputs['Result'],b.inputs['Base Color'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.06;bp.inputs['Distance'].default_value=.0006;L.new(fine,bp.inputs['Height'])
    b2=N.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.25;b2.inputs['Distance'].default_value=.004;L.new(nz(2.2,1,1,1),b2.inputs['Height']);L.new(bp.outputs[0],b2.inputs['Normal']);L.new(b2.outputs[0],b.inputs['Normal'])
    return m
ST=steel();dk,_,b=mat('dark');b.inputs['Base Color'].default_value=(.01,.01,.01,1)
def box(x0,x1,y0,y1,z0,z1,m,bev=.0015):
    v=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)]
    o=obj('box',v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,smooth=False)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    return o
g=.0022;sx=.045;sy=-.06
for a,b_,c,d in[(-1.2,sx,sy,1.2),(sx+g,1.2,sy,1.2),(-1.2,sx,-1.2,sy-g),(sx+g,1.2,-1.2,sy-g)]:box(a,b_,c,d,-.02,random.uniform(-.0006,0),ST)
box(-1.2,1.2,-1.2,1.2,-.05,-.03,dk,0)
def cyl(x,y,z,r,h,m,seg=40):
    bpy.ops.mesh.primitive_cylinder_add(vertices=seg,radius=r,depth=h,location=(x,y,z+h/2));o=bpy.context.object;o.data.materials.append(m)
    q=o.modifiers.new('b','BEVEL');q.width=min(r,h)*.18;q.segments=3;q.limit_method='ANGLE'
    o.data.polygons.foreach_set('use_smooth',[len(p.vertices)==4 for p in o.data.polygons]);return o
for i in range(14):cyl(sx+.022,-.55+i*.1+.01,-.0004,.0033,.0006,dk)
# ---- paper
def img(n,m,nt,b,alpha=False):
    t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(S+n+'.png');t.interpolation='Cubic';t.extension='EXTEND';nt.links.new(t.outputs[0],b.inputs['Base Color'])
    if alpha:nt.links.new(t.outputs[1],b.inputs['Alpha'])
    return t
def bump(nt,b,scale,st,dist):
    t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=3
    c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],t.inputs['Vector'])
    p=nt.nodes.new('ShaderNodeBump');p.inputs['Strength'].default_value=st;p.inputs['Distance'].default_value=dist;nt.links.new(t.outputs[0],p.inputs['Height']);nt.links.new(p.outputs[0],b.inputs['Normal'])
def pmat(n,rough=.62,alpha=False,sp=.35):
    m,nt,b=mat(n);img(n,m,nt,b,alpha);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=sp;return m,nt,b
def grid(n,x,y,w,h,rot,zf,m,nx=48,ny=36):
    v=[];uv=[];c,s=math.cos(rot),math.sin(rot)
    for j in range(ny+1):
        for i in range(nx+1):
            u,t=i/nx,j/ny;px,py=(u-.5)*w,(t-.5)*h
            v.append((x+px*c-py*s,y+px*s+py*c,zf(u,t,px,py)));uv.append((u,t))
    return obj(n,v,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],m,uv)
mg,_,b=mat('mag');b.inputs['Metallic'].default_value=1;b.inputs['Base Color'].default_value=(.72,.71,.69,1);b.inputs['Roughness'].default_value=.2
def paper(n,x,y,w,h,rot=0,pins=(1,1,1,1),z=.0008,mags=True):
    rot=math.radians(rot);m,nt,b=pmat(n);bump(nt,b,350,.12,.0004)
    P=[(.028,.965),(.972,.965),(.028,.035),(.972,.035)];off=random.random()*99;cu=[random.uniform(.016,.03) for _ in P];ed=[random.uniform(.002,.008) for _ in range(4)]
    def zf(u,t,px,py):
        q=z+.0012*(1+noise.noise(Vector((px*7+off,py*7,0))))
        for k,(a,c) in enumerate(P):
            d=math.hypot((u-a)*w,(t-c)*h)
            if not pins[k]:q+=cu[k]*max(0,1-d/.085)**2
        q+=ed[0]*math.sin(math.pi*u)**2*t**8+ed[1]*math.sin(math.pi*u)**2*(1-t)**8+ed[2]*math.sin(math.pi*t)**2*u**10+ed[3]*math.sin(math.pi*t)**2*(1-u)**10
        for k,(a,c) in enumerate(P):
            if pins[k]:
                d=math.hypot((u-a)*w,(t-c)*h);f=math.exp(-(d/.022)**2);q=q*(1-f)+z*f
        return q
    grid(n,x,y,w,h,rot,zf,m)
    if mags:
        for k,(a,c) in enumerate(P):
            if pins[k]:
                px=(a-.5)*w+random.uniform(-.002,.002);py=(c-.5)*h+random.uniform(-.002,.002)
                cyl(x+px*math.cos(rot)-py*math.sin(rot),y+px*math.sin(rot)+py*math.cos(rot),z,.0036,.0042,mg)
def tape(n,x,y,w,h,rot,z=.0025,k=0):
    m,nt,b=pmat(n,.5,True);bump(nt,b,160,.5,.0008)
    o=random.random()*50
    grid(n,x,y,w,h,math.radians(rot),lambda u,t,px,py:z+.0004*(1+noise.noise(Vector((px*60+o,py*18,1))))+.004*max(0,u-.93)/.07*k,m,60,10)
A,B=.297,.21
X=[-.312,.0,.312]
Y=[.232,.013,-.206]
R=random.uniform
for i in range(9):
    pins=[1,1,1,1]
    if i in(2,):pins[3]=0
    if i in(3,):pins[2]=0
    if i==7:pins[3]=0
    paper('s%d'%i,X[i%3]+R(-.005,.005),Y[i//3]+R(-.003,.003),A,B,R(-1,1),pins,z=.0008+.0004*(i%2))
paper('b0',-.345,-.415,.21,.18,-.6);paper('b1',-.138,-.417,.16,.18,.5,(1,1,1,0));paper('b2',.066,-.415,.21,.18,-.3)
# ---- top row: fabric card, photo
paper('card',-.30,.478,.175,.241,-1.5,(1,1,1,1),mags=False);tape('t3',-.392,.596,.08,.028,42);tape('t4',-.222,.372,.075,.028,-38,z=.004)
paper('photo',-.140,.482,.142,.192,1.2,(1,1,1,1),z=.0016)
def cloth(n,x,y,w,h,rot,z,lift=.006,seg=40):
    m,nt,b=pmat(n,.95,True,.1);b.inputs['Sheen Weight'].default_value=.25;b.inputs['Sheen Roughness'].default_value=.5;bump(nt,b,900,.5,.0006);o=random.random()*90
    e=grid(n,x,y,w,h,math.radians(rot),lambda u,t,px,py:z+.0022*(1+noise.noise(Vector((px*28+o,py*28,0))))+lift*(1-t)**3*(.5+.5*math.sin(u*5+o)),m,seg,seg)
    q=e.modifiers.new('s','SOLIDIFY');q.thickness=.0014;q.offset=1
for n,x,y,r,z in[('c0',-.335,.535,4,.003),('c5',-.322,.528,-7,.0125),('c1',-.262,.545,-5,.003),('c2',-.255,.533,9,.0125),('c3',-.338,.452,-4,.003),('c0',-.327,.443,8,.0125),('c4',-.268,.455,6,.003),('c1',-.258,.446,-8,.0125)]:cloth(n,x,y,.055,.066,r,z)
tape('t2',-.262,.603,.10,.027,3,z=.005)
# ---- stones
GL=[]
for i,(c,r) in enumerate([((.95,.96,1),.04),((.85,.88,.95),.07),((1,.93,.85),.05),((.65,.02,.04),.06),((.05,.12,.7),.06),((.02,.4,.12),.06),((.9,.25,.5),.06)]):
    m,_,b=mat('st%d'%i);b.inputs['Metallic'].default_value=1;b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=1;GL.append(m)
def gem(m):
    v=[];n=8
    for r,z,o in((1,0,0),(1,.18,0),(.80,.48,.5),(.52,.66,0)):
        for k in range(n):a=(k+o)*2*math.pi/n;v.append((r*math.cos(a),r*math.sin(a),z))
    f=[tuple(range(24,32))]
    for k in range(n):
        q=(k+1)%n;f+=[(k,q,8+q,8+k),(8+k,8+q,16+k),(16+k,8+q,16+q),(16+k,16+q,24+q),(16+k,24+q,24+k)]
    me=bpy.data.meshes.new('gem');me.from_pydata(v,[],f);me.materials.append(m);me.update();return me
GM=[gem(m) for m in GL]
def stone(x,y,z,r,k,tilt=.12,any=False):
    o=bpy.data.objects.new('g',GM[k]);o.location=(x,y,z);o.scale=(r,)*3
    o.rotation_euler=(R(0,6.3),R(0,6.3),R(0,6.3)) if any else (R(-tilt,tilt),R(-tilt,tilt),R(0,6.3));sc.collection.objects.link(o)
# stone test: black fleece, six-point star in real stones
cx,cy=.318,.462;cloth('big',cx,cy,.215,.215,-2,.001,0,80)
poly=[]
for k in range(12):
    a=math.pi/2+k*math.pi/6+.05;r=(.088 if k%6==0 else .076) if k%2==0 else .030;poly.append((r*math.cos(a),r*math.sin(a)))
def dist(px,py):
    ins=False;dm=9
    for i in range(12):
        (x1,y1),(x2,y2)=poly[i],poly[i-1]
        if (y1>py)!=(y2>py) and px<(x2-x1)*(py-y1)/(y2-y1)+x1:ins=not ins
        t=max(0,min(1,((px-x1)*(x2-x1)+(py-y1)*(y2-y1))/((x2-x1)**2+(y2-y1)**2)));dm=min(dm,math.hypot(px-x1-t*(x2-x1),py-y1-t*(y2-y1)))
    return dm if ins else -dm
p=.0043;j=0;cnt=0;yy=-.1
while yy<.1:
    xx=-.1+(j%2)*p/2
    while xx<.1:
        d=dist(xx,yy)
        if d>.0012 and random.random()>.012:
            stone(cx+xx+R(-.0002,.0002),cy+yy+R(-.0002,.0002),.0052,.0019,3 if d>.0085 else random.choice((0,0,1)));cnt+=1
        xx+=p
    yy+=p*.866;j+=1
# base layer under star flat enough: small loose stones
for _ in range(9):stone(cx+R(-.095,.095),cy+R(-.1,-.075),.0056,.0019,random.choice((0,3)))
tape('t1',.322,.582,.15,.030,-1.6,z=.006)
# ---- zip bag with loose stones
bx,by,bw,bh=.128,.468,.125,.165
pm,nt,b=mat('poly');b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=.08;b.inputs['IOR'].default_value=1.12;b.inputs['Specular IOR Level'].default_value=.9;b.inputs['Alpha'].default_value=.30;b.inputs['Coat Weight'].default_value=.6;b.inputs['Coat Roughness'].default_value=.06;bump(nt,b,38,.55,.004)
def bag(u,t,px,py):
    f=(1-abs(2*u-1)**6)*(1-abs(2*t-1)**8);return .003+f*(.004+.010*math.exp(-((t-.16)/.17)**2))+.0014*noise.noise(Vector((px*45,py*22,3)))*f
grid('bag',bx,by,bw,bh,.02,bag,pm,70,80)
ln,_,b=mat('zip');b.inputs['Base Color'].default_value=(.75,.78,.8,1);b.inputs['Roughness'].default_value=.25;b.inputs['Alpha'].default_value=.55
for q in(.060,.0575):box(bx-bw/2,bx+bw/2,by+q-.0005,by+q+.0005,.0035,.005,ln,.0003)
for s in(-1,1):box(bx+s*bw/2-.0008,bx+s*bw/2+.0008,by-bh/2,by+bh/2,.002,.0034,ln,.0003)
for _ in range(900):
    u=random.gauss(0,.4)
    if abs(u)>.92:continue
    hh=.040*(1-.65*u*u)*(1+.2*math.sin(u*7));t=random.random()**1.25*hh
    stone(bx+u*bw/2,by-bh/2+.004+t,.002+random.random()*.008*(1-t/hh*.6),random.choice((.0015,.0019,.0023)),random.choices(range(7),(9,6,2,4,2,1,1))[0],any=True)
tape('t0',bx,.560,.128,.031,1.4,z=.006)
# side: colour strip
paper('close',.262,-.413,.142,.176,1.3,(1,1,1,1))
for n,x,y,r in[('c2',.385,-.375,6),('c3',.392,-.435,-5)]:cloth(n,x,y,.062,.07,r,.002);cyl(x,y+.026,.0065,.0036,.0042,mg)
tape('t5',.387,-.484,.125,.028,2,z=.004)
# ---- room & light
rm,_,b=mat('room');b.inputs['Base Color'].default_value=(.42,.41,.39,1);b.inputs['Roughness'].default_value=.9
box(-3,3.2,-1.3,-1.25,-.2,4.5,rm,0);box(3.2,3.25,-1.3,1.9,-.2,4.5,rm,0);box(-3,3.2,1.9,1.95,-.2,4.5,rm,0);box(-3,3.2,-1.3,1.9,4.5,4.55,rm,0)
def area(loc,to,sx_,sy_,e,c):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx_;l.size_y=sy_;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
area((-2.3,.55,1.7),(0,.05,0),1.0,1.7,72,(.93,.97,1));area((1.2,1.75,2.6),(.1,0,0),1.2,.25,9,(1,.93,.84));area((2.6,.2,2.6),(0,0,0),.7,1.1,7,(1,.96,.9))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.12
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
co.location=(.03,-.02,1.5);co.rotation_euler=(math.atan(.063/1.5),math.atan(.022/1.5),math.radians(.6))
c.sensor_fit='VERTICAL';c.sensor_height=24;c.lens=12/math.tan(math.atan(.612/1.5));c.dof.use_dof=False
sc.render.engine='CYCLES';sc.cycles.samples=SPP;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.max_bounces=8;sc.cycles.transparent_max_bounces=16;sc.cycles.sample_clamp_indirect=6;sc.cycles.adaptive_threshold=.02
sc.render.resolution_x=W0;sc.render.resolution_y=H0;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.95
sc.render.filepath=OUT;print('stones',cnt);bpy.ops.render.render(write_still=True)
