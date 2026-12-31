# konsept 3 ve 4 eşyaları: dizüstü, tablet, defter, lamba, buruşuk kâğıt, kupa; ekranlar özgün pikselle basılır
from masa import *
from mathutils import Matrix
def grup(fn,x,y,z,rot,tilt=0):
    bas=set(sc.objects);r=fn();yeni=[o for o in sc.objects if o not in bas];bpy.context.view_layer.update();M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X')
    for o in yeni:o.matrix_world=M@o.matrix_world
    return r
def yuv(w,h,r,z0,z1,m,bev,cx=0,cy=0,seg=16):
    P=[]
    for a_,b_,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(seg+1):a=math.radians(a0+90*k/seg);P.append((cx+a_+r*math.cos(a),cy+b_+r*math.sin(a)))
    n=len(P);V=[(x,y,z0) for x,y in P]+[(x,y,z1) for x,y in P];o=obj('yv',V,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,smooth=False)
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3;q.limit_method='ANGLE'
    return o
def resim(n,yol,rough=.6,em=0,alpha=False,sp=.4):
    m,nt,b=mat(n);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(yol);t.interpolation='Cubic';t.extension='EXTEND';b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=sp
    if em:b.inputs['Base Color'].default_value=(0,0,0,1);nt.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em
    else:nt.links.new(t.outputs[0],b.inputs['Base Color'])
    if alpha:nt.links.new(t.outputs[1],b.inputs['Alpha'])
    return m
def dort(w,h,z,m,cx=0,cy=0):return obj('dort',[(cx-w/2,cy-h/2,z),(cx+w/2,cy-h/2,z),(cx+w/2,cy+h/2,z),(cx-w/2,cy+h/2,z)],[(0,1,2,3)],m,uv=[(0,0),(1,0),(1,1),(0,1)],smooth=False)
def metal(n,c,r=.36):
    m,nt,b=mat(n);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Metallic'].default_value=.92;b.inputs['Roughness'].default_value=r;bumps(nt,b,[(noisen(nt,2600,3),.05,.00004)]);return m
TUS=['"1234567890*-','QWERTYUIOPĞÜ','ASDFGHJKLŞİ,','<ZXCVBNMÖÇ.']
def dizustu(ekran,gov=(.10,.10,.108),aci=112,parlak=1.):
    W,D=.312,.222;g=metal('dg',gov);kr=simple('dk',(.008,.008,.009),.5);tu=simple('tus',(.012,.012,.013),.42);cam=simple('dcam',(.004,.004,.005),.10,0,Coat_Weight=.5)
    yuv(W,D,.012,.0012,.0118,g,.0022);[yuv(.02,.005,.002,0,.0014,kr,0,sx*.12,sy*.09) for sx in(-1,1) for sy in(-1,1)]
    yuv(.274,.106,.004,.0117,.01185,kr,0,0,.036)
    # iz yüzeyi
    yuv(.134,.083,.006,.0117,.01192,metal('ip',tuple(v*1.12 for v in gov),.30),.0001,0,-.0635)
    P=.0190;k=.0163;yt=[];y0=.036+.0425
    def tus(cx,cy,w,h,t='',s=1):yuv(w,h,.0018,.0118,.0131,tu,.0004,cx,cy,5);yt.append((cx,cy,t,s))
    for i in range(14):tus(-.1295+i*.01992,y0+.0020,.0172,.0095,['esc']+['F%d'%q for q in range(1,13)]+[''],.55) if 0 else tus(-.1295+i*.01992,y0+.0020,.0172,.0095,'esc' if i==0 else 'F%d'%i if i<13 else '',.5)
    L=.1368
    for r,(row,off,son) in enumerate(((TUS[0],0,0),(TUS[1],.0095,0),(TUS[2],.0142,0),(TUS[3],.0060,0))):
        y=y0-.0145-r*P;x=-L
        if r:w=.0163+off+(0 if r<3 else -.001);tus(x+w/2,y,w,k,['','tab','caps','⇧'][r] if r<3 else '',.5);x+=w+.0027
        for c in row:tus(x+k/2,y,k,k,c);x+=P
        if x<L-.006:tus((x+L)/2,y,L-x,k,'')
    y=y0-.0145-4*P+.0004;x=-L
    for w,t in((k,'fn'),(k,'ctrl'),(k,'alt'),(.0205,'cmd'),(.0940,''),(.0205,'cmd'),(k,'alt')):tus(x+w/2,y,w,k,t,.5);x+=w+.0027
    q=(L-x-2*.0027)/3;tus(x+q/2,y-k/4,q,k/2-.0004);x+=q+.0027;tus(x+q/2,y-k/4,q,k/2-.0004);tus(x+q/2,y+k/4,q,k/2-.0004);x+=q+.0027;tus(x+q/2,y-k/4,q,k/2-.0004)
    S=9000;im=Image.new('RGBA',(int(.274*S),int(.106*S)),(225,225,228,0));d=ImageDraw.Draw(im)
    for cx,cy,t,s in yt:
        if t:d.text(((cx+.137)*S,(.106/2-(cy-.036))*S),t,font=F('Jost.ttf',int((62 if len(t)==1 else 32)),500),fill=(232,232,235,255),anchor='mm')
    im.save(f'tex/{ON}tus.png');dort(.274,.106,.01325,resim('tuy',f'tex/{ON}tus.png',.5,alpha=True),0,.036)
    # hoparlör delikleri yerine ince menteşe
    b=boru([(-.12,.0042),(.12,.0042)],kr,24);b.matrix_world=Matrix.Translation((0,D/2-.004,.0105))
    def kapak():
        H=.214;yuv(W,H,.012,-.0052,0,g,.0018,0,H/2);yuv(W-.003,H-.003,.011,-.0002,.0003,cam,.0002,0,H/2);w=W-.016;h=w*1864/2880;e=dort(w,h,.00042,resim('ekr',f'tex/{ekran}',.09,parlak,sp=.35),0,H/2+.0015);return e
    return grup(kapak,0,D/2-.004,.0125,0,aci-2)
def tablet(ekran,w=.262,h=.190,gov=(.06,.06,.065),parlak=1.):
    g=metal('tg',gov);cam=simple('tcam',(.004,.004,.005),.08,0,Coat_Weight=.6);yuv(w,h,.012,.0004,.0062,g,.0016);yuv(w-.0016,h-.0016,.0112,.0060,.0065,cam,.0003);return dort(w-.018,h-.018,.0066,resim('tekr',f'tex/{ekran}',.08,parlak,sp=.35))
def defter(fn,w=.176,h=.250,kap=(.012,.012,.014)):
    # açık defter: x=0 dikiş; iki sayfa tek doku
    K=simple('kapak',kap,.55);yuv(2*w+.010,h+.008,.006,0,.0022,K,.0006);H_=.0085;zf=lambda x,y:.0024+H_*(1-math.exp(-abs(x)/.0065))*(1+.10*math.exp(-abs(x)/.05))-.0022*(abs(x)/w)**3+.0005*math.sin(y*21+x*9)*(abs(x)/w)**2
    xs=np.r_[-np.linspace(1,0,60)**1.6,np.linspace(0,1,60)[1:]**1.6]*w;ys=np.linspace(-h/2,h/2,40);V=[];U=[]
    for x in xs:
        for y in ys:V.append((x,y,zf(x,y)+.0011*(abs(x)/w)**1.5));U.append(((x+w)/(2*w),(y+h/2)/h))
    n=len(ys);Fc=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(len(xs)-1) for j in range(n-1)];sf=obj('sayfa',V,Fc,resim('sayfa',f'tex/{fn}',.78,sp=.2),uv=U)
    # sayfa kalınlığı: üst üste ince yapraklar
    pm=[simple('yp%d'%i,c,.85) for i,c in enumerate(((.80,.77,.69),(.62,.59,.52)))]
    N=9
    for i in range(N):
        s=(i+.5)/N;ex=.0006*(N-i)/N*random.uniform(.2,2.2);V=[];F_=[]
        for sg in(-1,1):
            b=len(V)
            for x in np.linspace(.0,1,16)**1.6*w:
                xx=sg*(x+ex*(x/w));z=.0022+(zf(sg*x,0)-.0024)*s
                V+=[(xx,-h/2-ex*.6,z),(xx,h/2+ex*.6,z)]
            F_+=[(b+2*q,b+2*q+2,b+2*q+3,b+2*q+1)[::sg] for q in range(15)]
        obj('yp',V,F_,pm[i%2])
    r=simple('kurdele',(.22,.010,.020),.6);V=[];n=40
    for i in range(n):u=i/(n-1);x=.0015+.018*u*u*u;y=h/2-.01-u*(h+.045);z=zf(x,0)+.0006 if y>-h/2 else max(.0006,(.0024+H_)*(1-((-h/2-y)/.022)));V+=[(x-.0022,y,z),(x+.0022,y,z)]
    obj('kr',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],r);return sf
def burusuk(x,y,r,sd,cizgili=True):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=1);o=bpy.context.object;me=o.data;n=len(me.vertices);V=np.empty(n*3,'f4');me.vertices.foreach_get('co',V);V=V.reshape(-1,3);g=np.random.default_rng(sd);R_=np.ones(n)*.86
    # düzlem kırmaları: rastgele yönlerde katlanan yüzeyler, sivri sırtlar
    for kt,am,N in((1.,.20,16),(1.,.13,46),(1.,.05,130)):
        s=g.normal(0,1,(N,3));s/=np.linalg.norm(s,axis=1)[:,None];D=V@s.T;i=np.argsort(-D,1)[:,:2];d1=np.arccos(np.clip(np.take_along_axis(D,i[:,:1],1)[:,0],-1,1));d2=np.arccos(np.clip(np.take_along_axis(D,i[:,1:],1)[:,0],-1,1));e=(d2-d1);sc_=math.sqrt(4*math.pi/N);a=g.uniform(-1,1,N)[i[:,0]];R_+=am*(np.clip(1-e/sc_*1.6,0,1)*.9-.45+a*.55*np.clip(e/sc_*2,0,1))
    V=V*R_[:,None]*np.array([1.08,.94,.86]);V=V*r;V[:,2]-=V[:,2].min()+r*.06;V[:,2]=np.maximum(V[:,2],0);me.vertices.foreach_set('co',V.ravel().astype('f4'));me.polygons.foreach_set('use_smooth',[False]*len(me.polygons));m,nt,b=mat('br%d'%sd);b.inputs['Base Color'].default_value=(.84,.82,.76,1);b.inputs['Roughness'].default_value=.85;b.inputs['Subsurface Weight'].default_value=.15;b.inputs['Subsurface Radius'].default_value=(.01,.01,.009);me.materials.append(m);o.location=(x,y,.0004);o.rotation_euler=(0,0,sd);return o
def lamba(x,y,hx,hy,hz,col=(.012,.012,.013),W_=14,renk=(1,.70,.40),yon=(0,0,0)):
    g=simple('lam',col,.38,.2);ic=simple('lamic',(.85,.80,.70),.5);br=simple('pirinc',(.55,.36,.14),.28,.95);lathe([(0,.0004),(.066,.0004),(.068,.003),(.066,.011),(.060,.0135),(.012,.0150),(0,.0152)],x,y,0,g)
    P=[(x,y,.012),(x,y,hz*.55),(x+(hx-x)*.12,y+(hy-y)*.12,hz*.9),(x+(hx-x)*.5,y+(hy-y)*.5,hz*1.10),(hx,hy,hz+.045)]
    c=bpy.data.curves.new('ks','CURVE');c.dimensions='3D';c.bevel_depth=.0052;c.bevel_resolution=6;s=c.splines.new('BEZIER');s.bezier_points.add(len(P)-1)
    for p,q in zip(s.bezier_points,P):p.co=q;p.handle_left_type=p.handle_right_type='AUTO'
    c.materials.append(g);o=bpy.data.objects.new('ks',c);sc.collection.objects.link(o)
    bas=set(sc.objects);lathe([(.014,.052),(.018,.050),(.022,.040),(.052,.006),(.066,-.030),(.070,-.052),(.0705,-.054)],0,0,0,g,120);lathe([(.0695,-.054),(.0688,-.050),(.0645,-.030),(.050,.004),(.020,.037),(0,.038)],0,0,0,ic,120);lathe([(0,.052),(.012,.052),(.014,.056),(.012,.070),(0,.071)],0,0,0,br,40)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=.021,location=(0,0,-.012));o=bpy.context.object;em=bpy.data.materials.new('ampul');em.use_nodes=True;b=em.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*renk,1);b.inputs['Emission Strength'].default_value=22;o.data.materials.append(em)
    l=bpy.data.lights.new('l','SPOT');l.energy=W_;l.color=renk;l.spot_size=math.radians(150);l.spot_blend=.9;l.shadow_soft_size=.022;lo=bpy.data.objects.new('l',l);lo.location=(0,0,-.036);sc.collection.objects.link(lo)
    yeni=[o for o in sc.objects if o not in bas];bpy.context.view_layer.update();d=(Vector((hx,hy,hz))-Vector(yon)).normalized();M=Matrix.Translation((hx,hy,hz))@d.to_track_quat('Z','Y').to_matrix().to_4x4()
    for o in yeni:o.matrix_world=M@o.matrix_world
def kupa(x,y,rot,logo,col=(.86,.85,.82),kahve=True):
    def yap():
        c=simple('sr',col,.16,0,Coat_Weight=.6);R0=.040;H=.092
        lathe([(0,.001),(.030,.001),(.034,.0025),(.0385,.010),(R0,.022),(R0,H-.003),(R0-.0008,H-.0005),(R0-.0024,H),(R0-.0038,H-.0008),(R0-.0042,H-.004),(R0-.0045,.020),(.030,.008),(0,.007)],0,0,0,c,128)
        if kahve:m=simple('kh',(.018,.007,.003),.08);lathe([(0,H-.016),(R0-.0046,H-.016)],0,0,0,m,96)
        k=bpy.data.curves.new('kp','CURVE');k.dimensions='3D';k.bevel_depth=.0052;k.bevel_resolution=8;s=k.splines.new('BEZIER');Q=[(R0-.002,0,.074),(.062,0,.076),(.071,0,.052),(.060,0,.027),(R0-.002,0,.022)];s.bezier_points.add(len(Q)-1)
        for p,q in zip(s.bezier_points,Q):p.co=q;p.handle_left_type=p.handle_right_type='AUTO'
        k.materials.append(c);o=bpy.data.objects.new('kp',k);sc.collection.objects.link(o)
        im=Image.open(f'tex/{logo}');w=.052;h=w*im.height/im.width;V=[];U=[];n=30
        for i in range(n+1):
            a=-math.pi/2+(i/n-.5)*w/R0
            for j in(0,1):V.append(((R0+.0002)*math.cos(a),(R0+.0002)*math.sin(a),.050+(j-.5)*h));U.append((i/n,j))
        obj('lg',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],resim('mlg%f'%x,f'tex/{logo}',.2,alpha=True),uv=U)
    grup(yap,x,y,.0002,rot)
def kalem_(x,y,rot,col=(.012,.012,.013),z=0):
    m=simple('tk%f'%x,col,.35,0,Coat_Weight=.3);me=simple('tkm',(.7,.7,.72),.2,1);r=.0046;L=[boru([(0,r*.6),(.001,r*.85),(.004,r),(.116,r)],m,48),boru([(.116,r),(.118,r*1.02),(.121,r)],me,48),boru([(.121,r*.98),(.134,r*.42),(.1345,r*.38)],m,48),boru([(.1345,.0011),(.138,.0004)],me,20),boru([(-.009,.0019),(-.0085,.0024),(0,.0024)],me,30)];kl=boru([(.004,.0011),(.040,.0011),(.041,.0005)],me,12);kl.matrix_world=Matrix.Translation((0,0,r+.0012));L.append(kl);yerles([o for o in L if o is not kl],x,y,z+r,rot);kl.matrix_world=Matrix.Translation((x,y,z+2*r+.001))@Matrix.Rotation(math.radians(rot),4,'Z');return L
def cek3(ekr,loc,look,fov,roll=0,exp=0,f=8,focus=None):
    """ekr=[(nesne,doku)]: ekranlar sahnede ışır; ayrıca ışıksız, özgün renkli katman olarak çekilir"""
    s=sc.render.image_settings;s.file_format='PNG';s.color_depth='16';shoot(loc,look,fov,roll=roll,exp=exp,fstop=f,focus=focus)
    ho=bpy.data.materials.new('ho');ho.use_nodes=True;n=ho.node_tree;n.nodes.clear();o=n.nodes.new('ShaderNodeOutputMaterial');h=n.nodes.new('ShaderNodeHoldout');n.links.new(h.outputs[0],o.inputs[0]);E={a.name for a,_ in ekr}
    for ob in sc.objects:
        if ob.type in('MESH','CURVE') and ob.name not in E:ob.data.materials.clear();ob.data.materials.append(ho)
    for ob,fn in ekr:
        nt=ob.data.materials[0].node_tree;em=nt.nodes.new('ShaderNodeEmission');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{os.getcwd()}/tex/{fn}');t.interpolation='Cubic';t.extension='EXTEND';nt.links.new(t.outputs[0],em.inputs[0]);nt.links.new(em.outputs[0],[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0].inputs[0])
    v=sc.view_settings;v.look='None';v.view_transform='Standard';v.exposure=0;sc.render.film_transparent=True;s.color_mode='RGBA';y=sc.cycles;y.use_denoising=False;y.use_adaptive_sampling=False;y.samples=max(24,SPP);y.max_bounces=0;y.pixel_filter_type='BLACKMAN_HARRIS';y.filter_width=1.1;sc.render.filepath=OUT.replace('.png','-foto.png');bpy.ops.render.render(write_still=True)
