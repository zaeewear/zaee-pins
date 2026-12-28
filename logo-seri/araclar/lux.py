# 08 ZAEELUX: denim üstünde tek tek dizilmiş kristal taşlar. kullanım: lux.py <genişlik> <örnek> <çıktı.png> [x0,x1,y0,y1]
import sys,os,math,bpy,numpy as np,cv2,mathutils
from PIL import Image,ImageDraw,ImageFont
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from shapely import affinity as af,contains_xy
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter as gf
Wp,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../fontlar/')
rn=np.random.default_rng(8)
def glyph(ch,font,w,h,cx,cy,fat=0):
    f=ImageFont.truetype(FD+font+'.ttf',1000);im=Image.new('L',(2200,2200));ImageDraw.Draw(im).text((500,400),ch,font=f,fill=255);a=np.asarray(im)
    cs,hi=cv2.findContours((a>127).astype('u1'),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);p=None
    for c,q in zip(cs,hi[0]):
        if q[3]<0:p=Polygon(c[:,0]) if p is None else p.union(Polygon(c[:,0]).buffer(0))
    for c,q in zip(cs,hi[0]):
        if q[3]>=0:p=p.buffer(0).difference(Polygon(c[:,0]).buffer(0))
    p=p.buffer(0).simplify(.8);x0,y0,x1,y1=p.bounds;p=af.translate(p,-(x0+x1)/2,-(y0+y1)/2);p=af.scale(p,(w-2*fat)/(x1-x0),-(h-2*fat)/(y1-y0),origin=(0,0));return af.translate(p,cx,cy).buffer(fat)
R=.0345
def rows(p,r,gap=1.03):
    """dış hatta paralel taş sıraları, ortada kalan boşluğa küçük taş"""
    P=[];rr=[];k=0;tree=None
    def ok(q,r_):
        if not P:return True
        d,i=cKDTree(P).query(q,k=min(6,len(P)));d,i=np.atleast_1d(d),np.atleast_1d(i);return all(d[j]>=(r_+rr[i[j]])*.985 for j in range(len(d)))
    while True:
        q=p.buffer(-(r*1.05+k*r*2*gap*.93));
        if q.is_empty:break
        for g in getattr(q,'geoms',[q]):
            for ring in [g.exterior,*g.interiors]:
                L=ring.length;n=max(1,int(L/(2*r*gap)))
                for t in np.arange(n)*L/n:
                    c=ring.interpolate(t);c=(c.x,c.y)
                    if ok(c,r):P.append(c);rr.append(r);
        if k==0:n0=len(P)
        k+=1
    x0,y0,x1,y1=p.bounds
    for r2 in(r*.72,r*.5):
        gx,gy=np.meshgrid(np.arange(x0,x1,r*.22),np.arange(y0,y1,r*.22));c=np.c_[gx.ravel(),gy.ravel()];ins=p.buffer(-r2*1.02);c=c[contains_xy(ins,c[:,0],c[:,1])]
        T=cKDTree(P);d,i=T.query(c,k=6);m=(d-np.array(rr)[i]).min(1);o=np.argsort(-m)
        for j in o[m[o]>=r2*.98]:
            if ok(c[j],r2):P.append(tuple(c[j]));rr.append(r2)
    return P,rr,n0
S=[]                                                         # x,y,r,tür
yt,yb=.86,-.80;p_=2*R*1.035
def fit(a,b,r=R,typ=0,skip0=0,skip1=0):
    """iki uç arasına eşit aralıklı taş"""
    a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a));n=max(1,int(L/(2*r*1.03)))
    for k in range(skip0,n+1-skip1):c=a+(b-a)*k/n;S.append((c[0],c[1],r,typ))
def thick(xt,xb,n=6):
    """üst ve alt soldan başlayan kalın gövde: çevresi kristal, içi şampanya"""
    d=np.array([xb-xt,yb-yt]);L=np.hypot(*d);px=p_*L/abs(d[1]);m=int(L/p_)
    for j in range(m+1):
        for i in range(n):S.append((xt+d[0]*j/m+i*px,yt+d[1]*j/m,R,0 if i in(0,n-1) or j in(0,m) else 1))
    return (n-1)*px
def line(pts,r,typ=0,r1=None):
    L=LineString(pts);t=0;e=L.length
    if r1 is None:
        n=int(round(e/(2*r*1.04)))
        for t in np.linspace(0,e,n+1):c=L.interpolate(t);S.append((c.x,c.y,r,typ))
        return
    while t<=e+1e-6:
        q=r+(r1-r)*t/e;c=L.interpolate(t);S.append((c.x,c.y,q,typ));t+=2*q*1.05
drop=.215
x=-1.74                                                              # Z
w=.765;tw=5*p_*1.045
thick(x+w-tw,x,6);fit((x,yt),(x+w-tw,yt),skip1=1);fit((x,yt),(x,yt-drop),skip0=1);fit((x+tw,yb),(x+w,yb),skip0=1);fit((x+w,yb),(x+w,yb+drop),skip0=1)
x=-.86;w=.98                                                         # A
tw=thick(x+.40,x+w-.385,6);fit((x+.40,yt),(x,yb),skip0=1)
ybar=-.40;f_=(yt-ybar)/(yt-yb);fit((x+.40*(1-f_),ybar),(x+.40+(w-.385-.40)*f_,ybar),skip0=1,skip1=1)
for x in(.225,1.09):                                                # E E
    w=.70 if x<1 else .66
    w=.68;thick(x,x,5);tw=4*p_
    for y_,q_ in((yt,-1),(yb,1)):fit((x+tw,y_),(x+w,y_),skip0=1);fit((x+w,y_),(x+w,y_+q_*drop),skip0=1)
    fit((x+tw,.10),(x+w-.02,.10),skip0=1)
# güneş ışınları: yelpaze, uçlara doğru küçülen taş
ox,oy=0,-.35;nr=23
for k in range(nr):
    a=np.radians(90+(k-(nr-1)/2)*(118/(nr-1)));c,s=np.cos(a),np.sin(a);r0=min((1.05-oy)/s,3.);L=[2.42,1.92,2.12,1.92][k%4] if (k-(nr-1)//2)%4 else 2.42
    L={0:2.50,1:1.98,2:2.20,3:1.98}[(k-(nr-1)//2)%4]
    x0=ox+r0*c
    if L-r0<.17 or abs(x0)>1.70:continue
    line([(x0,oy+r0*s),(ox+L*c,oy+L*s)],.031,0 if (k-(nr-1)//2)%2==0 else 1,.0125);S.append((ox+(L+.075)*c,oy+(L+.075)*s,.036 if (k-(nr-1)//2)%4==0 else .022,0))
# alt: iki yanında kademeli çizgilerle LUX
r=.031;y1,y0=-1.08,-1.74;h=y1-y0;w=.25;D=.80
line([(-D-w,y1),(-D-w,y0),(-D+w,y0)],r);a=np.linspace(np.pi,2*np.pi,60);line([(-w,y1)]+[(w*np.cos(q),y0+w+w*np.sin(q)) for q in a]+[(w,y1)],r)
m_=(y0+y1)/2;u=np.array([2*w,-h]);u/=np.hypot(*u);S.append((D,m_,r,0))
for sg in(1,-1):
    for sg2 in(1,-1):
        L=np.hypot(w,h/2);n=int(L/(2*r*1.05));
        for k in range(1,n+1):S.append((D+sg*u[0]*k*2*r*1.05,m_+sg2*abs(u[1])*k*2*r*1.05,r,0))
for sg in(1,-1):
    for j,(yy_,x1) in enumerate(((y1-.03,1.72),(m_,1.60),(y0+.03,1.48))):line([(sg*1.22,yy_),(sg*x1,yy_)],.022,1,.011)
print(len(S),'taş')
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;return m,m.node_tree,m.node_tree.nodes['Principled BSDF']
def glass(n,c):
    m,t,p=mat(n);p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=0;p.inputs['IOR'].default_value=1.62;p.inputs['Transmission Weight'].default_value=1;return m
def metal(n,c,r):
    m,t,p=mat(n);p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=1;return m
def gem(n,c):
    m,nt_,p=mat(n);p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=1;p.inputs['Roughness'].default_value=.02;p.inputs['Coat Weight'].default_value=1;p.inputs['Coat Roughness'].default_value=0;return m
GL=[gem('kristal',(.93,.95,1.)),gem('sampanya',(.95,.60,.27)),gem('k3',(.95,.95,.95))];rim=metal('yuva',(.42,.30,.20),.3)
def stone(gm):
    V=[];F=[];M=[]
    def ring(n,r,z,o=0):
        s=len(V)
        for k in range(n):a=2*np.pi*(k+o)/n;V.append((r*np.cos(a),r*np.sin(a),z))
        return list(range(s,s+n))
    V.append((0,0,.50));c0=0;q=ring(8,.30,.545);t=ring(8,.56,.52,.5);m=ring(8,.80,.40);g=ring(16,.97,.18);e=ring(24,.99,.17);f=ring(24,1.05,0)
    for k in range(8):
        k1=(k+1)%8;F.append((c0,q[k],q[k1]));F.append((q[k],t[k],q[k1]));F.append((q[k],t[k-1],t[k]));F.append((t[k-1],m[k],t[k]));F.append((t[k],m[k],g[2*k+1],m[k1]));F.append((m[k],g[2*k],g[2*k+1]));F.append((m[k],g[2*k-1],g[2*k]));M+=[0]*7
    for k in range(24):F.append((e[k],f[k],f[(k+1)%24],e[(k+1)%24]));M.append(1)
    me=bpy.data.meshes.new('tas');me.from_pydata(V,[],F);me.update();me.materials.append(gm);me.materials.append(rim);me.polygons.foreach_set('material_index',M);return me
ME=[stone(g) for g in GL]
for x_,y_,r,k in S:
    o=bpy.data.objects.new('t',ME[k]);sc.collection.objects.link(o);t=rn.normal(0,.045,2);o.scale=(r,r,r);o.location=(x_,y_,.004);o.rotation_euler=(t[0],t[1],rn.uniform(0,6.28))
# denim: çözgü/atkı dimi dokusu
TH,TW=4500,3000
def nz(s_,s,o=4):
    q=np.random.default_rng(s);z=np.zeros((TH,TW),'f4');a=1
    for k in range(o):z+=a*cv2.resize(q.normal(0,1,(int(TH/s_*2**k)+3,int(TW/s_*2**k)+3)).astype('f4'),(TW,TH),interpolation=cv2.INTER_CUBIC);a*=.55
    return z/z.std()
yy,xx=np.mgrid[:TH,:TW].astype('f4');p=7.;xw=xx+nz(300,1,2)*2.2;yw=yy+nz(300,2,2)*2.2
ci=np.floor(xw/p);ri=np.floor(yw/p);u=xw/p-ci;v=yw/p-ri;w=((ci+ri)%3)                               # 2/1 dimi
warp=w<2;vv=(yw/p+(ci%3))%3/2.;h=np.where(warp,np.sin(np.pi*u)*(.55+.45*np.sin(np.pi*np.clip(vv,0,1))),.34*np.sin(np.pi*v))
slub=np.random.default_rng(5).normal(0,1,400)[(ci.astype(int))%400]*.6+cv2.resize(np.random.default_rng(6).normal(0,1,(24,int(TW/p)+2)).astype('f4'),(TW,TH),interpolation=cv2.INTER_NEAREST)*.0
fade=nz(900,3,4);tone=1+.13*slub+.16*fade+.05*nz(4,4,1)
A=np.array([.020,.0085,.0075]);B_=np.array([.062,.034,.028]);col=np.where(warp[...,None],A,B_)*tone[...,None];wearc=np.clip(h-.72,0,1)*1.1*np.clip(.6+.5*fade,0,1.4);col=col+(np.array([.075,.040,.032])-col)*np.clip(wearc,0,.6)[...,None]
hh=gf(h.astype('f4'),1.)+.10*nz(3,7,1)*.4+1.8*nz(1400,9,2)*.0
def img(n,a):
    im=bpy.data.images.new(n,TW,TH,float_buffer=True);im.colorspace_settings.name='Non-Color';q=np.ones((TH,TW,4),'f4');q[...,:3]=a if a.ndim==3 else a[...,None];im.pixels.foreach_set(q[::-1].ravel());im.update();return im
m,nt,pb=mat('denim');pb.inputs['Roughness'].default_value=.92;pb.inputs['Specular IOR Level'].default_value=.15;pb.inputs['Sheen Weight'].default_value=.25
t=nt.nodes.new('ShaderNodeTexImage');t.image=img('c',np.clip(col,0,1).astype('f4'));nt.links.new(t.outputs[0],pb.inputs['Base Color']);t=nt.nodes.new('ShaderNodeTexImage');t.image=img('h',(hh-hh.min()).astype('f4'))
bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Distance'].default_value=.0075;nt.links.new(t.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],pb.inputs['Normal'])
# hafif kıvrımlı kumaş
n=120;gx,gy=np.meshgrid(np.linspace(-2.3,2.3,n),np.linspace(-3.45,3.45,n*3//2));V=np.c_[gx.ravel(),gy.ravel(),np.zeros(gx.size)];i=np.arange(gx.size).reshape(gx.shape)
F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);me=bpy.data.meshes.new('k');me.from_pydata(V.tolist(),[],F.tolist());uv=me.uv_layers.new();li=np.zeros(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);uv.data.foreach_set('uv',np.c_[(V[li,0]+2.3)/4.6,(V[li,1]+3.45)/6.9].ravel());me.materials.append(m);sc.collection.objects.link(bpy.data.objects.new('k',me))
def area(loc,to,sx,sy,e,c):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(mathutils.Vector(to)-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-3.4,3.6,2.6),(0,0,0),1.2,1.2,210,(1,.84,.66));area((3.8,1.6,3.6),(0,0,0),.6,2.4,80,(.80,.88,1))
for k in range(26):                                             # pırıltı için küçük ışıklar
    a=rn.uniform(0,6.28);e=rn.uniform(.35,1.25);d=7;area((d*np.sin(e)*np.cos(a),d*np.sin(e)*np.sin(a),d*np.cos(e)),(0,0,0),.22,.22,9,[(1,.86,.7),(1,1,1),(.8,.9,1)][k%3])
wo=bpy.data.worlds.new('w');sc.world=wo;wo.use_nodes=True;wn=wo.node_tree;q=wn.nodes['Background']
# yansıma için sert kontrastlı ortam: softbox parçaları; kumaşı aydınlatmaz
eh,ew=512,1024;E=np.full((eh,ew,3),.012,'f4')
for k in range(120):
    cx,cy=rn.uniform(0,ew),rn.uniform(0,eh*.62);w_,h_=rn.uniform(14,60),rn.uniform(10,44);cv2.ellipse(E,((cx,cy),(w_,h_),rn.uniform(0,180)),[float(v) for v in np.array([(1,.80,.60),(1,1,1),(.70,.84,1)][k%3])*rn.uniform(.5,5.)],-1)
E=cv2.GaussianBlur(E,(0,0),2);im=bpy.data.images.new('env',ew,eh,float_buffer=True);im.colorspace_settings.name='Non-Color';q4=np.ones((eh,ew,4),'f4');q4[...,:3]=E;im.pixels.foreach_set(q4[::-1].ravel());im.update()
en=wn.nodes.new('ShaderNodeTexEnvironment');en.image=im;tc=wn.nodes.new('ShaderNodeTexCoord');wn.links.new(tc.outputs['Generated'],en.inputs['Vector']);wn.links.new(en.outputs[0],q.inputs[0])
lp=wn.nodes.new('ShaderNodeLightPath');mt=wn.nodes.new('ShaderNodeMapRange');mt.inputs['To Min'].default_value=.10;mt.inputs['To Max'].default_value=1.25;wn.links.new(lp.outputs['Is Glossy Ray'],mt.inputs['Value']);wn.links.new(mt.outputs[0],q.inputs[1])
V3=mathutils.Vector;cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.lens=75;cam.sensor_fit='HORIZONTAL';cam.sensor_width=36;loc=V3((0,-.85,7.95));to=V3((0,.06,0));f=(to-loc).normalized();rt=f.cross(V3((0,1,0))).normalized();up=rt.cross(f)
co.matrix_world=mathutils.Matrix.Translation(loc)@mathutils.Matrix((rt,up,-f)).transposed().to_4x4()
rd=sc.render;rd.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=8;sc.cycles.transmission_bounces=6;sc.cycles.caustics_reflective=False;rd.resolution_x=Wp;rd.resolution_y=Wp*3//2
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.5;rd.filepath=out
if len(sys.argv)>4:a=[float(v) for v in sys.argv[4].split(',')];rd.use_border=True;rd.use_crop_to_border=True;rd.border_min_x,rd.border_max_x,rd.border_min_y,rd.border_max_y=a
bpy.ops.render.render(write_still=True)
