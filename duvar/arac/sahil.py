import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
R=random.Random(8);UR=['coastal-club-baskili-oversize-tisort','blue-nevada-baskili-oversize-tisort','california-baskili-oversize-tisort-1'];SL=UR[0]
cr=simple('krom',(.80,.79,.77),.12,1);kre=simple('krem',(.80,.72,.58),.35);lst=simple('lastik',(.018,.018,.018),.8);bey=simple('beyaz',(.80,.78,.73),.4);ah=kaplama('ahsap','wood_table_001',1.2,(0,0),.8,1.0,.6,.1);dir_=simple('direk',(.42,.29,.17),.7)
# gövde boyası: altı petrol mavisi, üstü krem
m,nt,b=mat('boya');g=nt.nodes.new('ShaderNodeNewGeometry');s=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(g.outputs[0],s.inputs[0]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.018,.17,.19,1);mx.inputs[7].default_value=(.80,.72,.57,1);nt.links.new(ramp(nt,s.outputs[2],1.079,1.081),mx.inputs[0]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.32;b.inputs['Coat Weight'].default_value=.7;b.inputs['Coat Roughness'].default_value=.07;BO=m
X=2.0;Z0,Z1=.42,2.52;DP=1.75
def yuv(x0,x1,z0,z1,r,n=14):
    P=[]
    for cx,cz,a0,rr in((x1-r[0],z0+r[0],-90,r[0]),(x1-r[1],z1-r[1],0,r[1]),(x0+r[1],z1-r[1],90,r[1]),(x0+r[0],z0+r[0],180,r[0])):
        for i in range(n+1):a=math.radians(a0+90*i/n);P.append((cx+rr*math.cos(a),cz+rr*math.sin(a)))
    return P
D_=yuv(-X,X,Z0,Z1,(.22,.62));HX0,HX1,HZ0,HZ1=-1.28,.72,1.20,2.24;H_=yuv(HX0,HX1,HZ0,HZ1,(.07,.07),8)
# yan panel (delikli)
c=bpy.data.curves.new('p','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.012;c.bevel_depth=.006
for P in(D_,H_):
    q=c.splines.new('POLY');q.points.add(len(P)-1);[setattr(a,'co',(u,v,0,1)) for a,(u,v) in zip(q.points,P)];q.use_cyclic_u=True
c.materials.append(BO);o=bpy.data.objects.new('p',c);o.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(o)
k=len(D_);V=[(x,y,z) for y in(.0,DP) for x,z in D_];F=[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)];gen('kabuk',V,F+[tuple(range(k,2*k))],BO,None,False)
for y in(-.012,):tel([(x,y,z) for x,z in D_],.013,cr,True)
tel([(x,-.016,z) for x,z in H_],.016,cr,True)
for a,b_ in((-X+.0,HX0-.03),(HX1+.03,X-.0)):kutu(a,b_,-.026,-.008,1.068,1.092,cr,.004)
kutu(HX0-.03,HX1+.03,-.026,-.008,1.068,1.092,cr,.004)
# içerisi
yuzey((-1.7,.62,1.0),(1.3,.62,1.0),(1.3,.62,2.4),(-1.7,.62,2.4),kre,1,1);kutu(-1.6,1.2,.0,.62,1.0,1.17,ah,0);alan((-.3,.30,2.38),(-.3,.4,1.2),1.8,.2,16,(1,.80,.56))
# tezgâh
kutu(HX0-.05,HX1+.05,-.30,.02,HZ0-.045,HZ0-.008,ah,.006)
for x in(HX0+.12,HX1-.12):tel([(x,-.26,HZ0-.045),(x,-.02,HZ0-.22)],.009,cr)
# --- ürün afişleri: pencerede asılı
EK=[]
def afis(sl,O,U,Vv,w,alt=.0,ad=''):
    f=urun(sl,0);W=f.width;H=min(f.height,int(W*1.38));f=f.crop((0,0,W,H));h=w*H/W;bh=int(W*.13) if alt else 0
    A=Image.new('RGB',(W,H+bh),(238,229,208));A.paste(f,(0,0))
    if bh:c_,al=logo(SL,int(W*.26),(14,70,78));A.paste(c_,((W-c_.width)//2,H+(bh-c_.height)//2),al)
    h=w*A.height/W;fn=f'tex/sh{len(EK)}.png';A.save(fn);m,nt,b=mat('sh%d'%len(EK));t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.5
    O,U,Vv=map(Vector,(O,U,Vv));p=lambda a,b_:tuple(O+U*a-Vv*b_);q=[p(-w/2,0),p(w/2,0),p(w/2,h),p(-w/2,h)];yuzey(q[3],q[2],q[1],q[0],m,1,1);EK.append((q,A));return h
tel([(HX0+.02,.05,HZ1-.05),(HX1-.02,.05,HZ1-.05)],.010,cr)
for i,x in enumerate((-.78,.22)):
    w=.60;h=afis(UR[i],(x,.045,HZ1-.17),(1,0,0),(0,0,1),w)
    for d in(-.24,.24):kutu(x+d-.010,x+d+.010,.036,.056,HZ1-.19,HZ1-.035,dir_,.002)
# --- kapak (yukarı açık) + tente çizgileri
turu=simple('tente',(.78,.20,.05),.75);tb=simple('tenteb',(.80,.73,.60),.75);n=11;L_=.62;an=math.radians(17)
for i in range(n):
    a=HX0-.08+(HX1-HX0+.16)*i/n;b_=HX0-.08+(HX1-HX0+.16)*(i+1)/n;M_=turu if i%2==0 else tb;y1=-L_*math.cos(an);z1=HZ1+.08-L_*math.sin(an)+.02
    for dz in(0,.004):gen('t',[(a,-.01,HZ1+.10+dz),(b_,-.01,HZ1+.10+dz),(b_,y1,z1+dz),(a,y1,z1+dz)],[(0,3,2,1)],M_,None,False)
    t=np.linspace(math.pi,2*math.pi,14);cx=(a+b_)/2;r=(b_-a)/2;gen('s',[(a,y1,z1),(b_,y1,z1)]+[(cx+r*math.cos(u),y1-.002,z1-.055+.055*math.sin(u)) for u in t[::-1]],[tuple(range(16))],M_,None,False)
for x in(HX0-.07,HX1+.07):tel([(x,-L_*math.cos(an),HZ1+.10-L_*math.sin(an)),(x,-.015,HZ1-.30)],.008,cr)
# --- ZAEE harfleri gövdede
PL,o_=logo_cizgi(SL);lw=1.05
for P in PL:
    c=bpy.data.curves.new('h','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.007;c.bevel_depth=.0015;q=c.splines.new('POLY');q.points.add(len(P)-1);[setattr(a_,'co',(-lw/2+u*lw,o_*lw/2-v*lw,0,1)) for a_,(u,v) in zip(q.points,P)];q.use_cyclic_u=True;c.materials.append(bey);o=bpy.data.objects.new('h',c);o.location=(-.92,-.022,.80);o.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(o)
# --- yuvarlak pencere (sağ)
cx,cz=1.36,1.72;t=np.linspace(0,2*np.pi,60,endpoint=False);cam=simple('cam',(.02,.03,.035),.03);gen('w',[(cx+.24*math.cos(a),-.020,cz+.24*math.sin(a)) for a in t],[tuple(range(60))],cam,None,False);tel([(cx+.25*math.cos(a),-.020,cz+.25*math.sin(a)) for a in t],.020,cr,True)
# --- tekerlek
wx,wz,wr=.62,.33,.34
def disk(r0,r1,y0,y1,M_,k=64):
    t=np.linspace(0,2*np.pi,k,endpoint=False);V=[(wx+r*math.cos(a),y,wz+r*math.sin(a)) for r,y in((r0,y0),(r1,y0),(r1,y1)) for a in t];gen('d',V,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(2) for i in range(k)],M_)
t=np.linspace(0,math.pi,40);gen('cam',[(wx,-.021,wz)]+[(wx+.44*math.cos(a),-.021,max(wz+.44*math.sin(a),Z0-.01)) for a in t],[(0,i+1,i+2) for i in range(39)],simple('bosluk',(.006,.006,.007),.9),None,False);tel([(wx+.44*math.cos(a),-.028,max(wz+.44*math.sin(a),Z0)) for a in t],.017,cr)
disk(.20,wr,-.10,.14,lst);disk(.215,.275,-.104,-.10,bey);disk(.0001,.205,-.09,-.08,bey);
bpy.ops.mesh.primitive_uv_sphere_add(radius=.12,location=(wx,-.085,wz),segments=48,ring_count=24);o=bpy.context.object;o.scale=(1,.45,1);o.data.materials.append(cr);[setattr(p,'use_smooth',True) for p in o.data.polygons]
kutu(-X+.25,X-.25,.12,DP-.1,.30,.44,lst,0);kutu(-1.55,-1.47,.1,.18,-.05,.42,cr,.004);tel([(X-.1,.8,.46),(X+.75,.8,.42)],.035,cr);tel([(X+.55,.8,.42),(X+.55,.8,-.05)],.025,cr)
# --- kum
def kum(ad):
    m,nt,b=mat(ad);L=nt.links;mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.66,.54,.38,1);mx.inputs[7].default_value=(.78,.67,.50,1);L.new(ramp(nt,noise(nt,3.2,10),.3,.7),mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.93;b.inputs['Specular IOR Level'].default_value=.2
    a=nt.nodes.new('ShaderNodeBump');a.inputs['Strength'].default_value=.22;a.inputs['Distance'].default_value=.03;L.new(noise(nt,5,6),a.inputs['Height']);q=nt.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=.5;q.inputs['Distance'].default_value=.004;L.new(noise(nt,150,3),q.inputs['Height']);L.new(a.outputs[0],q.inputs['Normal']);L.new(q.outputs[0],b.inputs['Normal']);return m
from mathutils import noise as mn
nx,ny=420,330;xs=np.linspace(-9,9,nx);ys=np.linspace(-7,9,ny);V=[]
izler=[]                                  # ayak izleri
p=np.array((-3.3,-4.2));d=np.array((.86,.51));
for i in range(13):izler.append((*(p+d*i*.40+np.array((-d[1],d[0]))*(.10 if i%2 else -.10)),math.atan2(d[1],d[0])+(.12 if i%2 else -.12)))
for y in ys:
    for x in xs:
        z=.045*mn.noise((x*.7,y*.7,0))+.028*mn.noise((x*2.3,y*2.3,3))+.014*mn.noise((x*6,y*6,7));
        if y>4:z-=.035*(y-4)**1.3
        for a,b_,th in izler:
            u=(x-a)*math.cos(th)+(y-b_)*math.sin(th);v=-(x-a)*math.sin(th)+(y-b_)*math.cos(th);r=(u/.15)**2+(v/.058)**2
            if r<4:z+=-.034*math.exp(-r*1.1)+.012*math.exp(-(math.sqrt(r)-1.35)**2*7)
        V.append((x,y,z))
gen('kum',V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],kum('kum'))
# --- deniz
m,nt,b=mat('deniz');b.inputs['Base Color'].default_value=(.012,.075,.095,1);b.inputs['Roughness'].default_value=.10;b.inputs['IOR'].default_value=1.33;a=nt.nodes.new('ShaderNodeBump');a.inputs['Strength'].default_value=.55;a.inputs['Distance'].default_value=.30;nt.links.new(noise(nt,.55,7,(.45,1.5,1)),a.inputs['Height']);nt.links.new(a.outputs[0],b.inputs['Normal'])
# köpük: kıyı çizgileri
c_=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(c_.outputs['Object'],s.inputs[0]);w=nt.nodes.new('ShaderNodeMath');w.operation='MULTIPLY_ADD';w.inputs[1].default_value=2.6;nt.links.new(noise(nt,.35,5,(1,.3,1)),w.inputs[0]);nt.links.new(s.outputs[1],w.inputs[2])
pr_=None
for y0,gn in((9.0,.55),(11.6,.42),(16.2,.5)):
    q=nt.nodes.new('ShaderNodeMath');q.operation='SUBTRACT';q.inputs[1].default_value=y0;nt.links.new(w.outputs[0],q.inputs[0]);a2=nt.nodes.new('ShaderNodeMath');a2.operation='ABSOLUTE';nt.links.new(q.outputs[0],a2.inputs[0]);z=ramp(nt,a2.outputs[0],gn*.25,gn,1,0)
    if pr_ is None:pr_=z
    else:h=nt.nodes.new('ShaderNodeMath');h.operation='MAXIMUM';nt.links.new(pr_,h.inputs[0]);nt.links.new(z,h.inputs[1]);pr_=h.outputs[0]
h=nt.nodes.new('ShaderNodeMath');h.operation='MULTIPLY';nt.links.new(pr_,h.inputs[0]);nt.links.new(ramp(nt,noise(nt,3.5,8),.36,.62),h.inputs[1]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.012,.075,.095,1);mx.inputs[7].default_value=(.85,.82,.78,1);nt.links.new(h.outputs[0],mx.inputs[0]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);nt.links.new(ramp(nt,h.outputs[0],0,1,.10,.8),b.inputs['Roughness'])
yuzey((-900,6.5,-.15),(900,6.5,-.15),(900,1500,-.15),(-900,1500,-.15),m,1,1)
# --- A tabela önde
al=math.radians(12);tx,ty=1.06,-2.85;yon=math.radians(-13);U=Vector((math.cos(yon),math.sin(yon),0));N=Vector((math.sin(yon),-math.cos(yon),0));VV=(Vector((0,0,1))*math.cos(al)-N*math.sin(al));w=.74;HH=1.24;O=Vector((tx,ty,HH*math.cos(al)))
P=lambda a,b_,c:O+U*a-VV*b_+N*c
def tahta(a0,a1,b0,b1,c0,c1,M_):
    o=gen('ta',[P(a,b_,c) for c in(c0,c1) for a,b_ in((a0,b0),(a1,b0),(a1,b1),(a0,b1))],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],M_,None,False);q=o.modifiers.new('b','BEVEL');q.width=.004;q.segments=2
hA=afis(UR[2],P(0,.045,.004),U,VV,w,.1);yb=.045+hA+.045
tahta(-w/2-.045,-w/2,0,HH+.06,-.022,.016,dir_);tahta(w/2,w/2+.045,0,HH+.06,-.022,.016,dir_);tahta(-w/2,w/2,0,.045,-.022,.016,dir_);tahta(-w/2,w/2,yb-.045,yb,-.022,.016,dir_);tahta(-w/2,w/2,.04,yb-.04,-.018,-.002,dir_)
for s_ in(-1,1):a=O+U*s_*(w/2+.022)-N*.03;c=a-N*.62;tel([tuple(a),(c.x,c.y,-.05)],.017,dir_)
# --- sörf tahtası karavana dayalı
def sorf(bx,by,H_,W_,egim,M1,M2):
    n=60;k=20;V=[]
    for i in range(n):
        u=i/(n-1);hw=W_/2*max(1e-3,(math.sin(math.pi*u**.86))**.55);th=.030*max(.02,math.sin(math.pi*u)**.6);rk=.10*(max(0,u-.6)/.4)**2+.03*(max(0,.2-u)/.2)**2
        for j in range(k):
            a=2*math.pi*j/k;V.append((bx+hw*math.cos(a)*(1 if abs(math.cos(a))>.0 else 0),by-rk+th*math.sin(a)+math.sin(egim)*u*H_,-.06+u*H_*math.cos(egim)))
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)];o=gen('sf',V,F,M1);o.data.materials.append(M2)
    for f_ in o.data.polygons:
        x=sum(o.data.vertices[v].co.x for v in f_.vertices)/4-bx;z=sum(o.data.vertices[v].co.z for v in f_.vertices)/4
        if .30<z/H_<.36 or .38<z/H_<.40:f_.material_index=1
sorf(-1.72,-.40,2.05,.50,math.radians(9),simple('sf1',(.80,.70,.52),.15),simple('sf2',(.72,.14,.04),.15))
# --- ışık zinciri
amp=isikli('ampul',(1,.72,.38),9);sk=simple('duy',(.02,.02,.02),.5)
kutu(3.05,3.11,-1.03,-.97,-.1,3.1,dir_,.006)
def zincir(a,b_,sar,n):
    a,b_=map(np.array,(a,b_));P_=[a+(b_-a)*u-np.array((0,0,sar*4*u*(1-u))) for u in np.linspace(0,1,50)];tel([tuple(q) for q in P_],.005,sk)
    for i in range(1,n):q=P_[int(49*i/n)];tel([tuple(q),(q[0],q[1],q[2]-.05)],.011,sk);bpy.ops.mesh.primitive_uv_sphere_add(radius=.026,location=(q[0],q[1],q[2]-.075),segments=20,ring_count=12);bpy.context.object.data.materials.append(amp)
zincir((-1.5,-.03,2.52),(3.08,-1.0,3.02),.30,12);zincir((3.08,-1.0,3.02),(4.6,-3.2,3.3),.2,5)
# --- kumul otları
ot=simple('ot',(.30,.32,.12),.7);V=[];F=[]
for gx,gy,n in((-2.75,.9,90),(-3.3,1.8,110),(2.75,1.6,90),(3.4,2.5,120),(-2.5,-.4,40)):
    for i in range(n):
        x=gx+R.gauss(0,.16);y=gy+R.gauss(0,.13);h=R.uniform(.25,.70);a=R.uniform(0,6.28);l=h*R.uniform(.15,.55)+.05;k0=len(V);pa=a+1.57
        for j in range(8):
            u=j/7;ww=.0038*(1-u)**.6;c=(x+math.cos(a)*l*u**2+.10*u*u,y+math.sin(a)*l*u**2,-.03+h*u*(1-.12*u));V+=[(c[0]-math.cos(pa)*ww,c[1]-math.sin(pa)*ww,c[2]),(c[0]+math.cos(pa)*ww,c[1]+math.sin(pa)*ww,c[2])]
        F+=[(k0+2*j,k0+2*j+1,k0+2*j+3,k0+2*j+2) for j in range(7)]
gen('ot',V,F,ot)
# --- gökyüzü: güneşin karşısındaki pembe-mavi ufuk
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;L=nt.links;b=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],s.inputs[0]);cr_=nt.nodes.new('ShaderNodeValToRGB');L.new(s.outputs[2],cr_.inputs[0]);E=cr_.color_ramp.elements;E[0].position=0;E[0].color=(.90,.50,.34,1);E[1].position=.62;E[1].color=(.10,.20,.42,1)
for p_,c in((.05,(.88,.50,.42,1)),(.14,(.66,.46,.50,1)),(.28,(.34,.40,.56,1))):e=E.new(p_);e.color=c
mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.3,1.3,8);L.new(tc.outputs['Generated'],mp.inputs[0]);n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.1;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.56;L.new(mp.outputs[0],n.inputs['Vector']);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(1.0,.60,.42,1);L.new(ramp(nt,n.outputs[0],.50,.74,0,.75),mx.inputs[0]);L.new(cr_.outputs[0],mx.inputs[6]);L.new(mx.outputs[2],b.inputs[0]);b.inputs[1].default_value=.85
l=bpy.data.lights.new('g','SUN');l.energy=3.6;l.color=(1,.71,.47);l.angle=math.radians(.9);o=bpy.data.objects.new('g',l);o.rotation_euler=(Vector((0,0,0))-Vector((-7,-6.5,3.4))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cek((-.55,-6.6,1.95),(.62,0,1.22),42,float(os.environ.get('EX','.18')),6.3,5.6)
D=oku()
for ks,im in EK:D,_=yapistir(D,ks,im,OUT)
yaz(D)
