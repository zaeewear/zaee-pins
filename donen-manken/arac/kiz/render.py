import bpy,numpy as np,json,sys,math,os
from mathutils import Vector
A=dict(a.split('=') for a in sys.argv[1:] if '=' in a)
SC=float(A.get('sc',1));SPP=int(A.get('spp',24));N=int(A.get('n',240));fr=[int(x) for x in A.get('f','0').split(',')];OUT=A.get('out','k')
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
P=np.load('body.npy')[5];d=json.load(open('body.json'));s=np.load('shoe.npz');hh=np.load('head.npz');hd=np.array(d['head'])
root=bpy.data.objects.new('root',None);sc.collection.objects.link(root)
def nodes(m): m.use_nodes=True;return m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
def mat(n,c,r,me=0,**k):
    m=bpy.data.materials.new(n);nd,ln,b=nodes(m);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=me
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def mk(n,V,F,m,par=root,sub=0):
    F=[list(dict.fromkeys(f)) for f in (F if isinstance(F,list) else F.tolist())];me=bpy.data.meshes.new(n);me.from_pydata(np.asarray(V).tolist(),[],F);me.shade_smooth();me.materials.append(m);o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);o.parent=par
    if sub: q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub
    return o
chrome=mat('krom',(.62,.62,.64),.09,1)
JW=d['J'][5];hk=np.zeros(len(P),bool)
for q in 'LR':
    w_=np.array(JW['wrist.'+q]);e_=np.array(JW['lowerarm01.'+q]);u_=(w_-e_)/np.linalg.norm(w_-e_);hk|=((P-w_)@u_>-.05)&(np.abs(P[:,0])>.2)&(np.sign(P[:,0])==np.sign(w_[0]))&(np.linalg.norm(P-w_,axis=1)<.30)&(P[:,2]>.7)&(np.linalg.norm((P-w_)-((P-w_)@u_)[:,None]*u_,axis=1)<.11)
F=[f for f in d['F'] if hk[f].all()]
mk('body',P,F,chrome,sub=1);mk('head',hh['V'],hh['F'],chrome,sub=1)
mk('shoe',s['V'],s['F'],mat('ayk',(.80,.80,.79),.5),sub=1)
def img(f,nc=True):
    i=bpy.data.images.load(os.path.abspath(f));i.colorspace_settings.name='Non-Color' if nc else 'sRGB';return i
def cloth(n,box):
    m=bpy.data.materials.new(n);nd,ln,b=nodes(m);T={}
    uv=nd.new('ShaderNodeUVMap');uv.uv_map='UV'
    for k in 'aph': T[k]=nd.new('ShaderNodeTexImage');T[k].image=img(f'{k}_{n}.png');T[k].extension='EXTEND';ln.new(uv.outputs[0],T[k].inputs[0])
    mx=nd.new('ShaderNodeMix');mx.data_type='RGBA';ln.new(T['p'].outputs[0],mx.inputs[0]);g=nd.new('ShaderNodeMath');g.operation='MULTIPLY';g.inputs[1].default_value=float(A.get('al',.5));ln.new(T['a'].outputs[0],g.inputs[0]);ln.new(g.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.72,.72,.70,1);ln.new(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.88;b.inputs['Specular IOR Level'].default_value=.18;b.inputs['Sheen Weight'].default_value=.03;b.inputs['Sheen Roughness'].default_value=.5
    ns=nd.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=900;ns.inputs['Detail'].default_value=2;tc=nd.new('ShaderNodeTexCoord');ln.new(tc.outputs['Object'],ns.inputs['Vector'])
    b1=nd.new('ShaderNodeBump');b1.inputs['Distance'].default_value=.0006;b1.inputs['Strength'].default_value=.35;ln.new(ns.outputs[0],b1.inputs['Height'])
    b2=nd.new('ShaderNodeBump');b2.inputs['Distance'].default_value=.011;b2.inputs['Strength'].default_value=1;ln.new(T['h'].outputs[0],b2.inputs['Height']);ln.new(b1.outputs[0],b2.inputs['Normal']);ln.new(b2.outputs[0],b.inputs['Normal'])
    return m
def garment(n,box):
    q=np.load(n+'.npz');V=q['V'].astype(float);F=q['F'];pat=q['pat'];sd=q['side']
    import bmesh
    if n=='pants':
        V=np.array(V,float);E=np.unique(np.sort(np.concatenate([F[:,[i,(i+1)%F.shape[1]]] for i in range(F.shape[1])]),1),axis=0);E=E[E[:,0]!=E[:,1]]
        up=(V[:,2]>.8)&(V[:,2]<1.08);ym=np.median(V[up,1]);xm=np.abs(V[up,0]).max()
        w=np.clip((V[:,2]-.80)/.05,0,1)*np.clip((1.10-V[:,2])/.03,0,1)*np.clip((.085-np.abs(V[:,1]-ym))/.03,0,1)*(np.abs(V[:,0])>xm*.6)
        dg=np.bincount(E.ravel(),minlength=len(V)).clip(1)[:,None]
        for _ in range(80):
            A=np.zeros_like(V);np.add.at(A,E[:,0],V[E[:,1]]);np.add.at(A,E[:,1],V[E[:,0]]);V+=w[:,None]*(.5 if _%2==0 else -.52)*(A/dg-V)
        w=np.clip((V[:,2]-.12)/.08,0,1)*np.clip((1.02-V[:,2])/.06,0,1)*np.clip((.11-np.abs(V[:,1]-ym))/.05,0,1)*(np.abs(V[:,0])>.19)
        for _ in range(45):
            A=np.zeros_like(V);np.add.at(A,E[:,0],V[E[:,1]]);np.add.at(A,E[:,1],V[E[:,0]]);V+=w[:,None]*.5*(A/dg-V)
        w=np.clip((V[:,2]-.10)/.06,0,1)*np.clip((.80-V[:,2])/.05,0,1)*np.clip((.045-np.abs(V[:,0]))/.025,0,1)
        for _ in range(30):
            A=np.zeros_like(V);np.add.at(A,E[:,0],V[E[:,1]]);np.add.at(A,E[:,1],V[E[:,0]]);D_=w[:,None]*.5*(A/dg-V);D_[:,0]*=.35;V+=D_
        for sg in (1,-1):
            k=(V[:,0]*sg>0)&(w>.3);b=np.round(V[:,2]/.02).astype(int)
            mn={j:np.abs(V[k&(b==j),0]).min() for j in np.unique(b[k])}
            js=np.array(sorted(mn));of=np.convolve(np.pad([mn[j] for j in js],2,'edge'),np.ones(5)/5,'valid')-.006
            V[:,0]-=sg*(V[:,0]*sg>0)*w*np.interp(V[:,2],js*.02,of)
        for sg in (1,-1):
            b=np.round(V[:,2]/.02).astype(int);k=(V[:,0]*sg>.12)&(V[:,2]>.03)&(V[:,2]<1.12);js=np.unique(b[k])
            mx=np.array([(V[k&(b==j),0]*sg).max() for j in js]);mx=np.convolve(np.pad(mx,1,'edge'),np.ones(3)/3,'valid')
            hd=np.interp(js*.02,[.105,.22,.36,.57,.78,.92,1.0,1.06],[.268,.287,.290,.282,.265,.248,.228,.212]);ow=np.clip((js*.02-.06)/.10,0,1)*np.clip((1.10-js*.02)/.08,0,1)
            dl=np.interp(V[:,2],js*.02,(hd-mx)*ow);mxv=np.interp(V[:,2],js*.02,mx);u_=np.clip((V[:,0]*sg-.05)/(mxv-.05),0,1);V[:,0]+=sg*(V[:,0]*sg>.05)*dl*u_
            print('fark cm',np.round((hd-mx)[::6]*100,1))
        print('duzelen',int((w>0).sum()),flush=True)
    bm=bmesh.new();vs=[bm.verts.new(v) for v in V];bm.verts.index_update()
    for f in F:
        try: bm.faces.new([vs[a] for a in f])
        except ValueError: pass
    n0=len(bm.faces);r_=bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=10);bmesh.ops.triangulate(bm,faces=r_['faces']);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    F=np.array([[v.index for v in f.verts] for f in bm.faces]);print(n,'kapanan',len(F)-n0,flush=True);bm.free();q=dict(V=V,F=F,pat=pat,side=sd)
    if 1:
        E=np.unique(np.sort(np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0);cnt=np.bincount(E.ravel(),minlength=len(V))[:,None]
        ec={};[ec.__setitem__(e,ec.get(e,0)+1) for f in F for e in (tuple(sorted((f[0],f[1]))),tuple(sorted((f[1],f[2]))),tuple(sorted((f[2],f[0]))))]
        bd=np.zeros(len(V),bool);bd[[a for e,c in ec.items() if c==1 for a in e]]=True
        if n=='hoodie':
            kj=json.load(open('kal.json'));te=(np.stack([np.abs(pat[:,0]),pat[:,1]],1)-np.array(kj['c0']))@np.array(kj['U'])-kj['Lc']
            bd&=((sd<2)&(((np.abs(pat[:,0])<.36)&(pat[:,1]<1.0655))|((np.abs(pat[:,0])>.4)&(te>-.002))))|((sd==2)&(np.abs(pat[:,0])>.995))|((np.abs(pat[:,0])<.004)&(pat[:,1]>1.6)&(sd==0))
        else: bd&=(pat[:,1]<.026)|(pat[:,1]>1.268)
        BE=E[bd[E[:,0]]&bd[E[:,1]]&(sd[E[:,0]]<2)&(sd[E[:,1]]<2)];bc=np.bincount(BE.ravel(),minlength=len(V))
        for _ in range(14):
            S=np.zeros_like(V);np.add.at(S,BE[:,0],V[BE[:,1]]);np.add.at(S,BE[:,1],V[BE[:,0]]);ok=(bc>=2)&((np.abs(pat[:,0])<.36)|(n!='hoodie')|(_<2));V[ok]+=.45*(S[ok]/bc[ok][:,None]-V[ok])
        w=np.where((sd==2)&~bd,np.clip((pat[:,1]-.72)/.15,0,1)*np.clip((.55-np.abs(pat[:,0]))/.25,0,1),0)[:,None]*.6
        def lap(V,w):
            S=np.zeros_like(V);np.add.at(S,E[:,0],V[E[:,1]]);np.add.at(S,E[:,1],V[E[:,0]]);return V+w*(S/cnt-V)
        for _ in range(16 if n=='hoodie' else 0): V=lap(V,w)
        fr_=(~bd)[:,None]*1.
        seam=np.zeros(len(V));mx_=np.array([len(set(int(sd[a]) for a in f)&{0,1})==2 for f in F]);b1=np.unique(F[(sd[F].max(1)==1)]);b0=np.zeros(len(V),bool);b0[b1]=True;seam[(sd==0)&b0]=1
        for _k in range(4):
            nb=np.zeros(len(V));np.maximum.at(nb,E[:,0],seam[E[:,1]]);np.maximum.at(nb,E[:,1],seam[E[:,0]]);seam=np.maximum(seam,nb*.78)
        if n=='hoodie': seam=seam*np.where((sd<2)&(np.abs(pat[:,0])>.4),np.clip((-.072-te)/.02,0,1),1)
        for _ in range(14): V=lap(V,(.5 if n=='hoodie' or _%2==0 else -.52)*fr_*seam[:,None])
        if n=='hoodie':
            kj=json.load(open('kal.json'));tt=(np.stack([np.abs(pat[:,0]),pat[:,1]],1)-np.array(kj['c0']))@np.array(kj['U'])-kj['Lc']
            km=np.where((sd<2)&(np.abs(pat[:,0])>.4),np.clip(1-np.abs(tt+.115)/.075,0,1),0)*np.clip(seam*1.6,0,1)
            for _ in range(45): V=lap(V,.55*fr_*km[:,None])
        for _ in range(8): V=lap(lap(V,.5*fr_),-.53*fr_)
        q=dict(V=V,F=F,pat=pat,side=sd)
    m=cloth(n,box);o=mk(n,V,F,m);me=o.data
    ul=me.uv_layers.new(name='UV');W=box[2]-box[0];H=box[3]-box[1];uv=np.zeros((len(F)*3,2))
    for i,f in enumerate(F):
        body=[a for a in f if sd[a]<2]
        back=max(sd[a] for a in f)==1
        for k,a in enumerate(f):
            x,z=pat[a]
            if sd[a]==2 or len(body)<3: 
                x,z=(pat[a][0]*.26,1.15+.38*pat[a][1]) if sd[a]==2 else (np.sign(pat[a][0])*.13,1.15); u=(x-box[0])/W;v=(z-box[1])/H/2
            else: u=(x-box[0])/W;v=(z-box[1])/H/2+(0 if back else .5)
            uv[i*3+k]=(u,v)
    ul.data.foreach_set('uv',uv.ravel().astype('f4'))
    so=o.modifiers.new('k','SOLIDIFY');so.thickness=.0045;so.offset=1;so.use_even_offset=False
    sb=o.modifiers.new('s','SUBSURF');sb.levels=sb.render_levels=1
    return o,q
HB=(-.88,.82,.88,1.86);PB=(-.42,.01,.42,1.29)
ho,hq=garment('hoodie',HB);po,pq=garment('pants',PB)
def normals(V,F):
    n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);N=np.zeros_like(V)
    for k in range(3): np.add.at(N,F[:,k],n)
    return N/np.maximum(np.linalg.norm(N,axis=1),1e-9)[:,None]
def locate(q,x,z):
    V=q['V'].astype(float);F=q['F'];pat=q['pat'];sd=q['side'];k=np.array([sd[f].min()==0 and sd[f].max()<1 for f in F]);G=F[k];a,b,c=pat[G[:,0]],pat[G[:,1]],pat[G[:,2]]
    p=np.array([x,z]);D=(b[:,1]-c[:,1])*(a[:,0]-c[:,0])+(c[:,0]-b[:,0])*(a[:,1]-c[:,1]);l1=((b[:,1]-c[:,1])*(p[0]-c[:,0])+(c[:,0]-b[:,0])*(p[1]-c[:,1]))/D;l2=((c[:,1]-a[:,1])*(p[0]-c[:,0])+(a[:,0]-c[:,0])*(p[1]-c[:,1]))/D;l3=1-l1-l2
    i=np.argmax(np.minimum(np.minimum(l1,l2),l3));N=normals(V,F)[G[i]];w=np.array([l1[i],l2[i],l3[i]]);return w@V[G[i]],(lambda n:n/np.linalg.norm(n))(w@N)
steel=mat('zimba',(.75,.75,.76),.18,1)
bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=10,radius=1);sp=bpy.context.object;sp.data.materials.append(steel);sp.data.shade_smooth();sm=sp.data;bpy.data.objects.remove(sp)
cen=np.array([0,0,1.2])
def stud(q,x,z,r):
    p,n=locate(q,x,z);
    if n@(p-np.array([0,0,p[2]]))<0:n=-n
    o=bpy.data.objects.new('z',sm);sc.collection.objects.link(o);o.parent=root;o.location=p+n*.0055;o.rotation_euler=Vector(n).to_track_quat('Z','Y').to_euler();o.scale=(r,r,r*.62)
for sg in (1,-1):
    for t in np.linspace(.07,.86,5): stud(hq,sg*((.15+(.215-.15)*t)-.015),1.38+(1.215-1.38)*t-.006,.0068)
    for x,z in ((.148,1.19),(.165,1.158),(.186,1.125),(.206,1.095),(.236,1.065)): stud(pq,sg*x,z,.0066)
def cord(x,z0,z1):
    pts=[]
    for i,zz in enumerate(np.linspace(z0,z1,16)):
        p,n=locate(pq,x*(1+.35*i/15)+.004*math.sin(i*.6),zz);n=n if n[1]<0 else -n;pts.append(p+n*(.0095+.002*math.sin(i*.9)))
    c=bpy.data.curves.new('ip','CURVE');c.dimensions='3D';c.bevel_depth=.0034;s_=c.splines.new('NURBS');s_.points.add(15);s_.use_endpoint_u=True
    for i,p in enumerate(pts): s_.points[i].co=(*p,1)
    o=bpy.data.objects.new('ip',c);sc.collection.objects.link(o);o.parent=root;c.materials.append(ipm)
ipm=mat('ip',(.018,.018,.019),.8)
cord(.030,1.24,.93);cord(-.030,1.24,.955)
# sac: kapusondan gogse inen iki tutam
from mathutils.bvhtree import BVHTree
bt=BVHTree.FromPolygons([Vector(v) for v in hq['V']],hq['F'].tolist())
def yz(x,z):
    h=bt.ray_cast(Vector((x,-1,z)),Vector((0,1,0)));return h[0].y if h[0] else -.1
sac=mat('sac',(.34,.34,.36),.22,1);rg=np.random.default_rng(5)
# kapuson agzinin alt ucu (V) : on orta cizgide yuzeyin basladigi yukseklik
zs_=np.arange(1.60,1.80,.004);vv=[z for z in zs_ if yz(0.0,z)<-.06 and bt.ray_cast(Vector((0,-1,z)),Vector((0,1,0)))[0]];zv=max([z for z in vv if yz(0.0,z)<-.075] or [1.70]);print('V',zv,[round(yz(0.,z),3) for z in (1.62,1.66,1.70,1.74,1.78)],[round(yz(.05,z),3) for z in (1.62,1.66,1.70,1.74,1.78)])
def acik(z): # yaka acikliginin yari genisligi
    for x in np.arange(0,.12,.004):
        if yz(x,z)<-.05: return x
    return .12
print('aciklik',[(round(z,2),round(acik(z),3)) for z in np.arange(1.68,1.88,.02)])
c=bpy.data.curves.new('sac','CURVE');c.dimensions='3D';c.bevel_depth=.0027;c.bevel_resolution=1;c.resolution_u=3
for sg in (1,-1):
    for i in range(80):
        u=rg.uniform(-1,1);d_=rg.uniform(0,1);zb=1.41+.03*u*u+rg.uniform(0,.05);ph=rg.uniform(0,6.28)
        n_=28;s_=c.splines.new('NURBS');s_.points.add(n_-1);s_.use_endpoint_u=True;s_.order_u=4
        for k_ in range(n_):
            t=k_/(n_-1);z_=1.88+(zb-1.88)*t;e_=z_-zv
            xc=np.interp(e_,[-.30,-.20,-.12,-.06,-.01,.04,.08,.19],[.082,.092,.086,.066,.042,.024,.034,.066]);wd=np.interp(e_,[-.30,-.22,-.12,-.04,.03,.19],[.012,.024,.027,.021,.011,.008])
            x_=xc+u*wd+.004*math.sin(7*t+ph*.3)
            if e_>.03: x_=min(x_,max(.012,acik(z_)-.004-.010*d_))
            m_=np.clip((.075-e_)/.05,0,1);m_=m_*m_*(3-2*m_)
            yf=min([yz(sg*(x_+a_),z_+b_) for a_ in (-.01,0,.01,.02) for b_ in (-.015,0,.015)]+[-.085])
            y_=-.062*(1-m_)+(yf-.006-.014*d_*(1-u*u)**.5)*m_
            q=s_.points[k_];q.co=(sg*x_,y_,z_,1);q.radius=1.0*(1-.8*max(0,(t-.7)/.3))
o=bpy.data.objects.new('sac',c);sc.collection.objects.link(o);o.parent=root;c.materials.append(sac)
# kapuson ici koyu kalir; fon
if 'kaydet' in A: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A['kaydet']));sys.exit()
bg=bpy.data.materials.new('fon');nd,ln,b=nodes(bg);b.inputs['Base Color'].default_value=(.36,.36,.375,1);b.inputs['Roughness'].default_value=.9;b.inputs['Specular IOR Level'].default_value=.1
V=[];n=40;prof=[(-8,0)]+[(1.6+1.6*math.sin(a),1.6-1.6*math.cos(a)) for a in np.linspace(0,math.pi/2,n)]+[(3.2,9)]
for y,z in prof: V+=[(-12,y,z),(12,y,z)]
mk('fon',V,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(len(prof)-1)],bg,par=None)
# donen logo
from PIL import Image as I
lr=bpy.data.objects.new('lr',None);sc.collection.objects.link(lr);lr.location=(0,0,2.33)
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
tz=1.20;D=6.7;c.location=(0,-D,1.32);c.rotation_euler=(Vector((0,0,tz))-Vector(c.location)).to_track_quat('-Z','Y').to_euler()
r=sc.render;r.engine='CYCLES';y=sc.cycles;y.samples=SPP;y.use_adaptive_sampling=True;y.adaptive_threshold=.03;y.use_denoising=True;y.denoiser='OPENIMAGEDENOISE';y.denoising_prefilter='FAST';y.max_bounces=5;y.diffuse_bounces=2;y.glossy_bounces=3;y.transmission_bounces=0;y.caustics_reflective=False;y.caustics_refractive=False;y.sample_clamp_indirect=3;y.seed=1
r.use_persistent_data=True;r.resolution_x=int(1080*SC);r.resolution_y=int(1920*SC);r.threads_mode='AUTO'
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=float(A.get('e',0))
os.makedirs(OUT,exist_ok=True)
for f in fr if A.get('all') is None else range(int(A['all'].split('-')[0]),int(A['all'].split('-')[1])):
    p=f'{OUT}/{f:04}.png'
    if os.path.exists(p) and 'all' in A: continue
    a=-2*math.pi*f/N;root.rotation_euler.z=a;lr.rotation_euler.z=a;r.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
