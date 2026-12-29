import bpy,numpy as np,sys,math
import os;CWD=os.getcwd()
from poz import POZ;Z=POZ[sys.argv[5]];cx,cy,cw,ch=Z['cam']
inp,W,sam,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
d=np.load(inp);bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;D=bpy.data
me=D.meshes.new('k');me.from_pydata(d['co'].tolist(),[],d['F'].tolist());o=D.objects.new('k',me);sc.collection.objects.link(o)
uv=me.uv_layers.new();uv.data.foreach_set('uv',d['UV'][d['F'].ravel()].ravel());me.polygons.foreach_set('material_index',d['M'].astype(int));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
def mat(name):
    m=D.materials.new(name);m.use_nodes=True;n=m.node_tree;return n,n.nodes['Principled BSDF'] if 'Principled BSDF' in n.nodes else n.nodes.new('ShaderNodeBsdfPrincipled'),m
for g in [q[0] for q in Z['G']]:
    n,b,m=mat(g);t=n.nodes.new('ShaderNodeTexImage');t.image=D.images.load(f'{CWD}/img/{g}.png');t.interpolation='Cubic'
    n.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Specular IOR Level'].default_value=.12
    no=n.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=700;no.inputs['Detail'].default_value=4;bu=n.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.55;bu.inputs['Distance'].default_value=.0016
    tc=n.nodes.new('ShaderNodeTexCoord');n.links.new(tc.outputs['UV'],no.inputs[0]);n.links.new(no.outputs[0],bu.inputs['Height']);n.links.new(bu.outputs[0],b.inputs['Normal'])
    wn=n.nodes.new('ShaderNodeTexNoise');wn.inputs['Scale'].default_value=5.5;wn.inputs['Detail'].default_value=2.5;wn.inputs['Distortion'].default_value=1.6
    mpp=n.nodes.new('ShaderNodeMapping');mpp.inputs['Scale'].default_value=(1.5,.75,1);mpp.inputs['Rotation'].default_value=(0,0,.5 if g in('u22','p42') else -.4);n.links.new(tc.outputs['UV'],mpp.inputs[0]);n.links.new(mpp.outputs[0],wn.inputs[0])
    b2=n.nodes.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.06;b2.inputs['Distance'].default_value=.022;n.links.new(wn.outputs[0],b2.inputs['Height']);n.links.new(b2.outputs[0],bu.inputs['Normal'])
    kn=n.nodes.new('ShaderNodeTexNoise');kn.inputs['Scale'].default_value=95;kn.inputs['Detail'].default_value=5;n.links.new(tc.outputs['UV'],kn.inputs[0])
    b3=n.nodes.new('ShaderNodeBump');b3.inputs['Strength'].default_value=.35;b3.inputs['Distance'].default_value=.0022;n.links.new(kn.outputs[0],b3.inputs['Height']);n.links.new(b2.outputs[0],b3.inputs['Normal']);n.links.new(b3.outputs[0],bu.inputs['Normal'])
    b.inputs['Sheen Weight'].default_value=.12;b.inputs['Sheen Roughness'].default_value=.6
    o.data.materials.append(m)
import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);
if sum(f.normal.z*f.calc_area() for f in bm.faces)<0:bmesh.ops.reverse_faces(bm,faces=bm.faces)
bm.to_mesh(me);bm.free()
for ty,kw in (('SUBSURF',{'levels':1,'render_levels':2}),):
    x=o.modifiers.new(ty,ty);[setattr(x,a,v) for a,v in kw.items()]
bpy.ops.mesh.primitive_plane_add(size=6);fl=bpy.context.object
n,b,m=mat('z');fl.data.materials.append(m);tc=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(2.6,2.6,1);mp.inputs['Rotation'].default_value=(0,0,.5);mp.inputs['Location'].default_value=(.35,.1,0);n.links.new(tc.outputs['UV'],mp.inputs[0])
T={}
for k in ('diff','nor_gl','rough'):
    t=n.nodes.new('ShaderNodeTexImage');t.image=D.images.load(f'{CWD}/ph/concrete_floor_worn_001_{k}.jpg');n.links.new(mp.outputs[0],t.inputs[0]);T[k]=t
    if k!='diff':t.image.colorspace_settings.name='Non-Color'
g=n.nodes.new('ShaderNodeBrightContrast');gm=n.nodes.new('ShaderNodeGamma');gm.inputs[1].default_value=float(os.environ.get('ZEM','.62'));n.links.new(T['diff'].outputs[0],gm.inputs[0]);n.links.new(gm.outputs[0],b.inputs['Base Color'])
n.links.new(T['rough'].outputs[0],b.inputs['Roughness']);nm=n.nodes.new('ShaderNodeNormalMap');n.links.new(T['nor_gl'].outputs[0],nm.inputs[1]);n.links.new(nm.outputs[0],b.inputs['Normal'])
w=D.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground');bg.inputs[0].default_value=(.93,.97,1,1);bg.inputs[1].default_value=float(os.environ.get('GOK','.34'))
def area(loc,size,e,col):
    l=D.lights.new('a','AREA');l.energy=e;l.size=size;l.color=col;q=D.objects.new('a',l);sc.collection.objects.link(q);q.location=loc
    import mathutils;q.rotation_euler=(mathutils.Vector((0,0,0))-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-2.3,1.6,1.75),float(os.environ.get('ISIK','.55')),float(os.environ.get('GUC','136')),(1,.985,.96))
cam=D.cameras.new('c');cam.lens=36*2.3/cw;cam.sensor_width=36;q=D.objects.new('c',cam);sc.collection.objects.link(q);q.location=(cx,cy-.12,2.3);q.rotation_euler=(math.radians(3),0,math.radians(1));sc.camera=q
cam.sensor_fit='HORIZONTAL'
sc.render.engine='CYCLES';sc.cycles.samples=sam;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5
sc.render.resolution_x=W;sc.render.resolution_y=W*5//4;sc.view_settings.view_transform='Standard';sc.render.image_settings.file_format='PNG';sc.render.filepath=f'{CWD}/{out}'
from bpy_extras.object_utils import world_to_camera_view as wc
import mathutils;bpy.context.view_layer.update()
open(out+'.txt','w').write(' '.join('%d,%d'%(v.x*W,(1-v.y)*W*1.25) for v in (wc(sc,q,mathutils.Vector(p)) for p in d['kose'])))
bpy.ops.render.render(write_still=True)
