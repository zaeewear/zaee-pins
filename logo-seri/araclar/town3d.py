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
def mesh(name,V,F,m):
    me=bpy.data.meshes.new(name);F=np.asarray(F,np.int32);me.vertices.add(len(V));me.vertices.foreach_set('co',np.asarray(V,'f4').ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel())
    me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,F.shape[1],dtype=np.int32));me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.materials.append(m)
    o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);OB.append(o);return o
def field(name,d,h,m,z0,side=0):
    H,W=d.shape;ys,xs=np.where(d>-3/S);y0,y1,x0,x1=max(ys.min()-2,0),ys.max()+3,max(xs.min()-2,0),xs.max()+3;d=d[y0:y1,x0:x1];h=h[y0:y1,x0:x1];H,W=d.shape;ys,xs=np.mgrid[:H,:W]
    gy,gx=np.gradient(d*S);n2=np.maximum(gx*gx+gy*gy,.25);e=np.where(d<0,np.clip(-d*S,0,2)/n2,0);X=b[0]+(xs+x0+.25+gx*e)/S;Y=b[3]-(ys+y0+.25+gy*e)/S
    if side:h=np.where(d<0,h-side,h)
    k=d>-1.45/S;q=k[:-1,:-1]&k[1:,:-1]&k[:-1,1:]&k[1:,1:];i=np.arange(H*W).reshape(H,W);F=np.stack([i[:-1,:-1][q],i[1:,:-1][q],i[1:,1:][q],i[:-1,1:][q]],1);u,inv=np.unique(F,return_inverse=True)
    mesh(name,np.c_[X.ravel()[u],Y.ravel()[u],h.ravel()[u]+z0],inv.reshape(F.shape),m)
def rnd(d,c,k,p=2.):return k*c*(1-(1-np.clip(d/c,0,1))**p)**(1/p)
for i in range(int(g['n'])):
    d=g[f'd{i}'];z=float(g[f'z{i}']);big=i<4;o=.052 if big else .022
    # siyah gövde kalınlığı, krom çerçeve, lake yüz
    if big:
        field('b',d+o+.030,rnd(d+o+.030,.02,1),black,z-.10,.34)
        field('r',d+o,rnd(d+o,.036,1.0),chrome,z-.06,.10)
        w=.004*np.sin(np.mgrid[:d.shape[0],:d.shape[1]][1]/S*7+i)
        field('f',d-.004,gf(rnd(d-.004,.085,.95,1.7),.004*S)+w,candy,z-.035,.02)
    else:
        field('b',d+.034,rnd(d+.034,.012,1),black,z-.05,.26);field('f',d,gf(rnd(d,.085,.75,2.),.004*S),chrome,z-.02,.04)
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
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.6;rd.filepath=out;bpy.ops.render.render(write_still=True)
