# kullanım: ren.py <genişlik px> <örnek> <çıktı>
import sys,bpy,numpy as np,math
Wp,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True)
g=np.load('geo.npz');S=int(g['S']);R=float(g['R']);sc=bpy.context.scene
def mat(n,col,rough,metal=1):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;return m
chrome=mat('chrome',(.93,.94,.96),.035);dark=mat('dark',(.62,.64,.68),.09);onyx=mat('onyx',(.004,.004,.005),.05,0);gem=mat('gem',(.97,.98,1),.0)
def mesh(name,V,F,m,smooth=True):
    me=bpy.data.meshes.new(name);F=np.asarray(F,np.int32)
    me.vertices.add(len(V));me.vertices.foreach_set('co',np.asarray(V,'f4').ravel())
    me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel())
    me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,F.shape[1],dtype=np.int32))
    me.update(calc_edges=True)
    me.polygons.foreach_set('use_smooth',np.full(len(F),smooth));me.materials.append(m)
    o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);return o
def field(name,d,h,b,m,zf):
    H,W=d.shape;ys,xs=np.mgrid[:H,:W];gy,gx=np.gradient(d*S);n2=np.maximum(gx*gx+gy*gy,.25);e=np.where(d<0,np.clip(-d*S,0,2)/n2,0);h=np.maximum(h,0);X=b[0]+(xs+.25+gx*e)/S;Y=b[3]-(ys+.25+gy*e)/S
    k=d>-1.45/S;q=k[:-1,:-1]&k[1:,:-1]&k[:-1,1:]&k[1:,1:]
    i=np.arange(H*W).reshape(H,W);F=np.stack([i[:-1,:-1][q],i[1:,:-1][q],i[1:,1:][q],i[:-1,1:][q]],1)
    u,inv=np.unique(F,return_inverse=True);F=inv.reshape(F.shape)
    x,y=X.ravel()[u],Y.ravel()[u];return mesh(name,np.c_[x,y,h.ravel()[u]+zf(x,y)],F,m)
field('word',g['dw'],g['hw'],g['bw'],chrome,lambda x,y:.25-.07*x*x+.012*np.sin(x*9+y*5)*np.cos(y*7))
field('plate',g['dp'],g['hp'],g['bw'],onyx,lambda x,y:.20-.07*x*x)
field('corona',g['dc'],g['hc'],g['bc'],chrome,lambda x,y:-.05*(np.hypot(x,y)-R)+.01*np.sin(8*x+3)*np.cos(6*y))
# oniks kubbe
n,k=128,40;V=[];F=[]
for j in range(k+1):
    r=(R-.10)*j/k
    for i in range(n):
        a=2*math.pi*i/n;V.append((r*math.cos(a),r*math.sin(a),-.10+.16*math.sqrt(max(0,1-(j/k)**2))))
for j in range(k):
    for i in range(n):F.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))
mesh('onyx',V,F,onyx)
def torus(r,t,z,m):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=t,major_segments=360,minor_segments=24,location=(0,0,z));o=bpy.context.object
    for p in o.data.polygons:p.use_smooth=True
    o.data.materials.append(m)
torus(R-.035,.016,.03,chrome);torus(R-.105,.014,.03,chrome)
# pavé taşlar: tabla+taç fasetleri
def gemmesh():
    V=[];F=[]
    for r,z,o in((1,0,0),(.80,.30,.5),(.52,.45,0)):
        for i in range(8):a=2*math.pi*(i+o)/8;V.append((r*math.cos(a),r*math.sin(a),z))
    for q in(0,1):
        for i in range(8):
            a,b=q*8+i,q*8+(i+1)%8;c,d=(q+1)*8+i,(q+1)*8+(i+1)%8
            if q==0:F+=[(a,b,c),(b,d,c)]
            else:F+=[(a,b,d),(a,d,c)]
    me=bpy.data.meshes.new('gem');me.from_pydata(V,[],F+[tuple(range(16,24))]);me.materials.append(gem);return me
gm=gemmesh();rng=np.random.default_rng(4);rm=R-.070;N=int(2*math.pi*rm/.052)
for i in range(N):
    a=2*math.pi*i/N;o=bpy.data.objects.new('g',gm);sc.collection.objects.link(o)
    o.location=(rm*math.cos(a),rm*math.sin(a),.025);o.scale=(.0235,)*3;o.rotation_euler=(rng.normal(0,.16),rng.normal(0,.16),rng.uniform(0,6))
# stüdyo ortamı
h,w=512,1024;v,u=np.mgrid[:h,:w];el=(v/h-.5)*180;az=(u/w-.5)*360
E=np.full((h,w),.012)
def box(a0,a1,e0,e1,I,s=2.5):
    f=lambda x,a,b:1/(1+np.exp(-(x-a)/s))*1/(1+np.exp((x-b)/s))
    global E;E=E+I*f(az,a0,a1)*f(el,e0,e1)
exec(open('env.py').read())
im=bpy.data.images.new('env',w,h,float_buffer=True);im.colorspace_settings.name='Non-Color'
P=np.ones((h,w,4),'f4');P[...,0]=E*.97;P[...,1]=E*.985;P[...,2]=E*1.03;im.pixels.foreach_set(P.ravel());im.update()
wo=bpy.data.worlds.new('w');sc.world=wo;wo.use_nodes=True;nt=wo.node_tree
t=nt.nodes.new('ShaderNodeTexEnvironment');t.image=im;nt.links.new(t.outputs[0],nt.nodes['Background'].inputs[0])
tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(math.radians(-90),0,0)
nt.links.new(tc.outputs['Generated'],mp.inputs[0]);nt.links.new(mp.outputs[0],t.inputs[0])
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
cam.lens=85;cam.sensor_fit='HORIZONTAL';cam.sensor_width=36;dist=4.0*85/36;co.location=(0,0,dist+.2)
r=sc.render;r.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6
r.resolution_x=Wp;r.resolution_y=int(Wp*4.0/4.0);r.film_transparent=True;r.image_settings.color_mode='RGBA';r.image_settings.color_depth='16'
sc.view_settings.view_transform='Standard';r.filepath=out;bpy.ops.render.render(write_still=True)
