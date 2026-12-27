# kullanım: town3d.py <genişlik> <örnek> <çıktı.png>
import sys,bpy,numpy as np,math,cv2
from scipy.ndimage import gaussian_filter as gf
SP='/tmp/claude-0/s/162512435947/scratchpad/'
Wp,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;g=np.load(SP+'town.npz');S=int(g['S']);b=g['B'];r=np.random.default_rng(3)
def mat(n,col,rough,metal=0,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    for a,v in k.items():p.inputs[a].default_value=v
    return m,p
chrome,_=mat('krom',(.90,.91,.93),.05,1)
candy,cp=mat('candy',(.27,.002,.010),.30,.85,**{'Coat Weight':1.,'Coat Roughness':.02,'Coat IOR':1.6})
nt=candy.node_tree;vo=nt.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=260;gm=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(gm.outputs['Position'],vo.inputs['Vector'])
bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.28;bp.inputs['Distance'].default_value=.004;nt.links.new(vo.outputs['Color'],bp.inputs['Height']);nt.links.new(bp.outputs[0],cp.inputs['Normal'])   # metalik pul
black,_=mat('siyah',(.006,.005,.006),.22,0,**{'Coat Weight':.6,'Coat Roughness':.08})
OB=[]
import json;from shapely.geometry import Polygon
PL=json.load(open(SP+'town.json'))
def poly(rs):
    p=Polygon(rs[0]);
    for q in rs[1:]:p=p.difference(Polygon(q))
    return p.buffer(0)
def solid(name,p,z0,h,bev,m,res=10):
    """p sınırını dış kenar alan, yuvarlak pahlı katı"""
    p=p.buffer(-bev-.008,quad_segs=24).buffer(.008,quad_segs=10).simplify(.0002)      # iç hattan dışa doğru pah: köşe kendini kesmez
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=max(h/2-bev,0);c.bevel_depth=bev;c.bevel_resolution=res;c.offset=0
    for g_ in getattr(p,'geoms',[p]):
        for r_ in [g_.exterior,*g_.interiors]:
            q=np.array(r_.coords)[:-1];s=c.splines.new('POLY');s.points.add(len(q)-1);s.points.foreach_set('co',np.c_[q,np.zeros(len(q)),np.ones(len(q))].astype('f4').ravel());s.use_cyclic_u=True;s.use_smooth=True
    c.materials.append(m);o=bpy.data.objects.new(name,c);sc.collection.objects.link(o);o.location=(0,0,z0+h/2);OB.append(o);return o
for i in range(int(g['n'])):
    p=poly(PL[i]);z=float(g[f'z{i}']);big=i<4
    rd_=.016 if big else .009;p=p.buffer(-rd_).buffer(2*rd_,quad_segs=12).buffer(-rd_,quad_segs=12)            # köşe yumuşatma
    if big:
        solid('b',p.buffer(.088,quad_segs=16),z-.36,.34,.018,black)
        solid('r',p.buffer(.056,quad_segs=16),z-.12,.17,.026,chrome,14)
        solid('f',p.buffer(-.004),z-.06,.175,.050,candy,18)
    else:
        solid('b',p.buffer(.036,quad_segs=16),z-.26,.25,.010,black)
        solid('f',p.buffer(.004,quad_segs=8),z-.06,.115,.036,chrome,18)
# beton duvar: kalıp izi, delikler, sprey sisi
TH,TW=3072,2048
def nz(sc_,s,o=5):
    q=np.random.default_rng(s);z=np.zeros((TH,TW),'f4');a=1
    for k in range(o):z+=a*cv2.resize(q.normal(0,1,(int(TH/sc_*2**k)+3,int(TW/sc_*2**k)+3)).astype('f4'),(TW,TH),interpolation=cv2.INTER_CUBIC);a*=.55
    return z/z.std()
yy,xx=np.mgrid[:TH,:TW].astype('f4');wx=(xx/TW-.5)*5.2;wy=(.5-yy/TH)*7.8
c=.115*(1+.16*nz(700,1)+.09*nz(60,2)+.06*nz(6,3,2));ht=.010*nz(500,4)+.0035*nz(30,5)+.0018*nz(5,6,2)
seam=np.exp(-((wy-2.05)/.012)**2)+np.exp(-((wy+2.35)/.012)**2)+np.exp(-((wx+.0)/.010)**2)*(np.abs(wy)>2.05);ht-=.020*seam;c*=1-.55*np.clip(seam,0,1)
for hx_,hy in((-1.45,2.55),(1.45,2.55),(-1.45,-2.75),(1.45,-2.75)):
    q=np.hypot(wx-hx_,wy-hy);ht-=.05*(1/(1+np.exp((q-.055)/.006)));c*=1-.6*np.exp(-(q/.075)**6)
pit=np.zeros((TH,TW),'u1')
for _ in range(900):cv2.circle(pit,(int(r.uniform(0,TW)),int(r.uniform(0,TH))),max(1,int(r.exponential(3))),255,-1,cv2.LINE_AA)
pit=gf(pit/255.,1.);ht-=.010*pit;c*=1-.45*pit
col=np.repeat(c[...,None],3,2)*np.array([1.,.985,.97])
H,W=g['d0'].shape;U=np.max([g[f'd{i}'] for i in range(4)],0);Xi=((wx-b[0])*S).astype('f4');Yi=((b[3]-wy)*S).astype('f4');U=cv2.remap(U,Xi,Yi,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
fog=np.exp(-np.clip(-U-.03,0,9)/.17)*(.92+.10*nz(3,8,1));fog=np.clip(fog,0,1)[...,None]*.93;col=col*(1-fog)+np.array([.30,.006,.010])*fog
sp=np.zeros((TH,TW),'u1')
for _ in range(2600):
    a=r.uniform(0,6.28);q=1+abs(r.normal(0,.35));px,py=1.55*q*math.cos(a),.45+1.15*q*math.sin(a);cv2.circle(sp,(int((px/5.2+.5)*TW),int((.5-py/7.8)*TH)),max(1,int(r.exponential(1.6))),int(r.uniform(90,255)),-1,cv2.LINE_AA)
sp=(sp/255.)[...,None]*.85;col=col*(1-sp)+np.array([.30,.006,.010])*sp
def img(n,a,cs):
    im=bpy.data.images.new(n,TW,TH,float_buffer=True);im.colorspace_settings.name=cs;q=np.ones((TH,TW,4),'f4');q[...,:3]=a if a.ndim==3 else a[...,None];im.pixels.foreach_set(q[::-1].ravel());im.update();return im
wm,wp=mat('beton',(.1,.1,.1),.78);nt=wm.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.image=img('c',np.clip(col,0,1).astype('f4'),'Non-Color');nt.links.new(t.outputs[0],wp.inputs['Base Color'])
t2=nt.nodes.new('ShaderNodeTexImage');t2.image=img('h',(ht-ht.min()).astype('f4'),'Non-Color');bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.55;nt.links.new(t2.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],wp.inputs['Normal'])
bpy.ops.mesh.primitive_plane_add(size=1);o=bpy.context.object;o.scale=(5.2,7.8,1);o.data.materials.append(wm)
# ışık: solda sıcak sokak lambası, sağda soğuk kenar, üstte dar şerit
LI=[]
def area(loc,to,sx,sy,e,c):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=loc;LI.append(o)
    import mathutils;o.rotation_euler=(mathutils.Vector(to)-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-3.6,4.4,3.4),(0,.2,0),1.6,1.6,330,(1,.74,.46));area((4.6,.4,2.0),(.2,.2,.2),.5,5,120,(.55,.74,1))
area((.2,3.4,6.0),(0,.6,0),5,.5,110,(1,.95,.9));area((-1.6,-3.6,4.4),(0,-.3,0),3.4,.35,46,(1,.9,.85));area((-4.6,-.4,1.6),(-.5,0,.3),.25,3.6,42,(1,.85,.7))
area((0,2.6,9.5),(0,0,0),6,.7,170,(1,.97,.93));area((-2.6,-1.2,9.5),(0,-1,0),.5,4,70,(.8,.88,1))
area((0,-.2,9.5),(0,-1,0),6,1.1,60,(.75,.83,1))
kc=bpy.data.collections.new('kucuk')
for o in OB[-8:]:kc.objects.link(o)
for l in LI[-3:]:l.light_linking.receiver_collection=kc
wo=bpy.data.worlds.new('w');sc.world=wo;wo.use_nodes=True;q=wo.node_tree.nodes['Background'];q.inputs[0].default_value=(.30,.36,.5,1);q.inputs[1].default_value=.05
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.lens=70;cam.sensor_fit='HORIZONTAL';cam.sensor_width=36
import mathutils;V=mathutils.Vector;loc=V((.35,-1.1,8.95));to=V((.03,-.40,.15));f=(to-loc).normalized();rt=f.cross(V((0,1,0))).normalized();up=rt.cross(f)
co.matrix_world=mathutils.Matrix.Translation(loc)@mathutils.Matrix((rt,up,-f)).transposed().to_4x4()
rd=sc.render;rd.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6;rd.resolution_x=Wp;rd.resolution_y=Wp*3//2
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.6;rd.filepath=out
if len(sys.argv)>4:
    a=[float(v) for v in sys.argv[4].split(',')];rd.use_border=True;rd.use_crop_to_border=True;rd.border_min_x,rd.border_max_x,rd.border_min_y,rd.border_max_y=a
bpy.ops.render.render(write_still=True)
