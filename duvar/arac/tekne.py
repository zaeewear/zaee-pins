import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw
from mathutils import Matrix, noise as mn
R=random.Random(9);SL='cizgili-henley-tisort'
def ahsap(ad,c1,c2,eks,r=.5):
    m,nt,b=mat(ad);s=[13,13,13];s[eks]=.7;L=nt.links;n=noise(nt,2.4,9,s);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*c1,1);mx.inputs[7].default_value=(*c2,1);L.new(ramp(nt,n,.33,.68),mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;return m
wx=ahsap('wx',(.13,.060,.026),(.33,.175,.080),0);wy=ahsap('wy',(.13,.060,.026),(.33,.175,.080),1);wz=ahsap('wz',(.16,.080,.036),(.38,.21,.10),2)
def boya(ad,c,r=.42):
    m,nt,b=mat(ad);L=nt.links;h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=(*c,1);L.new(ramp(nt,noise(nt,4,9),.3,.7,.78,1.08),h.inputs['Value']);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(.20,.11,.055,1);L.new(ramp(nt,noise(nt,7,12,(1,1,3)),.655,.68,0,.85),mx.inputs[0]);L.new(h.outputs[0],mx.inputs[6]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;return m
byz=boya('byz',(.78,.76,.70));lcv=boya('lcv',(.018,.050,.17));krm=boya('krm',(.42,.045,.025))
nt=byz.node_tree;b=nt.nodes['Principled BSDF'];q=b.inputs['Base Color'].links[0].from_socket;tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],sp.inputs[0]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(.36,.035,.02,1);nt.links.new(ramp(nt,sp.outputs[2],.098,.101,1,0),mx.inputs[0]);nt.links.new(q,mx.inputs[6]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);sy=simple('sy',(.02,.02,.022),.6);alt=simple('altin',(.70,.46,.18),.3,1);ip=simple('ip',(.46,.36,.22),.9)
# ---------- gövde
Lh=2.75
def ist(s):   # s:-1 baş … 1 kıç
    a=abs(s);b=.92*(1-a**(2.1 if s<0 else 3.4))**(.75 if s<0 else .62)+.012;zs=.60+(.62*a**2.4 if s<0 else .26*a**2.2);zk=-.30+(.95*a**7 if s<0 else .42*a**8);x=s*Lh+(-.28*0 if s>0 else 0);return x,b,zs,zk
def nok(s,t,yon,ic=0):
    x,b,zs,zk=ist(s);w=b*(1-t**2.6)**.62 if t<1 else 0;k=(t*7)%1;w+=(.012*(k) if not ic else -.035)*(1 if t<.97 else 0);w=max(0,w);z=zs+(zk-zs)*t+(0 if not ic else .03*t);rake=(-.34*(1-t) if s<0 else .10*(1-t))*abs(s)**5;return (x+rake,yon*w,z)
ns,ntt=90,70;ss=np.sign(np.linspace(-1,1,ns))*np.abs(np.linspace(-1,1,ns))**.8;ts=np.linspace(0,1,ntt+1)
TK=[]
for yon in(-1,1):
    V=[nok(s,t,yon) for s in ss for t in ts];F=[];ix=[]
    for i in range(ns-1):
        for j in range(ntt):F.append((i*(ntt+1)+j,(i+1)*(ntt+1)+j,(i+1)*(ntt+1)+j+1,i*(ntt+1)+j+1));z=(V[F[-1][0]][2]);ix.append(1 if ts[j]<1/7 else 0)
    o=gen('gv',V,F,byz,None,False);[o.data.materials.append(m) for m in(lcv,krm)];o.data.polygons.foreach_set('material_index',ix);TK.append(o)
    V=[nok(s,t,yon,1) for s in ss for t in ts];TK.append(gen('ig',V,F,wx,None,True))
    TK.append(tel([tuple(np.array(nok(s,0,yon))+(0,0,.012)) for s in ss],.030,wx))
    for s in np.linspace(-.85,.9,16):TK.append(tel([tuple(np.array(nok(s,t,yon,1))+(0,-yon*.010,0)) for t in np.linspace(.02,.85,14)],.016,wx))
once=set(sc.collection.objects)-set(TK)
def E(o):TK.append(o);return o
for s in(-.55,.05,.55):x,b,zs,zk=ist(s);E(kutu(x-.13,x+.13,-b*.96,b*.96,zs-.20,zs-.165,wy,.006))
E(kutu(-1.9,2.1,-.42,.42,.02,.05,wx,.004));p0=np.array(nok(-1,0,1));E(tel([tuple(p0+(0,0,.16)),tuple(p0+(0,0,0)),nok(-1,.5,1),nok(-1,.98,1)],.045,wz))
x,b,zs,zk=ist(.97);
# baş tarafta ZAEE (gövdeye sarılı)
c,al=logo(SL,1600,(20,44,104));T=Image.new('RGBA',c.size,(20,44,104,0));T.putalpha(al);T.save('tex/tk_ad.png');m,nt,b=mat('ad');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/tk_ad.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.45
s0,s1=-.70,-.34;zh=(s1-s0)*Lh*c.height/c.width;V=[];uv=[];n=40
for i in range(n+1):
    s=s0+(s1-s0)*i/n;x_,b_,zs,zk=ist(s);zu=ist(s0)[2]-.0+0
    for j in range(13):
        zz=(zs-.185)-zh*(j/12);t_=(zs-zz)/(zs-zk);p=nok(s,t_,-1);V.append((p[0],p[1]-.016+0*j,zz));uv.append((i/n,1-j/12))
E(gen('ad',V,[(i*13+j,i*13+j+1,(i+1)*13+j+1,(i+1)*13+j) for i in range(n) for j in range(12)],m,uv))
# usturmaçalar, ağ, fener, kasa, halat, kürek
trn=boya('trn',(.80,.20,.03),.5)
def torna(x,y,z,pr_,M_,k=40):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('tn',[(x+r_*math.cos(a),y+r_*math.sin(a),z+h_) for r_,h_ in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],M_)
top=[(.001,-.13)]+[(.13*math.sin(a),-.13*math.cos(a)) for a in np.linspace(.15,2.99,16)]+[(.022,.135),(.022,.165),(.001,.17)]
for s in(-.02,.36,.70):
    p=nok(s,.30,-1);E(torna(p[0],p[1]-.125,.24,top,trn if s!=.36 else byz));E(tel([(p[0],p[1]-.125,.40),(p[0],nok(s,0,-1)[1]-.03,ist(s)[2]+.03)],.008,ip))
for k in range(3):E(torna(1.45+k*.20,-.12+.16*(k%2),.62+.03*k,[(a*.75,b_*.75) for a,b_ in top],(trn,byz,trn)[k]))
ag=simple('ag',(.10,.22,.20),.9)
for k in range(46):
    a=[Vector((1.55+R.gauss(0,.30),R.gauss(0,.24),.42+R.random()*.28)) for _ in range(5)];E(tel(egri([tuple(q) for q in a],7),.0065,ag))
for i in range(5):E(tel([(-1.55+(.20-.004*j)*math.cos(j*.35+i),.0+(.20-.004*j)*math.sin(j*.35+i),.66+i*.028) for j in range(19)],.013,ip,False))
kx=.78;E(kutu(kx-.24,kx+.24,-.52,-.14,.50,.52,wx,.003))
for z in(.54,.63,.72):
    for q in((kx-.24,kx+.24,-.52,-.505),(kx-.24,kx+.24,-.155,-.14)):E(kutu(q[0],q[1],q[2],q[3],z,z+.07,wx,.003))
    for q in((kx-.24,kx-.225),(kx+.225,kx+.24)):E(kutu(q[0],q[1],-.505,-.155,z,z+.07,wy,.003))
lx=-1.0;lz=ist(-.37)[2]+.02;E(kutu(lx-.16,lx+.16,-.50,-.20,lz-.16,lz,wx,.004));E(torna(lx,-.35,lz,[(.075,0),(.075,.02),(.055,.03),(.055,.045)],sy));E(torna(lx,-.35,lz+.20,[(.055,0),(.062,.01),(.03,.055),(.012,.06)],sy));E(torna(lx,-.35,lz+.045,[(.018,0),(.030,.05),(.018,.11),(.001,.13)],isikli('alev',(1,.55,.18),16),20));E(tel(egri([(lx-.06,-.35,lz+.21),(lx-.04,-.35,lz+.34),(lx+.04,-.35,lz+.34),(lx+.06,-.35,lz+.21)],8),.004,sy))
for i in range(4):a=i*1.571+.78;E(tel([(lx+.054*math.cos(a),-.35+.054*math.sin(a),lz+.03),(lx+.054*math.cos(a),-.35+.054*math.sin(a),lz+.21)],.003,sy))
for q in(.22,.36):E(tel([(-1.9,q,.80),(1.9,q+.05,.72)],.022,wz));E(kutu(1.85,2.35,q-.02,q+.12,.70,.715,wx,.006))
YW=Matrix.Rotation(math.radians(13),4,'Z')@Matrix.Rotation(math.radians(1.2),4,'X')
bpy.context.view_layer.update()
for o in TK:o.matrix_world=YW@o.matrix_world
# ---------- direk + dört köşe yelken
tel([(0,.10,.0),(0,.10,5.25)],.050,wz);torna(0,.10,5.25,[(.05,0),(.065,.02),(.05,.055),(.001,.07)],wz)
f=urun(SL,0);bh=int(f.width*.16);A=Image.new('RGB',(f.width,f.height+bh),(238,230,212));A.paste(f,(0,0));c,al=logo(SL,int(f.width*.34),(20,40,92));A.paste(c,((A.width-c.width)//2,f.height+(bh-c.height)//2-8),al);A.save('tex/tk_af.png')
w=2.10;h=w*A.height/A.width;zb=1.42;kn=.13;zu=zb+h+kn;yl=-.02
bz,nt,b=mat('bez');b.inputs['Base Color'].default_value=(.76,.69,.56,1);b.inputs['Roughness'].default_value=.9;out=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0];tr=nt.nodes.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(.80,.68,.50,1);mx=nt.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.35;nt.links.new(b.outputs[0],mx.inputs[1]);nt.links.new(tr.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],out.inputs[0]);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.3;bu.inputs['Distance'].default_value=.004;nt.links.new(noise(nt,60,3,(1,1,1)),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
nx,nz=90,120;W=w/2+kn;V=[]
for j in range(nz+1):
    for i in range(nx+1):
        u,v=i/nx,j/nz;x=-W+2*W*u;z=zb-kn+(zu-zb+kn)*v;ed=max(0,1-min(W-abs(x),1e9)/kn);eu=max(0,1-min(z-(zb-kn),zu-z)/kn);x*=1-.018*math.sin(math.pi*v)*ed;V.append((x,yl+.012+.018*ed*math.sin(z*7.5)+.014*eu*math.sin(x*26),z))
gen('yel',V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)],bz)
ks=[(-w/2,yl-.022,zb+h),(w/2,yl-.022,zb+h),(w/2,yl-.022,zb),(-w/2,yl-.022,zb)];KS=ks;yuzey(ks[3],ks[2],ks[1],ks[0],isikli('af',K+'tex/tk_af.png',.8),1,1)
for z in(zb-kn-.045,zu+.045):tel([(-W-.16,.04,z),(W+.16,.04,z)],.036,wx)
for i in range(13):
    x=-W+.04+(2*W-.08)*i/12
    for z in(zb-kn-.045,zu+.045):tel([(x+.02*math.sin(a*.8)*0+.004*math.cos(a),.04+.040*math.cos(a),z+.044*math.sin(a)) for a in np.linspace(0,6.28,16)],.006,ip)
bas=YW@Vector(nok(-1,0,1));kic=YW@Vector(nok(.98,0,1))
for p,q in(((0,.10,5.15),tuple(bas)),((0,.10,5.15),tuple(kic)),((-W-.14,.04,zu+.045),(0,.10,5.10)),((W+.14,.04,zu+.045),(0,.10,5.10)),((-W-.14,.04,zb-kn-.045),tuple(YW@Vector(nok(-.55,0,-1)))),((W+.14,.04,zb-kn-.045),tuple(YW@Vector(nok(.62,0,-1))))):tel([p,q],.0075,ip)
fl=[]
for i in range(18):u=i/17;yy=.03*math.sin(u*8);fl+=[(.03+u*.50,.10+yy,5.02+.10*(1-u*.0)-.05),(.03+u*.50,.10+yy,5.22-.0*u)]
gen('bay',fl,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(17)],krm)
# ---------- deniz
dn,nt,b=mat('deniz');b.inputs['Base Color'].default_value=(.012,.045,.055,1);b.inputs['Roughness'].default_value=.035;b.inputs['IOR'].default_value=1.33;L=nt.links;b1=nt.nodes.new('ShaderNodeBump');b1.inputs['Strength'].default_value=.55;b1.inputs['Distance'].default_value=.045;L.new(noise(nt,.75,3,(1,2.6,1)),b1.inputs['Height']);b2=nt.nodes.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.35;b2.inputs['Distance'].default_value=.010;L.new(noise(nt,3.4,4,(1,2.2,1)),b2.inputs['Height']);L.new(b1.outputs[0],b2.inputs['Normal']);L.new(b2.outputs[0],b.inputs['Normal']);yuzey((-900,-30,0),(900,-30,0),(900,1500,0),(-900,1500,0),dn,1,1)
# ---------- sisli tepeler, uzak tekneler, martılar
def tepe(y,h,c,sd,f=1.):
    n=260;V=[]
    for i in range(n+1):
        x=(-1+2*i/n)*y*.85;zz=h*(.30+.9*max(0,mn.fractal(Vector((x/y*3.1*f+sd,sd,0)),1.,2.,5)+.35));V+=[(x,y,-.5),(x,y,max(.2,zz))]
    m=isikli('tp%d'%sd,c,1);nt=m.node_tree;gen('tp',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],m,None,False)
tepe(620,95,(.92,.63,.48),3);tepe(420,48,(.72,.52,.47),11,1.3);tepe(260,21,(.50,.40,.42),23,1.7)
for x,y,s_ in((-24,92,1.),(31,120,1.2)):
    m=isikli('uz%d'%int(y),(.26,.22,.27),1);gen('uzt',[(x-3*s_,y,.75*s_),(x+3*s_,y,.6*s_),(x+2.4*s_,y,-.05),(x-2.2*s_,y,-.05)],[(0,1,2,3)],m,None,False);tel([(x,y,.5),(x,y,5*s_)],.06,m);gen('uzy',[(x+.12,y,1.2*s_),(x+2.3*s_,y,1.3*s_),(x+.12,y,4.8*s_)],[(0,1,2)],isikli('uy%d'%int(y),(.60,.47,.46),1),None,False)
gk=simple('mar',(.62,.60,.60),.7);gu=simple('maru',(.10,.10,.12),.7)
for x,y,z,s_,a,ro in((-3.0,7,6.1,.62,.3,.25),(-2.2,9,6.9,.62,.55,-.2),(3.2,8,5.6,.62,2.7,.35),(2.35,13,7.7,.7,.2,.1),(-4.1,15,8.2,.75,2.9,-.3)):
    V=[];F=[];M=Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(ro,4,'X')
    pr=[(0,0,.16),(.35,.20,.15),(.72,.10,.12),(1.05,-.02,.02)]
    for yn in(-1,1):
        k=len(V)
        for d,zz,ch in pr:V+=[M@Vector((ch*s_-(d*.18*s_),yn*d*s_,zz*s_)),M@Vector((-ch*s_*.7-(d*.30*s_),yn*d*s_,zz*s_))]
        F+=[(k+2*i,k+2*i+2,k+2*i+3,k+2*i+1) for i in range(3)]
    o=gen('mrt',V,F,gk);o.data.materials.append(gu);o.data.polygons.foreach_set('material_index',[0,0,1]*2);pz=[(-.42,.0),(-.30,.045),(0,.085),(.25,.06),(.38,.045),(.50,.004)];k=10;t=np.linspace(0,6.283,k,endpoint=False);gen('mg',[M@Vector((q*s_,r*s_*math.cos(u),r*s_*math.sin(u))) for q,r in pz for u in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(5) for i in range(k)],gk)
# ---------- gün doğumu göğü + ışık
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];c=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(c.outputs['Generated'],s.inputs[0]);cr=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(s.outputs[2],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=0;e[0].color=(1.25,.74,.42,1);e[1].position=.85;e[1].color=(.20,.33,.52,1)
for p_,q in((.06,(1.2,.70,.46,1)),(.17,(1.0,.66,.56,1)),(.32,(.66,.60,.68,1)),(.52,(.34,.43,.60,1))):x=e.new(p_);x.color=q
mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.1,1.1,8);nt.links.new(c.outputs['Generated'],mp.inputs[0]);n_=nt.nodes.new('ShaderNodeTexNoise');n_.inputs['Scale'].default_value=2.1;n_.inputs['Detail'].default_value=9;nt.links.new(mp.outputs[0],n_.inputs['Vector']);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(1.0,.80,.70,1);nt.links.new(ramp(nt,n_.outputs[0],.50,.78,0,.7),mx.inputs[0]);nt.links.new(cr.outputs[0],mx.inputs[6]);nt.links.new(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=.85
l=bpy.data.lights.new('g','SUN');l.energy=4.6;l.color=(1,.72,.45);l.angle=math.radians(2.5);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-6,-6.5,2.6))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cek((-.35,-9.6,1.55),(.0,0,2.22),37.5,float(os.environ.get('EX','.32')),11,9.6);sc.camera.data.clip_end=3000
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
