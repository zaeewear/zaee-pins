import sys
import atolye
from atolye import *
for o in [o for o in sc.objects if o.name.split('.')[0]=='box']:bpy.data.objects.remove(o)
ON=os.path.basename(sys.argv[0]).split('-')[0]+'_'  # sahneler aynı anda çekilirken dosyalar karışmasın
def getb(p,i):
    # sitedeki en büyük boy (2600 px üstü)
    f=f'prodb/{p[:90]}-{i}.png'
    if not os.path.exists(f):
        b=subprocess.run(['curl','-sL',f'https://cdn.myikas.com/images/{J[p][i]}/image_3840.webp'],capture_output=True).stdout;Image.open(io.BytesIO(b)).convert('RGB').save(f)
    return Image.open(f)
def crop(slug,i,tw,th,b=(0,0,1,1),bias=.3):
    a=getb(slug,i);W,H=a.size;a=a.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H)));k=max(tw/a.width,th/a.height);a=a.resize((math.ceil(a.width*k),math.ceil(a.height*k)),Image.LANCZOS);x=(a.width-tw)//2;y=int((a.height-th)*bias);print(slug,i,'büyütme %.2f'%k);return a.crop((x,y,x+tw,y+th))
def duvar(t,boy=2.0,off=(0,0),sat=1,val=1,nrm=1.,W=4,kab=.6):
    bpy.ops.mesh.primitive_plane_add(size=W);o=bpy.context.object;m,nt,b=mat('duvar');N=nt.nodes;uv=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(W/boy,)*3;mp.inputs['Location'].default_value=(*off,0);nt.links.new(uv.outputs['UV'],mp.inputs[0])
    def T(s,c):x=N.new('ShaderNodeTexImage');x.image=bpy.data.images.load(f'{atolye.S if False else os.getcwd()}/ph/{t}_{s}_4k.jpg');x.interpolation='Cubic';nt.links.new(mp.outputs[0],x.inputs[0]);x.image.colorspace_settings.name='sRGB' if c else 'Non-Color';return x.outputs[0]
    h=N.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val;nt.links.new(T('diff',1),h.inputs['Color']);nt.links.new(h.outputs[0],b.inputs['Base Color']);nt.links.new(T('rough',0),b.inputs['Roughness']);n=N.new('ShaderNodeNormalMap');n.inputs[0].default_value=nrm;nt.links.new(T('nor_gl',0),n.inputs['Color']);bu=N.new('ShaderNodeBump');bu.inputs['Strength'].default_value=kab;bu.inputs['Distance'].default_value=.012*boy/2;nt.links.new(T('disp',0),bu.inputs['Height']);nt.links.new(n.outputs[0],bu.inputs['Normal']);nt.links.new(bu.outputs[0],b.inputs['Normal']);o.data.materials.append(m);return o
def baski(n,im,x,y,w,rot,kiv=(0,0,0,0),z=.0008,parlak=.38,dalga=.0011):
    n=ON+n;im.save(f'tex/{n}.png');e=sheet3(n,x,y,w,w*im.height/im.width,rot,z,kiv,dalga,parlak,False,sp=.45,thick=.00022,nx=110,ny=110);q=e.modifiers.new('k','EDGE_SPLIT');q.split_angle=math.radians(40);return e  # keskin kâğıt kenarı
def maske(n,x,y,L_,rot,z=.0016,w=.024,seed=1,col=(226,208,164)):
    # kâğıt maskeleme bandı: krepe doku, elle yırtılmış uçlar, altını hafif gösterir
    n=ON+n;P=9000;H_=int(w*P);W_=int(L_*P);r=np.random.default_rng(seed);cr=cv2.GaussianBlur(r.normal(0,1,(H_,W_)).astype('f4'),(0,0),sigmaX=1.5,sigmaY=14);cr/=cr.std();lo=cv2.GaussianBlur(r.normal(0,1,(H_,W_)).astype('f4'),(0,0),40);lo/=lo.std();c=np.array(col,'f4')[None,None]*(1+.028*cr+.02*lo)[...,None];al=np.full((H_,W_),.90,'f4')+.025*lo
    xx=np.arange(W_)[None]
    for s in(0,1):
        e=np.cumsum(r.normal(0,1.5,H_));e=e-e.mean()+r.normal(0,1.8,H_)+np.linspace(-1,1,H_)*r.uniform(-22,22);e=(e-e.min()+3)[:,None];d=(xx if s==0 else W_-1-xx)-e;al*=np.clip(d/2.5,0,1);fr=np.clip(1-d/9,0,1)*(d>0);c=c*(1-fr[...,None]*.5)+np.array([244,234,206])*fr[...,None]*.5
    Image.fromarray(np.dstack([c.clip(0,255).astype(np.uint8),(al.clip(0,1)*255).astype(np.uint8)])).save(f'tex/{n}.png');Image.fromarray(np.uint8((cr*32+128).clip(0,255))).save(f'tex/{n}h.png')
    m,nt,b=pmat(n,.72,True,.25);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{os.getcwd()}/tex/{n}h.png');t.image.colorspace_settings.name='Non-Color';bumps(nt,b,[(t.outputs[0],.5,.00012)]);o=R(0,99);ra=math.radians(rot)
    # bant gerçek yüzeye yapışır: altındaki kâğıt ya da duvar yüksekliği ölçülür, kenarda yumuşak iner
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();dg.update();nx,ny=90,30;A=np.zeros((ny+1,nx+1),'f4')
    for j in range(ny+1):
        for i in range(nx+1):
            px,py=(i/nx-.5)*L_,(j/ny-.5)*w;h=sc.ray_cast(dg,Vector((x+px*math.cos(ra)-py*math.sin(ra),y+px*math.sin(ra)+py*math.cos(ra),.3)),Vector((0,0,-1)));A[j,i]=h[1].z if h[0] else 0
    B=np.maximum(cv2.GaussianBlur(cv2.dilate(A,np.ones((9,9))),(0,0),1.8),cv2.dilate(A,np.ones((7,7))))+.00034
    return grid(n,x,y,L_,w,ra,lambda u,t_,px,py:float(B[min(ny,round(t_*ny)),min(nx,round(u*nx))])+.00010*noise.noise(Vector((px*60+o,py*60,0))),m,nx,ny)
def isik(hdr,st,rz,ry=math.pi/2):
    # duvar z yukarı bakıyor: haritanın ufku kameranın arkasına gelsin diye çevrilir
    w=sc.world or bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputWorld');b=nt.nodes.new('ShaderNodeBackground');e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(f'{os.getcwd()}/ph/{hdr}.hdr');c=nt.nodes.new('ShaderNodeTexCoord');g=nt.nodes.new('ShaderNodeVectorMath');a=nt.nodes.new('ShaderNodeMapping');a.vector_type='POINT'
    a.inputs['Rotation'].default_value=(math.pi/2,0,0);a2=nt.nodes.new('ShaderNodeMapping');a2.inputs['Rotation'].default_value=(0,0,rz);nt.nodes.remove(g);nt.links.new(c.outputs['Generated'],a.inputs[0]);nt.links.new(a.outputs[0],a2.inputs[0]);nt.links.new(a2.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],b.inputs[0]);b.inputs[1].default_value=st;nt.links.new(b.outputs[0],o.inputs[0])
def cek(loc,look,fov,roll=0,exp=0,f=5.6):
    # 16 bit, gürültüsü tam silinmemiş ham çekim
    s=sc.render.image_settings;s.file_format='PNG';s.color_depth='16';_r=bpy.app.handlers.render_pre
    def ayar(*a):pass
    shoot(loc,look,fov,roll=roll,exp=exp,fstop=f)
def logob(w):
    # büyük boyda pürüzsüz logo maskesi (siyah=255)
    l=LOGO.convert('L');k=4*w/l.width;l=l.resize((4*w,int(l.height*k)),Image.BICUBIC);a=255-cv2.GaussianBlur(np.array(l),(0,0),max(2,k*.8));return Image.fromarray(np.uint8(a>127)*255).resize((w,l.height//4),Image.LANCZOS)
def foto(slug,i,w=1800,h=2400,b=(0,0,1,1),k=70,bias=.3,kagit=(246,245,241)):im=Image.new('RGB',(w,h),kagit);im.paste(crop(slug,i,w-2*k,h-2*k,b,bias),(k,k));return im
# ---- ürün rengi koruması: fotoğraflar ayrı katmanda, ışıksız ve ton eşlemesiz basılır
_BASKI=[];_baski0=baski
def baski(*a,**k):e=_baski0(*a,**k);_BASKI.append(e);return e
def cek(loc,look,fov,roll=0,exp=0,f=5.6):
    s=sc.render.image_settings;s.file_format='PNG';s.color_depth='16'
    shoot(loc,look,fov,roll=roll,exp=exp,fstop=f)
    ho=bpy.data.materials.new('ho');ho.use_nodes=True;n=ho.node_tree;n.nodes.clear();o=n.nodes.new('ShaderNodeOutputMaterial');h=n.nodes.new('ShaderNodeHoldout');n.links.new(h.outputs[0],o.inputs[0])
    for ob in sc.objects:
        if ob.type!='MESH' or ob in _BASKI:continue
        al=[m for m in ob.data.materials if m and m.name.startswith(ON)]
        if al:   # bant: saydamlığı korunan örtücü
            nt=al[0].node_tree;t=[x for x in nt.nodes if x.type=='TEX_IMAGE' and not x.image.name.split('.')[0].endswith('h')][0];hh=nt.nodes.new('ShaderNodeHoldout');tr=nt.nodes.new('ShaderNodeBsdfTransparent');mx=nt.nodes.new('ShaderNodeMixShader');nt.links.new(t.outputs['Alpha'],mx.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(hh.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0].inputs[0])
        else:ob.data.materials.clear();ob.data.materials.append(ho)
    for ob in _BASKI:
        nt=ob.data.materials[0].node_tree;t=[x for x in nt.nodes if x.type=='TEX_IMAGE'][0];t.interpolation='Cubic';e=nt.nodes.new('ShaderNodeEmission');nt.links.new(t.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0].inputs[0])
    v=sc.view_settings;v.look='None';v.view_transform='Standard';v.exposure=0;v.gamma=1;sc.render.film_transparent=True;s.color_mode='RGBA';sc.camera.data.dof.use_dof=False;y=sc.cycles;y.use_denoising=False;y.use_adaptive_sampling=False;y.samples=max(24,SPP);y.pixel_filter_type='BLACKMAN_HARRIS';y.filter_width=1.1;y.max_bounces=0;sc.render.filepath=OUT.replace('.png','-foto.png');bpy.ops.render.render(write_still=True)
