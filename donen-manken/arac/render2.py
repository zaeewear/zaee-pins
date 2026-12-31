import bpy,numpy as np,sys,math,os
from mathutils import Vector,Matrix
A=dict(a.split('=') for a in sys.argv[1:] if '=' in a)
SC=float(A.get('sc',1));SPP=int(A.get('spp',10));N=int(A.get('n',160));fr=[int(x) for x in A.get('f','0').split(',')];OUT=A.get('out','k')
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def nodes(m): m.use_nodes=True;return m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
def mat(n,c,r,me=0):
    m=bpy.data.materials.new(n);nd,ln,b=nodes(m);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=me;return m
def mk(n,V,F,m,par=None):
    me=bpy.data.meshes.new(n);me.from_pydata(np.asarray(V).tolist(),[],F);me.shade_smooth();me.materials.append(m);o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def durus(P):
    '''kiz durusu: agirlik sol bacakta (+x), kalca yana, sag diz kirik ve onde, omuz hafif ters egik'''
    P=np.asarray(P,float).copy();x,y,z=P.T.copy()
    # sag bacak (x<0): one adim + diz bukuk
    r=ss(-x,-.015,.06)*(1-ss(z,.62,1.0));k=np.interp(z,[0,.12,.55,.8,1.0],[1,1,1,.55,0])
    y2=y-.030*r*np.exp(-((z-.55)/.26)**2)-.045*r*k;x2=x+.035*r*np.exp(-((z-.52)/.25)**2)
    # kalca kaymasi
    d=.072*ss(z,.12,.90)*(1-.62*ss(z,1.05,1.55));x2=x2+d
    # kalca ve omuz egimi
    z2=z+x*(.100*ss(z,.70,.98)*(1-ss(z,1.08,1.40))-.070*ss(z,1.20,1.55))
    # hafif omuz donusu + bas egimi
    a=.10*ss(z,1.0,1.5);c,s=np.cos(a),np.sin(a);x3=x2-d;X=c*x3-s*y2+d;Y=s*x3+c*y2
    h=ss(z,1.68,1.86)*.075;zz=z2-1.72;X2=X+h*zz;Z2=z2-h*(X-d)
    return np.stack([X2,Y,Z2],1)
def figur(f,x,ol,poz):
    with bpy.data.libraries.load(os.path.abspath(f)) as (a,b): b.objects=a.objects
    for im in bpy.data.images:
        p=im.filepath;q=os.path.basename(p)
        if q[:2] in ('a_','h_','p_') and 'yarim' not in p: im.filepath=os.path.abspath('yarim/'+('kiz/' if '/kiz/' in p else '')+q);im.reload()
    ob=[o for o in b.objects if o and (not o.name.startswith('sac') or 'sac' in A)];[sc.collection.objects.link(o) for o in ob];rt=[o for o in ob if o.type=='EMPTY'][0]
    if poz:
        done=set()
        for o in ob:
            if o.type=='EMPTY': continue
            if o.type=='MESH' and o.scale[0]<.5:
                p=np.array(o.location);o.location=durus(p[None])[0];continue
            if o.data.name in done: continue
            done.add(o.data.name)
            if o.type=='MESH':
                v=np.zeros(len(o.data.vertices)*3,'f4');o.data.vertices.foreach_get('co',v);o.data.vertices.foreach_set('co',durus(v.reshape(-1,3)).astype('f4').ravel());o.data.update()
            else:
                for sp in o.data.splines:
                    for q in sp.points: q.co=(*durus(np.array(q.co[:3])[None])[0],1)
    rt.location=(x,0,0);rt.scale=(ol,)*3;return rt
XG=float(A.get('xg',.43))
E_=figur('erkek_p.blend',-XG,1,False);K_=figur('kiz/kiz_p.blend',XG,.90,True);roots=[E_,K_]
bg=bpy.data.materials.new('fon');nd,ln,b=nodes(bg);b.inputs['Base Color'].default_value=(.36,.36,.375,1);b.inputs['Roughness'].default_value=.9;b.inputs['Specular IOR Level'].default_value=.1
V=[];n=40;prof=[(-8,0)]+[(1.6+1.6*math.sin(a),1.6-1.6*math.cos(a)) for a in np.linspace(0,math.pi/2,n)]+[(3.2,9)]
for y,z in prof: V+=[(-12,y,z),(12,y,z)]
mk('fon',V,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(len(prof)-1)],bg)
# donen logo
from PIL import Image as I
lr=bpy.data.objects.new('lr',None);sc.collection.objects.link(lr);lr.location=(0,0,2.36)
polys=[[(14,17),(232,17),(232,61),(81,192),(262,192),(337,17),(384,17),(460,192),(724,192),(724,235),(432,235),(360,71),(289,235),(14,235),(14,192),(166,61),(14,61)],[(506,17),(986,17),(986,61),(506,61)],[(506,104),(724,104),(724,148),(506,148)],[(768,104),(986,104),(986,148),(768,148)],[(768,192),(986,192),(986,235),(768,235)]]
cu=bpy.data.curves.new('logo','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.013;cu.bevel_depth=.0022;cu.bevel_resolution=3;k=.46/972
for p in polys:
    sl=cu.splines.new('POLY');sl.points.add(len(p)-1);sl.use_cyclic_u=True
    for i,(x,y) in enumerate(p): sl.points[i].co=((x-500)*k,-(y-126)*k,0,1)
lo=bpy.data.objects.new('logo',cu);sc.collection.objects.link(lo);cu.materials.append(mat('lg',(.055,.055,.06),.16,1));lo.parent=lr;lo.rotation_euler=(math.pi/2,0,0)
# isik
def area(p,t,sx,sy,e,c=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
K=float(A.get('k',1))
area((-3.0,-3.2,3.4),(0,0,1.2),1.6,2.6,165*K);area((3.4,-1.6,2.2),(0,0,1.1),.9,3.0,120*K);area((-2.6,1.5,2.6),(0,0,1.3),.7,2.6,110*K);area((2.4,1.5,3.0),(0,0,1.4),.8,2.2,100*K);area((0,-1.0,5.2),(0,.6,0),4,3,130*K)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.82,.86,1);w.node_tree.nodes['Background'].inputs[1].default_value=.28
c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));c.data.lens=85;c.data.sensor_fit='VERTICAL';c.data.sensor_height=36;sc.collection.objects.link(c);sc.camera=c
tz=float(A.get('tz',1.14));D=float(A.get('d',7.9));c.location=(0,-D,1.32);c.rotation_euler=(Vector((0,0,tz))-Vector(c.location)).to_track_quat('-Z','Y').to_euler()
r=sc.render;r.engine='CYCLES';y=sc.cycles;y.samples=SPP;y.use_adaptive_sampling=True;y.adaptive_threshold=.03;y.use_denoising=True;y.denoiser='OPENIMAGEDENOISE';y.denoising_prefilter='FAST';y.max_bounces=5;y.diffuse_bounces=2;y.glossy_bounces=3;y.transmission_bounces=0;y.caustics_reflective=False;y.caustics_refractive=False;y.sample_clamp_indirect=3;y.seed=1
r.use_persistent_data=True;r.resolution_x=int(1080*SC);r.resolution_y=int(1920*SC);r.threads_mode='AUTO'
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=float(A.get('e',0))
os.makedirs(OUT,exist_ok=True)
for f in fr if A.get('all') is None else range(int(A['all'].split('-')[0]),int(A['all'].split('-')[1])):
    p=f'{OUT}/{f:04}.png'
    if os.path.exists(p) and 'all' in A: continue
    a=-2*math.pi*f/N;E_.rotation_euler.z=a;K_.rotation_euler.z=a;lr.rotation_euler.z=a;r.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
