# Ortak: normal dünya (z yukarı) sahne yardımcıları + özgün piksel birleştirme
import bpy,sys,os,math,random,json
import numpy as np,cv2
from PIL import Image
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as wtc
K='/tmp/claude-0/s/147736879047/scratchpad/';os.chdir(K)
W0,H0,SPP,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n):m=bpy.data.materials.new(n);m.use_nodes=True;return m,m.node_tree,m.node_tree.nodes['Principled BSDF']
def simple(n,c,r=.5,me=0,**k):
    m,nt,b=mat(n);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=me
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m
def isikli(n,c,s):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],o.inputs[0]);e.inputs[1].default_value=s
    if isinstance(c,str):t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(c);t.extension='EXTEND';nt.links.new(t.outputs[0],e.inputs[0])
    else:e.inputs[0].default_value=(*c,1)
    return m
def gen(n,V,F,m,uv=None,smooth=True):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(map(int,f)) for f in F]);me.materials.append(m)
    me.polygons.foreach_set('use_smooth',[smooth]*len(me.polygons))
    if uv is not None:
        u=me.uv_layers.new(name='UVMap');vi=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',vi);u.data.foreach_set('uv',np.asarray(uv,'f4')[vi].ravel())
    me.update();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
def kutu(x0,x1,y0,y1,z0,z1,m,bv=.004):
    o=gen('k',[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,smooth=False)
    if bv:q=o.modifiers.new('b','BEVEL');q.width=bv;q.segments=3
    return o
def tel(P,r,m,cyc=False):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;c.use_fill_caps=True;s=c.splines.new('POLY');s.points.add(len(P)-1)
    for p,q in zip(s.points,P):p.co=(*q,1)
    s.use_cyclic_u=cyc;s.use_smooth=True;c.materials.append(m);o=bpy.data.objects.new('t',c);sc.collection.objects.link(o);return o
def egri(P,n=12):
    P=[Vector(p) for p in P];O=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for k in range(n):t=k/n;O.append(.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    return [tuple(p) for p in O+[P[-1]]]
def noise(nt,s,d=4,sc_=(1,1,1),co=None):
    c=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sc_;nt.links.new(c.outputs['Object'],mp.inputs[0]);n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=s;n.inputs['Detail'].default_value=d;nt.links.new(mp.outputs[0],n.inputs['Vector']);return n.outputs[0]
def ramp(nt,x,a,b,ca=0,cb=1):
    r=nt.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=a;r.inputs[2].default_value=b;r.inputs[3].default_value=ca;r.inputs[4].default_value=cb;r.interpolation_type='SMOOTHSTEP';nt.links.new(x,r.inputs[0]);return r.outputs[0]
def kaplama(ad,t,boy,off=(0,0),sat=1,val=1,nrm=1.,kab=.4,islak=None):
    """Poly Haven yüzeyi; islak=(ölçek,alt,üst): su birikintisi maskesi"""
    m,nt,b=mat(ad);N=nt.nodes;L=nt.links;uv=N.new('ShaderNodeUVMap');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/boy,)*3;mp.inputs['Location'].default_value=(*off,0);L.new(uv.outputs[0],mp.inputs[0])
    def T(s,c):
        x=N.new('ShaderNodeTexImage');x.image=bpy.data.images.load(f'{K}ph/{t}_{s}_4k.jpg');x.interpolation='Cubic';L.new(mp.outputs[0],x.inputs[0]);x.image.colorspace_settings.name='sRGB' if c else 'Non-Color';return x.outputs[0]
    h=N.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val;L.new(T('diff',1),h.inputs['Color']);col=h.outputs[0];ro=T('rough',0);n=N.new('ShaderNodeNormalMap');L.new(T('nor_gl',0),n.inputs['Color']);n.inputs[0].default_value=nrm;no=n.outputs[0]
    if os.path.exists(f'{K}ph/{t}_disp_4k.jpg') and kab:bu=N.new('ShaderNodeBump');bu.inputs['Strength'].default_value=kab;bu.inputs['Distance'].default_value=.02;L.new(T('disp',0),bu.inputs['Height']);L.new(no,bu.inputs['Normal']);no=bu.outputs[0]
    if islak:
        s,a,c=islak;w=ramp(nt,noise(nt,s,5),a,c);inv=N.new('ShaderNodeMath');inv.operation='SUBTRACT';inv.inputs[0].default_value=1;L.new(w,inv.inputs[1])
        L.new(inv.outputs[0],n.inputs[0]);bu.inputs['Strength'].default_value=kab;mm=N.new('ShaderNodeMath');mm.operation='MULTIPLY';mm.inputs[1].default_value=kab;L.new(inv.outputs[0],mm.inputs[0]);L.new(mm.outputs[0],bu.inputs['Strength'])
        mr=N.new('ShaderNodeMix');mr.data_type='FLOAT';L.new(w,mr.inputs[0]);k=N.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=.42;L.new(ro,k.inputs[0]);L.new(k.outputs[0],mr.inputs[2]);mr.inputs[3].default_value=.02;ro=mr.outputs[0]
        mc=N.new('ShaderNodeMix');mc.data_type='RGBA';mc.blend_type='MULTIPLY';mc.inputs[0].default_value=1;L.new(col,mc.inputs[6]);kk=ramp(nt,w,0,1,.55,.28);cb=N.new('ShaderNodeCombineColor');[L.new(kk,cb.inputs[i]) for i in range(3)];L.new(cb.outputs[0],mc.inputs[7]);col=mc.outputs[2]
    L.new(col,b.inputs['Base Color']);L.new(ro,b.inputs['Roughness']);L.new(no,b.inputs['Normal']);return m
def yuzey(a,b,c,d,m,w,h):return gen('y',[a,b,c,d],[(0,1,2,3)],m,[(0,0),(w,0),(w,h),(0,h)],False)
def alan(loc,to,sx,sy,e,c,cam=False):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);o.visible_camera=cam;return o
def dunya(c,s):w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=s
def urun(slug,i):
    sys.path.insert(0,K);a=sys.argv;import kagit;return Image.fromarray(kagit.al(slug,i))
def cek(loc,look,fov,exp=0,f=5.6,foc=None,roll=0,look_='AgX - Medium High Contrast'):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);sc.camera=o;o.location=loc;q=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y');o.rotation_euler=q.to_euler();o.rotation_euler.rotate_axis('Z',math.radians(roll));c.sensor_fit='HORIZONTAL';c.angle=math.radians(fov);c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=foc or (Vector(look)-Vector(loc)).length
    r=sc.render;r.engine='CYCLES';y=sc.cycles;y.samples=SPP;y.use_denoising=True;y.denoiser='OPENIMAGEDENOISE';y.max_bounces=7;y.sample_clamp_indirect=5;y.adaptive_threshold=.02;r.resolution_x=W0;r.resolution_y=H0;v=sc.view_settings;v.view_transform='AgX';v.look=look_;v.exposure=exp;s=r.image_settings;s.file_format='PNG';s.color_depth='16';r.filepath=OUT;bpy.context.view_layer.update();os.environ.get('HAZIR') or bpy.ops.render.render(write_still=True)
def yapistir(D,kose,im,out,isi=1.):
    """özgün görseli dört dünya köşesine (sol-üst, sağ-üst, sağ-alt, sol-alt) birebir renkle basar"""
    P=np.float32([[(q:=wtc(sc,sc.camera,Vector(k))).x*W0,(1-q.y)*H0] for k in kose]);a=np.array(im.convert('RGB'))[...,::-1].astype('f4')/255;h,w=a.shape[:2]
    # küçültmede kırılma olmasın: önce alan ortalaması
    g=max(np.linalg.norm(P[1]-P[0]),np.linalg.norm(P[2]-P[3]));k=min(1,2*g/w)
    if k<1:a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);h,w=a.shape[:2]
    S=2;M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),P*S);wr=cv2.warpPerspective(a,M,(W0*S,H0*S),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);m=np.zeros((H0*S,W0*S),'f4');cv2.fillConvexPoly(m,np.int32(np.round(P*S*16)),1.,cv2.LINE_AA,4)
    wr=cv2.resize(wr,(W0,H0),interpolation=cv2.INTER_AREA);m=cv2.resize(m,(W0,H0),interpolation=cv2.INTER_AREA)[...,None];return D*(1-m)+wr*isi*m,m
def oku():return cv2.imread(OUT)[...,:3].astype('f4')/255
def yaz(D):cv2.imwrite(OUT.replace('.png','.jpg'),np.uint8(np.clip(D,0,1)*255+.5),[cv2.IMWRITE_JPEG_QUALITY,97,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])

def logo_cizgi(slug):
    """logonun düz kenarlı çokgenleri: [(dış çizgi 0..1 genişlikte)], yükseklik oranı"""
    q=np.array(urun(slug,1).convert('L'));ys,xs=np.nonzero(q<110);q=q[max(ys.min()-3,0):ys.max()+4,max(xs.min()-3,0):xs.max()+4];k=8;a=cv2.GaussianBlur(cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC),(0,0),k*.6)
    C,_=cv2.findContours(np.uint8(a<128)*255,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);P=[cv2.approxPolyDP(c,q.shape[0]*k*.05,True)[:,0].astype('f8') for c in C if cv2.contourArea(c)>400];T=np.concatenate(P);m=T.min(0);w=np.ptp(T[:,0]);P=[(p-m)/w for p in P];T=np.concatenate(P)
    for e in(0,1):  # aynı hizadaki köşeleri tek çizgiye oturt
        o=np.argsort(T[:,e]);g=[[o[0]]]
        for i in o[1:]:(g[-1].append(i) if T[i,e]-T[g[-1][0],e]<.010 else g.append([i]))
        for i in g:T[i,e]=T[i,e].mean()
    k=np.cumsum([len(p) for p in P])[:-1];return np.split(T,k),np.ptp(T[:,1])
def logo(slug,w,ink):
    """ZAEE logosu, her boyda keskin: (renk görseli, maske)"""
    P,o=logo_cizgi(slug);h=int(np.ceil(w*o));M=np.zeros((h*4,w*4),'u1');[cv2.fillPoly(M,[np.int32(np.round(p*w*4))],255) for p in P];return Image.new('RGB',(w,h),ink),Image.fromarray(cv2.resize(M,(w,h),interpolation=cv2.INTER_AREA))
