# 09 ZAEEAIR: şişme mont kumaşından dikilmiş harfler, Blender kumaş simülasyonu. kullanım: air.py <genişlik> <örnek> <çıktı> <aralık> [x0,x1,y0,y1]
import sys,bpy,numpy as np,mathutils
from shapely.geometry import LineString,Polygon,box
from shapely.ops import unary_union
from shapely import affinity as af,contains_xy
from scipy.spatial import Delaunay,cKDTree
Wp,spp,out,H=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],float(sys.argv[4]);rn=np.random.default_rng(3)
def st(*l,w=.30):return unary_union([LineString(q).buffer(w/2,cap_style='square',join_style='mitre') for q in l])
def rd(p,r=.07):return p.buffer(-r).buffer(2*r,quad_segs=10).buffer(-r,quad_segs=10)
def letter(c,w,h,t=.30):
    x,y=w/2-t/2,h/2-t/2;k=t
    if c=='Z':p=unary_union([st([(-x,y),(x,y)],w=t),st([(-x,-y),(x,-y)],w=t),Polygon([(w/2-t*1.45,h/2-t*.6),(w/2,h/2-t*.6),(-w/2+t*1.45,-h/2+t*.6),(-w/2,-h/2+t*.6)])])
    if c=='A':p=Polygon([(-w/2,-h/2),(-t*.62,h/2),(t*.62,h/2),(w/2,-h/2),(w/2-t*1.06,-h/2),(t*.62,-h/2+t*.95),(-t*.62,-h/2+t*.95),(-w/2+t*1.06,-h/2)]).buffer(0).difference(Polygon([(-t*.36,-h/2+t*1.95),(t*.36,-h/2+t*1.95),(0,h/2-t*1.15)]))
    if c=='E':p=st([(-x,-y),(-x,y)],[(-x,y),(x,y)],[(-x,0),(x-.05,0)],[(-x,-y),(x,-y)],w=t)
    if c=='I':p=st([(0,-y),(0,y)],w=t*1.15)
    if c=='R':
        b=box(-w/2,-h*.06-t*.2,w/2,h/2);b=b.intersection(af.translate(rd(box(-w,-h*.06-t*.2,w/2,h/2),.24),0,0));hole=rd(box(-w/2+t,h*.10,w/2-t*.95,h/2-t*.92),.05)
        p=unary_union([b.difference(hole),box(-w/2,-h/2,-w/2+t,0),Polygon([(-t*.35,-t*.1),(t*.85,-t*.1),(w/2+.02,-h/2),(w/2-t*1.12,-h/2)])])
    return rd(p)
L=[];g=.055
g=.02
ws=[.92,1.02,.86,.86];x=-(sum(ws)+3*g)/2
for c,w in zip('ZAEE',ws):L.append((af.translate(letter(c,w,1.86,.385),x+w/2,.90),0));x+=w+g
ws=[1.36,.62,1.34];x=-(sum(ws)+2*g)/2
for c,w in zip('AIR',ws):L.append((af.translate(letter(c,w,1.62,.50),x+w/2,-.92),0));x+=w+g
V=[];F=[];pin=[];SEAM=[]
for p,_ in L:
    x0,y0,x1,y1=p.bounds;pts=[]
    for r in [p.exterior,*p.interiors]:
        n=int(r.length/(H*.9));pts+=[(r.interpolate(k/n,True).x,r.interpolate(k/n,True).y) for k in range(n)]
    nb=len(pts);nseam=max(2,round((y1-y0)/.40));seams=[y0+(y1-y0)*(k+0.)/nseam for k in range(1,nseam)];sp=[]
    for s in seams:
        q=p.buffer(-H*.7).intersection(LineString([(x0-1,s),(x1+1,s)]))
        for l in getattr(q,'geoms',[q]):
            if l.length>H*2:
                n=int(l.length/(H*.9));sp+=[(l.interpolate(k/n,True).x,s) for k in range(n+1)];SEAM.append((l.coords[0][0],l.coords[-1][0],s))
    pts+=sp;ns=len(pts);gx,gy=np.meshgrid(np.arange(x0,x1,H),np.arange(y0,y1,H*.866));gx=gx+(np.arange(gx.shape[0])%2)[:,None]*H/2;c=np.c_[gx.ravel(),gy.ravel()]+rn.normal(0,H*.07,(gx.size,2))
    q=p.buffer(-H*.55);c=c[contains_xy(q,c[:,0],c[:,1])];d,_i=cKDTree(pts).query(c);c=c[d>H*.55];P=np.r_[np.array(pts),c];tr=Delaunay(P).simplices;m=P[tr].mean(1);tr=tr[contains_xy(p,m[:,0],m[:,1])]
    e1=P[tr[:,1]]-P[tr[:,0]];e2=P[tr[:,2]]-P[tr[:,0]];ar=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0];tr=tr[abs(ar)>1e-7];ar=ar[abs(ar)>1e-7];tr[ar<0]=tr[ar<0][:,::-1]
    b=len(V);n=len(P);back=np.arange(n);nn=n
    for i in range(ns,n):back[i]=nn;nn+=1
    V+= [(a[0],a[1],.012 if i>=ns else 0) for i,a in enumerate(P)]+[(a[0],a[1],-.012) for a in P[ns:]];F+=(tr+b).tolist()+(back[tr][:,::-1]+b).tolist();SEAMi=(b+nb,b+ns)
print(len(V),'nokta')
import os
CF=out+'.npz'
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;me=bpy.data.meshes.new('air');me.from_pydata(V,[],F);me.update();o=bpy.data.objects.new('air',me);sc.collection.objects.link(o);bpy.context.view_layer.objects.active=o
sc.use_gravity=False;md=o.modifiers.new('c','CLOTH');s=md.settings;s.quality=6;s.mass=.10;s.tension_stiffness=30;s.compression_stiffness=6;s.shear_stiffness=6;s.bending_stiffness=.003;s.use_pressure=True;s.uniform_pressure_force=16;s.shrink_min=-.20;s.air_damping=2;s.tension_damping=12;s.compression_damping=12;s.shear_damping=8;md.collision_settings.use_collision=False
FR=50;md.point_cache.frame_start=1;md.point_cache.frame_end=FR;sc.frame_end=FR
for f in range(1,FR+1):sc.frame_set(f)
dg=bpy.context.evaluated_depsgraph_get();m2=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o)
v=np.zeros(len(m2.vertices)*3);m2.vertices.foreach_get('co',v);v=v.reshape(-1,3);print('kalınlık',v.min(0),v.max(0));np.save(out+'.npy',v)
o=bpy.data.objects.new('a',m2);sc.collection.objects.link(o);m2.polygons.foreach_set('use_smooth',np.ones(len(m2.polygons),bool));sm=o.modifiers.new('s','SMOOTH');sm.factor=.5;sm.iterations=2;ss=o.modifiers.new('u','SUBSURF');ss.levels=ss.render_levels=1;o.location.z=-v[:,2].min()*.92
def mat(n,c,r,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r
    for a,b in k.items():p.inputs[a].default_value=b
    return m,m.node_tree,p
m,_,_=mat('naylon',(.006,.022,.20),.33,**{'Coat Weight':.35,'Coat Roughness':.16,'Sheen Weight':.15,'Specular IOR Level':.6});m2.materials.clear();m2.materials.append(m)
g,nt,p=mat('zemin',(.66,.60,.50),.9);nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=90;nz.inputs['Detail'].default_value=6;bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.15;bp.inputs['Distance'].default_value=.01;nt.links.new(nz.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],p.inputs['Normal'])
bpy.ops.mesh.primitive_plane_add(size=30);bpy.context.object.data.materials.append(g)
def area(loc,to,sx,sy,e,c):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=c;q=bpy.data.objects.new('a',l);sc.collection.objects.link(q);q.location=loc;q.rotation_euler=(mathutils.Vector(to)-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-3.6,3.8,4.2),(0,0,0),1.6,1.6,330,(1,.96,.9));area((3.8,-.5,3.),(0,0,0),.6,4.5,70,(.86,.92,1));area((-1,-4.4,2.6),(0,-.6,0),4,.5,50,(1,.95,.9));area((.6,4.6,2.2),(0,.4,0),4,.4,60,(1,1,1))
wo=bpy.data.worlds.new('w');sc.world=wo;wo.use_nodes=True;q=wo.node_tree.nodes['Background'];q.inputs[0].default_value=(.8,.86,1,1);q.inputs[1].default_value=.16
V3=mathutils.Vector;cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.lens=75;cam.sensor_fit='HORIZONTAL';cam.sensor_width=36;loc=V3((0,-.7,8.6));to=V3((0,-.06,0));f=(to-loc).normalized();rt=f.cross(V3((0,1,0))).normalized();up=rt.cross(f)
co.matrix_world=mathutils.Matrix.Translation(loc)@mathutils.Matrix((rt,up,-f)).transposed().to_4x4()
R=sc.render;R.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6;R.resolution_x=Wp;R.resolution_y=Wp*3//2;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35;R.filepath=out
if len(sys.argv)>5:a=[float(v) for v in sys.argv[5].split(',')];R.use_border=True;R.use_crop_to_border=True;R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=a
bpy.ops.render.render(write_still=True)
