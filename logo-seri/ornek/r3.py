# 2D yükseklik alanını gerçek ışıkla (Cycles) çizer. H: 2400x3000 yükseklik (piksel), m: keskin maske
import os,sys,numpy as np,cv2,tempfile
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../sokak'))
from s import *
HD='/tmp/claude-0/s/162512435947/scratchpad/hdr/'
import contextlib
def render3(h,m,mat,hdri='studio_small_08',rot=0,guc=1.,spp=48,st=2,pay=14,tilt=0,cards=(),renk=None,ek=None):
    """h yükseklik, m maske -> doğrusal RGB (H,W,3); maske dışı da bir miktar uzatılır, kenarı m keser"""
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
    ys,xs=np.where(m>.02);y0,y1=max(0,ys.min()-pay),min(H-1,ys.max()+pay);x0,x1=max(0,xs.min()-pay),min(W-1,xs.max()+pay)
    b=m>.5;ds,(iy,ix)=edt(~b,return_indices=True);he=np.where(b,h,h[iy,ix]-ds*1.2).astype('f4')
    g=he[y0:y1+1:st,x0:x1+1:st];kp=(grow(m,8)>.05)[y0:y1+1:st,x0:x1+1:st];n,k=g.shape
    yy,xx=np.mgrid[0:n,0:k];co=np.stack([(xx*st+x0-W/2)/1000,-g/1000,-(yy*st+y0-H/2)/1000],-1).reshape(-1,3).astype('f4')
    I=np.arange(n*k).reshape(n,k);q=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1);ok=kp[:-1,:-1]|kp[1:,1:]|kp[1:,:-1]|kp[:-1,1:];q=q[ok]
    u,inv=np.unique(q,return_inverse=True);co=co[u];q=inv.reshape(q.shape)
    me=bpy.data.meshes.new('l');me.vertices.add(len(co));me.vertices.foreach_set('co',co.ravel());me.loops.add(q.size);me.loops.foreach_set('vertex_index',q.ravel().astype('i4'));me.polygons.add(len(q));me.polygons.foreach_set('loop_start',np.arange(0,q.size,4,dtype='i4'));me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',np.ones(len(q),bool))
    ob=bpy.data.objects.new('l',me);sc.collection.objects.link(ob)
    if renk is not None:
        cc=renk[y0:y1+1:st,x0:x1+1:st].reshape(-1,3)[u];at=me.color_attributes.new('r','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.c_[cc,np.ones(len(cc))].astype('f4').ravel())
    M=bpy.data.materials.new('m');M.use_nodes=True;N=M.node_tree;P=N.nodes['Principled BSDF']
    for a,v in mat.items():
        if a!='_':P.inputs[a].default_value=v
    if renk is not None:
        q_=N.nodes.new('ShaderNodeVertexColor');q_.layer_name='r';N.links.new(q_.outputs[0],P.inputs['Base Color'])
    if ek:ek(bpy,sc)
    if '_' in mat:mat['_'](bpy,N,P)
    me.materials.append(M)
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;T=w.node_tree;e=T.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(HD+hdri+'.hdr');mp=T.nodes.new('ShaderNodeMapping');tc=T.nodes.new('ShaderNodeTexCoord');T.links.new(tc.outputs['Generated'],mp.inputs[0]);T.links.new(mp.outputs[0],e.inputs[0]);mp.inputs['Rotation'].default_value=(np.radians(tilt),0,np.radians(rot));bg=T.nodes['Background'];T.links.new(e.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=guc
    for (lx,ly,lz,sx,sz,pw,col) in cards:
        L=bpy.data.lights.new('a','AREA');L.shape='RECTANGLE';L.size=sx;L.size_y=sz;L.energy=pw;L.color=col;o=bpy.data.objects.new('a',L);o.location=(lx,ly,lz);sc.collection.objects.link(o)
        from mathutils import Vector
        o.rotation_euler=(-Vector((lx,ly,lz))).to_track_quat('-Z','Y').to_euler()
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=H/1000;co_=bpy.data.objects.new('c',c);co_.location=(0,-6,0);co_.rotation_euler=(np.pi/2,0,0);sc.collection.objects.link(co_);sc.camera=co_
    R=sc.render;R.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6;sc.cycles.device='CPU';R.film_transparent=True;R.resolution_x=2000;R.resolution_y=2500;R.use_border=True;R.use_crop_to_border=False;R.border_min_x=x0/W;R.border_max_x=(x1+1)/W;R.border_min_y=1-(y1+1)/H;R.border_max_y=1-y0/H
    R.image_settings.file_format='OPEN_EXR';R.image_settings.color_depth='16';p=tempfile.mktemp('.exr',dir='/tmp/claude-0/s/162512435947/scratchpad/o');R.filepath=p
    so=os.dup(1);dn=os.open(os.devnull,1);os.dup2(dn,1);bpy.ops.render.render(write_still=True);os.dup2(so,1)
    im=bpy.data.images.load(p);a=np.empty(len(im.pixels),'f4');im.pixels.foreach_get(a);a=a.reshape(im.size[1],im.size[0],4)[::-1,:,:3];os.remove(p)
    return cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC).clip(0)
def film(x,e=1.):x=x*e;return np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)**(1/2.2)
def bev(m,r,p=.5):
    """kenardan r piksel pahlı, üstü düz"""
    d=np.clip(sdf(m)/r,0,1);return (1-(1-d)**2)**p*r
def pul(im,x,y,r,k=1.,c=(1,1,1),rot=0,ince=.012):
    """ince, gerçek mercek parıltısı"""
    a=np.radians(rot);u=(X-x)*np.cos(a)+(Y-y)*np.sin(a);v=-(X-x)*np.sin(a)+(Y-y)*np.cos(a);w=r*ince
    f=np.exp(-np.abs(u)/(r*.23))*np.exp(-(v/(w*(1-np.clip(np.abs(u)/r,0,.9))))**2)+np.exp(-np.abs(v)/(r*.30))*np.exp(-(u/(w*(1-np.clip(np.abs(v)/r,0,.9))))**2);q=np.hypot(u,v);f=f+np.exp(-(q/(r*.035))**2)*1.2+np.exp(-q/(r*.10))*.28
    c=np.array(c,'f4');return 1-(1-np.clip(im,0,1))*(1-np.clip(f*k,0,1)[...,None]*c)
def isik(im,k=.3,t=.75,r=(14,60),c=(1,1,1)):
    s=np.clip(im-t,0,1)/(1-t);o=im
    for q in r:o=o+k*np.stack([cv2.resize(gf(cv2.resize(s[...,i],(W//6,H//6),interpolation=cv2.INTER_AREA),q/6),(W,H)) for i in range(3)],-1)*np.array(c,'f4')/len(r)
    return np.clip(o,0,1)

def tas(m,aralik=46,z=0.,seed=2,renk=(1,1,1),ic=.42):
    """maskenin içine altıgen düzende gerçek kesim taş dizer -> render3 ek fonksiyonu"""
    d=sdf(m);r=np.random.default_rng(seed);L=[]
    dy=aralik*.866
    for j in range(int(H/dy)):
        for i in range(int(W/aralik)):
            x=(i+(j%2)*.5)*aralik;y=j*dy
            if x<W and y<H and d[int(y),int(x)]>aralik*ic*.55:L.append((x,y,min(1.,(d[int(y),int(x)]+4)/(aralik*.5))))
    def f(bpy,sc):
        n=8;V=[];F=[];R=aralik/2000*.98
        ring=lambda rr,zz,o:[(rr*np.cos((k+o)*2*np.pi/n),-zz,rr*np.sin((k+o)*2*np.pi/n)) for k in range(n)]
        V=ring(R*.55,R*.42,0)+ring(R*.86,R*.24,.5)+ring(R,0,0)+[(0,R*.86,0)]
        F=[tuple(range(n))]
        for k in range(n):
            a,b=k,(k+1)%n;F+=[(a,n+k,b),(n+k,2*n+a,2*n+b) if 0 else (n+k,2*n+b,b),(b,2*n+b,n+(k+1)%n),(2*n+a,2*n+b,n+k),(2*n+b,2*n+a,3*n)]
        me=bpy.data.meshes.new('t');me.from_pydata(V,[],[tuple(q) for q in F]);import bmesh
        b_=bmesh.new();b_.from_mesh(me);bmesh.ops.recalc_face_normals(b_,faces=b_.faces);b_.to_mesh(me);b_.free()
        M=bpy.data.materials.new('t');M.use_nodes=True;P=M.node_tree.nodes['Principled BSDF'];P.inputs['Base Color'].default_value=(*renk,1);P.inputs['Roughness'].default_value=0;P.inputs['IOR'].default_value=2.3;P.inputs['Transmission Weight'].default_value=1;me.materials.append(M)
        for x,y,k in L:
            o=bpy.data.objects.new('t',me);o.location=((x-W/2)/1000,-z/1000-R*.35,-(y-H/2)/1000);o.scale=(k,k,k);o.rotation_euler=(r.normal(0,.10),r.uniform(0,6.28),r.normal(0,.10));sc.collection.objects.link(o)
        sc.cycles.max_bounces=10;sc.cycles.transmission_bounces=8;sc.cycles.sample_clamp_indirect=6
    f.n=len(L);return f

def inflate(m,k=.5):
    """hızlı zar şişirme: çok ızgaralı çözüm"""
    q=6;b=(cv2.resize(m,(W//q,H//q),interpolation=cv2.INTER_AREA)>.5);ys,xs=np.where(b);n=len(ys);I=-np.ones(b.shape,int);I[ys,xs]=np.arange(n);P=np.pad(I,1,constant_values=-1);R=[];C=[]
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
        t=P[ys+1+dy,xs+1+dx];g=t>=0;R.append(np.arange(n)[g]);C.append(t[g])
    R=np.concatenate(R);C=np.concatenate(C);A=sp.csc_matrix((-np.ones(len(R)),(R,C)),(n,n))+4*sp.eye(n,format='csc');u=sl.spsolve(A,np.ones(n));o=np.zeros(b.shape,'f4');o[ys,xs]=u*q*q*4
    o=cv2.resize(o,(W,H),interpolation=cv2.INTER_CUBIC).clip(0);d=np.clip(sdf(m),0,None);o=np.maximum(o,np.minimum(d*26,o+260));return np.sqrt(o*np.clip(d/12,0,1)**.5)
