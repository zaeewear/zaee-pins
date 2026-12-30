import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from mathutils import Matrix, noise as mn
R=random.Random(6);SL='oversize-pelus-ceket'
sar=simple('sari',(.78,.36,.015),.28);b=sar.node_tree.nodes['Principled BSDF'];b.inputs['Coat Weight'].default_value=.8;b.inputs['Coat Roughness'].default_value=.05
sy=simple('siyah',(.018,.018,.020),.4);cel=simple('celik',(.50,.51,.53),.3,1);kre=simple('ic',(.40,.38,.34),.6)
cam,nt,b=mat('cam');b.inputs['Base Color'].default_value=(.02,.03,.035,1);b.inputs['Roughness'].default_value=.03;b.inputs['Alpha'].default_value=.62
kar,nt,b=mat('kar');b.inputs['Base Color'].default_value=(.86,.89,.94,1);b.inputs['Roughness'].default_value=.75;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.4;bu.inputs['Distance'].default_value=.01;nt.links.new(noise(nt,45,5),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
def rk(x0,x1,z0,z1,r,n=10):
    P=[]
    for cx,cz,a0 in((x1-r,z0+r,-90),(x1-r,z1-r,0),(x0+r,z1-r,90),(x0+r,z0+r,180)):
        for i in range(n+1):a=math.radians(a0+90*i/n);P.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    return P
# ---------- kabin (yerel koordinat; ön yüz y=-D)
W_,D_,Z0,Z1=1.18,.86,-1.22,1.22
def kabin(M,on=True):
    once=set(sc.collection.objects)
    # gövde: köşeleri yuvarlak kesit, altta ve üstte daralan
    k=64;V=[];lev=[(Z0,.80),(Z0+.03,.88),(Z0+.12,.96),(Z0+.30,1.0),(Z1-.22,1.0),(Z1-.08,.96),(Z1,.86),(Z1+.03,.70)]
    for z,s in lev:
        for j in range(k):
            a=2*math.pi*j/k;c,q=math.cos(a),math.sin(a);n=7;r=(abs(c)**n+abs(q)**n)**(-1/n);V.append((W_*s*r*c if s<1 else W_*r*c,D_*s*r*q if s<1 else D_*r*q,z))
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(lev)-1) for j in range(k)]+[tuple(range(k))[::-1],tuple(range((len(lev)-1)*k,len(lev)*k))];g=gen('gv',V,F,sar)
    # kuşak ve çatı
    for z,m in((Z0+.30,sy),(Z1-.20,sy)):
        P=[];
        for j in range(k):a=2*math.pi*j/k;c,q=math.cos(a),math.sin(a);r=(abs(c)**7+abs(q)**7)**(-1/7);P.append((W_*r*c*1.003,D_*r*q*1.003,z))
        tel(P,.016,m,True)
    def pencere(P,duz):
        gen('cm',[duz(u,v,.004) for u,v in P],[tuple(range(len(P)))],cam,None,False);tel([duz(u,v,.004) for u,v in P],.017,sy,True)
    on_=lambda u,v,e:(u,-D_-e,v);sag=lambda u,v,e:(W_+e,u,v);sol=lambda u,v,e:(-W_-e,-u,v)
    if on:
        for s in(-1,1):pencere(rk(*sorted((s*.70,s*1.03)),Z0+.40,Z1-.32,.07),on_)
    else:pencere(rk(-.95,.95,-.10,Z1-.32,.09),on_)
    for f in(sag,sol):pencere(rk(-.68,.68,-.28,Z1-.32,.09),f)
    # askı kolu ve makaralı kavrama
    zt=2.55;kutu(-.42,.42,-.10,.10,Z1+.02,Z1+.09,sy,.02)
    for s in(-1,1):tel(egri([(s*.34,0,Z1+.07),(s*.30,0,Z1+.40),(s*.10,0,Z1+.72),(0,0,Z1+.95)]),.030,cel)
    tel([(0,0,Z1+.92),(0,0,zt-.10)],.040,cel);kutu(-.34,.34,-.055,.055,zt-.13,zt-.035,sy,.015)
    for x in(-.24,-.08,.08,.24):
        t=np.linspace(0,2*np.pi,28,endpoint=False);tel([(x+.055*math.cos(a),0,zt-.045+.055*math.sin(a)) for a in t],.018,cel,True)
    # çatıdaki kar
    nr,k=26,72;V=[(0,0,Z1+.15)]
    for i in range(1,nr+1):
        q=i/nr
        for j in range(k):
            a=2*math.pi*j/k;c,sn=math.cos(a),math.sin(a);r=(abs(c)**6+abs(sn)**6)**(-1/6)*q;x,y=W_*.90*r*c,D_*.90*r*sn;h=.15*max(0,1-q**5)**.5*(.9+.45*mn.noise((x*2.2,y*2.2,1)));V.append((x*(1+.02*mn.noise((a*2,0,3))),y,Z1-.035+h+.02*(1-q)))
    gen('kr',V,[(0,1+j,1+(j+1)%k) for j in range(k)]+[(1+(i-1)*k+j,1+i*k+j,1+i*k+(j+1)%k,1+(i-1)*k+(j+1)%k) for i in range(1,nr) for j in range(k)],kar)
    # basamak ve kayaklık
    if on:
        kutu(-.62,.62,-D_-.13,-D_+.05,Z0-.02,Z0+.02,sy,.01)
        for f_ in(.0,.5):tel([(W_+.13,-.55,-.62+f_*.0-.38*f_),(W_+.13,.55,-.62-.38*f_)],.014,cel)
        for y in(-.5,.5):
            for z in(-.62,-.81):tel([(W_-.02,y,z),(W_+.13,y,z)],.011,cel)
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
yaw=math.radians(17);M=Matrix.Rotation(yaw,4,'Z');bpy.context.view_layer.update()
# --- afiş: ön yüzde kapı büyüklüğünde
f=urun(SL,2);bh=int(f.width*.14);Hh=min(f.height,int(f.width*1.36));A=Image.new('RGB',(f.width,Hh+bh),(247,244,238));A.paste(f.crop((0,0,f.width,Hh)),(0,0));c_,al=logo(SL,int(f.width*.32),(20,20,22));A.paste(c_,((A.width-c_.width)//2,Hh+(bh-c_.height)//2),al);A.save('tex/tl.png')
PW=1.20;PH=PW*A.height/A.width;zc=.02;kutu(-PW/2-.022,PW/2+.022,-D_-.014,-D_+.02,zc-PH/2-.022,zc+PH/2+.022,sy,.006)
m,nt,b=mat('af');tx=nt.nodes.new('ShaderNodeTexImage');tx.image=bpy.data.images.load(K+'tex/tl.png');nt.links.new(tx.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.4;y=-D_-.0155
KS=[(-PW/2,y,zc+PH/2),(PW/2,y,zc+PH/2),(PW/2,y,zc-PH/2),(-PW/2,y,zc-PH/2)];yuzey(KS[3],KS[2],KS[1],KS[0],m,1,1)
for o in list(sc.collection.objects):o.matrix_world=M@o.matrix_world
KS=[tuple(M@Vector(v)) for v in KS]
kabin(M)
# --- halat: kabinin üstünden, uzaktaki kabinlere
d=Vector((math.cos(yaw),math.sin(yaw),0));hz=2.555
def hal(off,r=.022):
    P=[];
    for t in np.linspace(-30,260,200):P.append((d.x*t-d.y*off,d.y*t+d.x*off,hz+.0009*t*t*(1 if t>0 else .5)+.10*max(t,0)))
    tel(P,r,sy)
    return lambda t:Vector((d.x*t-d.y*off,d.y*t+d.x*off,hz+.0009*t*t+.10*t))
H1=hal(0);H2=hal(5.5,.02)
for H,t in((H1,27),(H1,62),(H2,14),(H2,46)):p=H(t);kabin(Matrix.Translation(p-Vector((0,0,hz)))@Matrix.Rotation(yaw,4,'Z'),False)
# --- direk
p=H1(88);pz=p.z;q=H2(88);mid=(p+q)/2;tel([(mid.x,mid.y,pz-90),(mid.x,mid.y,pz+1.2)],.75,cel);tel([tuple(p+Vector((0,0,.5))-(q-p)*.15),tuple(q+Vector((0,0,.5))+(q-p)*.15)],.35,cel)
# --- dağlar
def sirt(x,y):
    s=0;a=1;f=1/330.;pr=1
    for o in range(9):
        n=1-abs(mn.noise((x*f+3.7,y*f+9.1,o*1.7)))*2;n=max(0,n)**1.35;s+=n*a*pr;pr=min(1,.25+n*1.1);a*=.53;f*=2.07
    return 1.75*s/(1+.42*s)
nx,ny=620,520;xs=np.linspace(-1,1,nx);ys=np.linspace(0,1,ny)
def yuk(x,y):
    t=min(1,max(0,(y-160)/800));t=t*t*(3-2*t);v=abs(x+30)/420;v=min(1,v);return -95+ (165*t+45*v*v)*sirt(x,y)*1.05-30*(1-t)+10*mn.noise((x*.012,y*.012,0))+(-.05)*max(0,120-y)
V=[]
for vv in ys:
    y=22+1500*vv**1.7
    for u in xs:x=u*(60+y*.75);V.append((x,y,yuk(x,y)))
dag,nt,b=mat('dag');L=nt.links;g=nt.nodes.new('ShaderNodeNewGeometry');s=nt.nodes.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],s.inputs[0]);ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.42;L.new(noise(nt,.045,9),ad.inputs[0]);L.new(s.outputs[2],ad.inputs[2]);k_=ramp(nt,ad.outputs[0],.66,.80);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.085,.088,.10,1);mx.inputs[7].default_value=(.84,.88,.95,1);L.new(k_,mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.8;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=1;bu.inputs['Distance'].default_value=9;L.new(noise(nt,.05,12),bu.inputs['Height']);L.new(bu.outputs[0],b.inputs['Normal'])
def sis(nt,b,mes=2600):       # uzaklık pusu
    L=nt.links;cd=nt.nodes.new('ShaderNodeCameraData');q=nt.nodes.new('ShaderNodeMath');q.operation='DIVIDE';q.inputs[1].default_value=mes;L.new(cd.outputs[2],q.inputs[0]);e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.42,.60,.86,1);e.inputs[1].default_value=.85;mm=nt.nodes.new('ShaderNodeMixShader');L.new(q.outputs[0],mm.inputs[0]);L.new(b.outputs[0],mm.inputs[1]);L.new(e.outputs[0],mm.inputs[2]);o=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0];L.new(mm.outputs[0],o.inputs[0])
sis(nt,b);gen('dag',V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],dag)
# --- karlı çamlar
cm,nt,b=mat('cam_ag');L=nt.links;g=nt.nodes.new('ShaderNodeNewGeometry');s=nt.nodes.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],s.inputs[0]);ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.9;L.new(noise(nt,1.1,5),ad.inputs[0]);L.new(s.outputs[2],ad.inputs[2]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.014,.034,.024,1);mx.inputs[7].default_value=(.80,.85,.92,1);L.new(ramp(nt,ad.outputs[0],.86,1.05),mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85;sis(nt,b)
AG=[]
for t in range(5):
    V=[];F=[];k=34;H_=15;ht=13
    for i in range(ht):
        z0=1.0+H_*(i/ht)**.93;r=3.1*(1-i/ht)**.85+.25;k0=len(V);V.append((0,0,z0+2.0*(1-i/ht*.5)))
        for j in range(k):
            a=2*math.pi*j/k+i*.7;rr=r*(R.uniform(.92,1.12) if j%2 else R.uniform(.45,.68));V.append((rr*math.cos(a),rr*math.sin(a),z0-.62*(rr/r)*(1.2 if j%2 else .5)+R.uniform(-.1,.1)))
        F+=[(k0,k0+1+j,k0+1+(j+1)%k) for j in range(k)]
    o=gen('ag',V,F,cm,None,False);o.hide_render=True;AG.append(o.data)
n=0
for i in range(9000):
    y=R.uniform(26,520);x=R.uniform(-1,1)*(45+y*.62)
    if mn.noise((x*.016,y*.016,5))<R.uniform(-.25,.28):continue
    z=yuk(x,y);sl=abs(yuk(x+3,y)-z)+abs(yuk(x,y+3)-z)
    if sl>5.5 or z>30:continue
    o=bpy.data.objects.new('a',AG[n%5]);s_=R.uniform(.55,1.25);o.location=(x,y,z-1);o.scale=(s_,s_,s_*R.uniform(.9,1.2));o.rotation_euler=(0,0,R.uniform(0,6.28));sc.collection.objects.link(o);n+=1
print('ağaç',n)
# --- gökyüzü + güneş
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];c=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,math.radians(float(os.environ.get('RZ','120'))));nt.links.new(c.outputs['Generated'],mp.inputs[0]);e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(K+'ph/kloofendal_48d_partly_cloudy_puresky.hdr');nt.links.new(mp.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.95
l=bpy.data.lights.new('g','SUN');l.energy=3.2;l.color=(1,.95,.87);l.angle=math.radians(.6);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-5,-5,5.2))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cek((-.5,-6.7,-.55),(.42,0,.42),38,float(os.environ.get('EX','-.12')),9,5.9);sc.camera.data.clip_end=5000
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
