# 03 ZAEERA: mimari harfler, sıfırdan çizim. kullanım: era.py <genişlik> <örnek> <çıktı.png>
import sys,bpy,math,mathutils
from shapely.geometry import Polygon,box,Point
from shapely.ops import unary_union as U
Wp,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
lin=lambda h:tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(0,2,4))+(1,)
def mat(n,h,bump=.35):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.92
    c=lin(h);ns=t.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=2.2;ns.inputs['Detail'].default_value=9
    r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7
    r.color_ramp.elements[0].color=tuple(v*.94 for v in c[:3])+(1,);r.color_ramp.elements[1].color=tuple(min(1,v*1.03) for v in c[:3])+(1,)
    g=t.nodes.new('ShaderNodeNewGeometry');t.links.new(g.outputs['Position'],ns.inputs['Vector'])
    t.links.new(ns.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color'])
    n2=t.nodes.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=38;n2.inputs['Detail'].default_value=6
    t.links.new(g.outputs['Position'],n2.inputs['Vector']);bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.012
    t.links.new(n2.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal']);return m
wall=mat('duvar','B2432B');sand=mat('kum','F0C3A0');blue=mat('mavi','1F49C4',.15);deep=mat('koyu','7E2618')
def ext(p,z0,z1,m,dx=0,dy=0,bev=.010):
    for g in(p.geoms if hasattr(p,'geoms') else [p]):
        c=bpy.data.curves.new('h','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=(z1-z0)/2-bev;c.bevel_depth=bev;c.bevel_resolution=2;c.offset=-bev
        for r in[g.exterior,*g.interiors]:
            q=list(r.coords)[:-1];s=c.splines.new('POLY');s.points.add(len(q)-1);s.use_cyclic_u=True
            for i,(x,y) in enumerate(q):s.points[i].co=(x+dx,y+dy,0,1)
        c.materials.append(m);o=bpy.data.objects.new('h',c);o.location=(0,0,(z0+z1)/2);sc.collection.objects.link(o)
def arch(cx,y0,w,h):r=w/2;return U([box(cx-r,y0,cx+r,y0+h-r),Point(cx,y0+h-r).buffer(r,64)])
w,h=1.62,2.55;D=.95
def Z(x,y):
    n=9;t=.46;a,b=t,h-t;st=(b-a)/n
    ext(box(0,h-t,w,h),0,D,sand,x,y);ext(box(0,0,w,t),0,D,sand,x,y)
    run=(w-.62)/(n-1)
    for i in range(n):                                    # diyagonal = merdiven
        ext(box(i*run,a+i*st-.001,i*run+.62,a+(i+1)*st),0,D-.10,sand,x,y,.006)
def A(x,y):
    o=arch(w/2,0,w,h);i=arch(w/2,-.2,.62,1.12+.2);t=arch(w/2,1.42,.62,.70)
    ext(o.difference(U([i,t])),0,D,sand,x,y);ext(arch(w/2,0,.60,1.10),0,.05,blue,x,y,.004)
    for k in range(4):ext(box(w/2-.31,0,w/2+.31,.085*(4-k)),.05+k*.16,.05+(k+1)*.16,sand,x,y,.005)
def E1(x,y):
    t=.44;g=(h-3*t)/2
    ext(U([box(0,0,.50,h),box(0,0,w,t),box(0,h-t,w,h)]).difference(U([box(.20,q,.30,q+.24) for q in(.86,1.42,1.98)])),0,D,sand,x,y);ext(box(.45,t+g,w*.88,2*t+g),0,D*.78,sand,x,y)
def E2(x,y):
    t=.44;g=(h-3*t)/2                                      # dönük köşeli, kemer boşluklu E
    r=g/2
    cut=[U([box(.50+r,t+k*(t+g),w+1,t+k*(t+g)+g),Point(.50+r,t+k*(t+g)+r).buffer(r,64)]) for k in(0,1)]
    ext(box(0,0,w,h).difference(U(cut+[arch(q,h-.31,.10,.19) for q in(.95,1.17,1.39)])),0,D,sand,x,y)
def R(x,y):
    r=.76;cy=h-r
    bowl=U([box(0,h-2*r,w-r,h),Point(w-r,cy).buffer(r,96)]);hole=U([box(.50,cy-.30,w-r,cy+.30),Point(w-r,cy).buffer(.30,64)])
    ext(U([bowl,box(0,0,.50,h)]).difference(hole),0,D,sand,x,y)
    n=6;H=h-2*r                                           # bacak: aşağı inen basamaklar
    for i in range(n):ext(box(.62+i*.092,H*(n-1-i)/n,1.16+i*.092,H*(n-i)/n+.002),0,D-.10,sand,x,y,.006)
def A2(x,y):
    n=7;s=[box(i*.085,i*h/n,w-i*.085,(i+1)*h/n+.001) for i in range(n)]
    p=U(s).difference(U([arch(w/2,-.2,.56,1.02+.2),Point(w/2,1.62).buffer(.22,64)]))
    ext(p,0,D,sand,x,y);ext(arch(w/2,0,.54,1.0),0,.05,blue,x,y,.004)
gx=.30;x0=-(3*w+2*gx)/2;yt=.46;yb=-h-.10
for k,f in enumerate((Z,A,E1)):f(x0+k*(w+gx),yt)
for k,f in enumerate((E2,R,A2)):f(x0+k*(w+gx),yb)
ext(box(-9,-9,9,9),-.4,0,wall)                             # cephe
ext(box(-9,yt-.17,9,yt),-.1,1.22,wall);ext(box(-9,yb-9,9,yb),-.1,1.9,wall)
def ball(x,y,z,r,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=r,location=(x,y,z));o=bpy.context.object;o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=True
ball(x0+w*.80,yb+.20,1.42,.20,blue)
# güneş + gök
l=bpy.data.lights.new('s','SUN');l.energy=4.7;l.angle=math.radians(.6);l.color=(1,.93,.82);o=bpy.data.objects.new('s',l);sc.collection.objects.link(o)
o.rotation_euler=mathutils.Vector((.66,-.70,-.74)).to_track_quat('-Z','Y').to_euler()
wo=bpy.data.worlds.new('w');sc.world=wo;wo.use_nodes=True;b=wo.node_tree.nodes['Background'];b.inputs[0].default_value=(.55,.68,1,1);b.inputs[1].default_value=.55
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
cam.type='ORTHO';cam.sensor_fit='HORIZONTAL';cam.ortho_scale=6.55;d=mathutils.Vector((.20,.27,1)).normalized();t=mathutils.Vector((.02,.20,.5))
co.location=t+d*20;X=mathutils.Vector((0,1,0)).cross(d).normalized();Y=d.cross(X);co.rotation_euler=mathutils.Matrix((X,Y,d)).transposed().to_euler()
r=sc.render;r.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5
r.resolution_x=Wp;r.resolution_y=Wp*3//2;sc.view_settings.view_transform='Standard';r.filepath=out;bpy.ops.render.render(write_still=True)
