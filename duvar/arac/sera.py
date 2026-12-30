import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from mathutils import Matrix, noise as mn
R=random.Random(21);SL='hrs-sanatsal-sarmasik-premium-tisort'
dem=simple('demir',(.045,.075,.060),.4);tk=simple('toprak',(.42,.17,.085),.85);tp=simple('kara',(.030,.020,.013),.95);ip=simple('ip',(.40,.30,.18),.9)
ah,nt,b=mat('ahsap');L=nt.links;ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.4;L.new(noise(nt,12,6,(30,30,.6)),ad.inputs[0]);L.new(noise(nt,3,6,(20,20,1)),ad.inputs[2]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.20,.105,.045,1);mx.inputs[7].default_value=(.46,.28,.14,1);L.new(ramp(nt,ad.outputs[0],.45,.95),mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6
def yap(ad,c0,c1):
    m,nt,b=mat(ad);L=nt.links;oi=nt.nodes.new('ShaderNodeObjectInfo');mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*c0,1);mx.inputs[7].default_value=(*c1,1);L.new(oi.outputs['Random'],mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.36
    t=nt.nodes.new('ShaderNodeBsdfTranslucent');hs=nt.nodes.new('ShaderNodeHueSaturation');hs.inputs['Value'].default_value=2.4;hs.inputs['Hue'].default_value=.475;L.new(mx.outputs[2],hs.inputs['Color']);L.new(hs.outputs[0],t.inputs[0]);mm=nt.nodes.new('ShaderNodeMixShader');mm.inputs[0].default_value=.42;L.new(b.outputs[0],mm.inputs[1]);L.new(t.outputs[0],mm.inputs[2]);o=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0];L.new(mm.outputs[0],o.inputs[0]);return m
y1=yap('y1',(.025,.105,.022),(.075,.20,.035));y2=yap('y2',(.018,.080,.030),(.045,.15,.050));y3=yap('y3',(.05,.17,.03),(.13,.27,.05))
# --- yaprak kalıpları (x boyunca uzar, ucu +x; birim uzunluk)
def yaprak(gen_,n=22,m_=9,kiv=.5,dam=.02,dal=0.):
    V=[];F=[]
    for i in range(n):
        u=i/(n-1);w=gen_(u);a=u*kiv;x=math.sin(a)/max(kiv,1e-4) if kiv else u;z=-(1-math.cos(a))/max(kiv,1e-4)
        for j in range(m_):v=2*j/(m_-1)-1;V.append((x-abs(v)**1.5*w*.18,v*w,z+abs(v)*w*.28+dam*math.sin(u*26+abs(v)*5)*abs(v)*.5+dal*math.sin(u*9+v)*abs(v)))
    F=[(i*m_+j,i*m_+j+1,(i+1)*m_+j+1,(i+1)*m_+j) for i in range(n-1) for j in range(m_-1)];return V,F
def birlestir(L_):
    V=[];F=[]
    for v,f,M in L_:k=len(V);V+=[tuple(M@Vector(p)) for p in v];F+=[tuple(q+k for q in x) for x in f]
    return V,F
def cubuk(p0,p1,r,k=6):
    p0,p1=Vector(p0),Vector(p1);q=(p1-p0).to_track_quat('Z','Y').to_matrix();V=[p+q@Vector((r_*math.cos(2*math.pi*j/k),r_*math.sin(2*math.pi*j/k),0)) for p,r_ in((p0,r),(p1,r*.6)) for j in range(k)];return V,[(j,(j+1)%k,k+(j+1)%k,k+j) for j in range(k)],Matrix()
def kalip(ad,V,F,m):o=gen(ad,V,F,m);o.hide_render=True;o.hide_viewport=True;return o.data
muz=yaprak(lambda u:.155*math.sin(math.pi*min(1,u*.94+.05))**.62,30,13,.95,.012,.006)
kalp=yaprak(lambda u:.40*(1-u)**.75*(1+.35*math.sin(math.pi*min(1,u*3)))*min(1,.25+u*9),16,9,.45,.0,.012)
ince=yaprak(lambda u:.055*math.sin(math.pi*min(1,u*.93+.06))**.7,14,5,.7,0)
def bitki_muz():
    P=[]
    for i in range(11):
        a=i*2.4+R.uniform(-.3,.3);e=.30+.95*(1-i/11);h=.10+.03*i;s=R.uniform(.75,1.15);M0=Matrix.Rotation(a,4,'Z');tilt=1.40-e*.72;d=Vector((math.cos(tilt),0,math.sin(tilt)));p1=d*(.32+.22*R.random())+Vector((0,0,h));P.append((*cubuk((0,0,0),p1,.011)[:2],M0));P.append((*muz,M0@Matrix.Translation(p1)@Matrix.Rotation(-tilt*.92,4,'Y')@Matrix.Scale(s,4)))
    return birlestir(P)
def bitki_kalp(n=26,r=.42,s0=.21):
    P=[]
    for i in range(n):
        a=i*2.4+R.uniform(-.3,.3);u=(i+.5)/n;rr=r*u**.6*R.uniform(.8,1.15);h=r*(1.15-.95*u)*R.uniform(.85,1.1)+.05;M0=Matrix.Rotation(a,4,'Z');p1=Vector((rr,0,h));P.append((*cubuk((0,0,0),p1,.0045)[:2],M0));P.append((*kalp,M0@Matrix.Translation(p1)@Matrix.Rotation(R.uniform(.0,.55),4,'Y')@Matrix.Rotation(R.uniform(-.3,.3),4,'X')@Matrix.Scale(s0*R.uniform(.75,1.2),4)))
    return birlestir(P)
def bitki_egrelti(n=22,Ln=.62):
    P=[]
    for i in range(n):
        a=i*2.4;e=.35+1.0*(i/n);M0=Matrix.Rotation(a,4,'Z');L_=Ln*R.uniform(.8,1.15);prev=Vector((0,0,0))
        for k in range(1,17):
            u=k/16;ang=1.35-e*.35-u*(1.0+.5*e);p=prev+Vector((math.cos(ang),0,math.sin(ang)))*L_/16
            if k%4==0:P.append((*cubuk(prev-(p-prev)*3,p,.0028,4)[:2],M0))
            w=.17*math.sin(math.pi*min(1,u*.9+.12))**.8
            for s in(-1,1):P.append((*ince,M0@Matrix.Translation(p)@Matrix.Rotation(-ang,4,'Y')@Matrix.Rotation(s*1.15,4,'Z')@Matrix.Scale(max(.02,w),4)))
            prev=p
    return birlestir(P)
KM=[kalip('kmuz%d'%i,*bitki_muz(),y1) for i in range(3)];KK=[kalip('kk%d'%i,*bitki_kalp(),y2) for i in range(3)];KE=[kalip('ke%d'%i,*bitki_egrelti(),y3) for i in range(2)];YK=kalip('yk',*kalp,y2)
def koy(d,x,y,z,s,M=None):
    o=bpy.data.objects.new('b',d);o.matrix_world=Matrix.Translation((x,y,z))@(M or Matrix.Rotation(R.uniform(0,6.28),4,'Z'))@Matrix.Scale(s,4);sc.collection.objects.link(o);return o
def saksi(x,y,z,r,h,M_=tk,k=48):
    t=np.linspace(0,2*np.pi,k,endpoint=False);pr=((.001,0),(r*.70,0),(r*.94,h*.80),(r*1.06,h*.80),(r*1.06,h),(r*.95,h),(r*.92,h*.88));gen('sk',[(x+a*math.cos(u),y+a*math.sin(u),z+q) for a,q in pr for u in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(6) for i in range(k)],M_);gen('tp',[(x+r*.92*math.cos(u),y+r*.92*math.sin(u),z+h*.90) for u in t],[tuple(range(k))],tp)
# --- sera iskeleti
X=2.45;H=2.35;RG=4.05;Y0,Y1=-5.5,9.5;gl,nt,b=mat('cam');b.inputs['Base Color'].default_value=(.9,.97,.95,1);b.inputs['Roughness'].default_value=.03;b.inputs['Alpha'].default_value=.07
br=kaplama('br','whitewashed_brick',2.0,(0,0),.7,.85,1,0)
for s in(-1,1):
    yuzey((s*X,Y0,0),(s*X,Y1,0),(s*X,Y1,.62),(s*X,Y0,.62),br,Y1-Y0,.62);kutu(*sorted((s*(X-.07),s*(X+.07))),Y0,Y1,.60,.66,dem,.006);kutu(*sorted((s*(X-.035),s*(X+.035))),Y0,Y1,H-.04,H+.04,dem,.006);yuzey((s*X,Y0,.65),(s*X,Y1,.65),(s*X,Y1,H),(s*X,Y0,H),gl,1,1);yuzey((s*X,Y0,H),(s*X,Y1,H),(0,Y1,RG),(0,Y0,RG),gl,1,1)
    for i in range(1,4):u=i/4;x,z=s*X*(1-u),H+(RG-H)*u;tel([(x,Y0,z),(x,Y1,z)],.012,dem)
    tel([(s*X,Y0,1.5),(s*X,Y1,1.5)],.012,dem)
kutu(-.045,.045,Y0,Y1,RG-.07,RG+.05,dem,.008);y=Y0;i=0
while y<=Y1+.01:
    r=.030 if i%2==0 else .013
    for s in(-1,1):tel([(s*X,y,.62),(s*X,y,H)],r,dem);tel([(s*X,y,H),(0,y,RG)],r,dem)
    if i%4==0 and y>.3:
        tel([(-X,y,H),(X,y,H)],.018,dem)
        for s in(-1,1):P=[(s*(X-.75*math.sin(a)),y,H-.75*(1-0)+.75*math.cos(a)*0+.75*(1-math.cos(a))) for a in np.linspace(0,math.pi/2,16)];tel(P,.012,dem)
    y+=.625;i+=1
# arka alınlık ve kapı
yuzey((-X,Y1,.0),(-.62,Y1,0),(-.62,Y1,.62),(-X,Y1,.62),br,1.9,.62);yuzey((.62,Y1,.0),(X,Y1,0),(X,Y1,.62),(.62,Y1,.62),br,1.9,.62)
for x in np.linspace(-X,X,9):tel([(x,Y1,0 if abs(x)<.7 else .62),(x,Y1,H+(RG-H)*(1-abs(x)/X))],.016,dem)
for z in(.62,1.4,2.2):tel([(-X,Y1,z),(X,Y1,z)],.016,dem)
# --- taş yol ve toprak
ts=kaplama('tas','concrete_floor_worn_001',2.2,(.3,.2),.5,1.2,.9,.2);y=Y0;row=0
while y<Y1:
    h=.62
    for k in range(3):
        a=-.80+k*.8+(.4 if row%2 else 0)-.4*(row%2>0)*0
        x0,x1=-.80+k*.5333,-.80+(k+1)*.5333;o=kutu(x0+.012,x1-.012,y+.012,y+h-.012,-.05,.012+R.uniform(-.004,.004),ts,.008);u=o.data.uv_layers.new(name='UVMap');c=[(v.co.x+row*.7+k*.3,v.co.y) for v in o.data.vertices];[setattr(u.data[l.index],'uv',c[l.vertex_index]) for l in o.data.loops]
    y+=h;row+=1
yuzey((-X,Y0,-.01),(X,Y0,-.01),(X,Y1,-.01),(-X,Y1,-.01),tp,1,1)
for s in(-1,1):kutu(*sorted((s*.86,s*.90)),Y0,Y1,-.02,.13,ah,.006)
# --- bitkiler
for s in(-1,1):
    y=-3.0
    while y<9.2:
        if y>.45:
            koy(R.choice(KM),s*R.uniform(1.85,2.15),y+R.uniform(-.2,.2),.05,R.uniform(1.25,1.75))
        if y<.2:koy(R.choice(KK),s*R.uniform(1.75,1.95),y,.2,R.uniform(1.3,1.7))
        koy(R.choice(KE),s*R.uniform(1.18,1.32),y+R.uniform(-.2,.2)+.3,.08,R.uniform(.85,1.15));koy(R.choice(KK),s*R.uniform(1.45,1.7),y+R.uniform(-.2,.2)+.7,.15,R.uniform(1.1,1.6));koy(R.choice(KK),s*R.uniform(1.05,1.15),y+R.uniform(-.1,.1)+.85,.02,R.uniform(.55,.75));y+=1.05
for x,y,r,d,sc_ in((-1.02,-.95,.17,KE[0],.95),(1.04,-.75,.20,KK[1],1.05),(-1.0,1.4,.18,KK[0],.95),(1.02,1.7,.18,KE[1],1.0)):saksi(x,y,.012,r,r*1.75);koy(d,x,y,.012+r*1.6,sc_)
# asma sepetler
for x,y,z in((-1.35,.9,2.55),(1.40,1.5,2.65),(-1.3,3.6,2.6),(1.3,4.4,2.6)):
    saksi(x,y,z,.15,.17,ah);koy(KE[0],x,y,z+.14,.95);koy(KK[2],x,y,z+.10,.55);zt=H+(RG-H)*(1-abs(x)/X)
    for a in(0,2.1,4.2):tel([(x+.15*math.cos(a),y+.15*math.sin(a),z+.16),(x,y,zt)],.003,ip)
# --- ürün: ahşap çerçeve, halatla asılı
f=urun(SL,0);bh=int(f.width*.13);A=Image.new('RGB',(f.width,f.height+bh),(243,239,228));A.paste(f,(0,0));c_,al=logo(SL,int(f.width*.30),(24,52,36));A.paste(c_,((A.width-c_.width)//2,f.height+(bh-c_.height)//2),al);A.save('tex/se.png')
PW=1.36;PH=PW*A.height/A.width;zb=.62;yp=-.02;e=.075
kutu(-PW/2-.01,PW/2+.01,.0,.03,zb-.01,zb+PH+.01,ah,0)
for q in((-PW/2-e,-PW/2,zb-e,zb+PH+e),(PW/2,PW/2+e,zb-e,zb+PH+e),(-PW/2,PW/2,zb+PH,zb+PH+e),(-PW/2,PW/2,zb-e,zb)):kutu(q[0],q[1],-.045,.035,q[2],q[3],ah,.006)
m,nt,b=mat('af');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/se.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55
KS=[(-PW/2,yp,zb+PH),(PW/2,yp,zb+PH),(PW/2,yp,zb),(-PW/2,yp,zb)];yuzey(KS[3],KS[2],KS[1],KS[0],m,1,1)
zt=zb+PH+e
for s in(-1,1):
    x=s*(PW/2-.10);zr=H+(RG-H)*(1-abs(x*.25)/X);P0=np.array((x,0,zt-.01));P1=np.array((x*.25,0,zr-.03))
    for o_ in(0,math.pi):tel([tuple(P0+(P1-P0)*u+np.array((.0065*math.cos(u*150+o_),.0065*math.sin(u*150+o_),0))) for u in np.linspace(0,1,260)],.0075,ip)
    tel([(x+.022*math.cos(a),-.0,zt+.012+.022*math.sin(a)) for a in np.linspace(0,6.28,24,endpoint=False)],.007,dem,True)
# sarmaşık: çerçevenin dışını saran dallar
def sarmasik(P,yon,yog=70,s0=.085):
    tel(P,.0045,simple('dal',(.10,.075,.03),.8));P=[np.array(p) for p in P];n=len(P)
    for i in range(yog):
        k=R.uniform(0,n-1.01);j=int(k);p=P[j]+(P[j+1]-P[j])*(k-j);a=math.atan2(yon[1],yon[0])+R.uniform(-.95,.95);s=s0*R.uniform(.6,1.25)
        M=Matrix.Rotation(-math.pi/2+R.uniform(-.35,.35),4,'X') if 0 else Matrix(((math.cos(a),-math.sin(a),0,0),(0,0,-1,0),(math.sin(a),math.cos(a),0,0),(0,0,0,1)))@Matrix.Rotation(R.uniform(-.5,.5),4,'X')@Matrix.Rotation(R.uniform(-.5,.2),4,'Y')
        koy(YK,p[0],p[1]-R.uniform(.0,.03),p[2],s,M)
xo=PW/2+e
sarmasik(egri([(xo+.0,-.03,zb-.06),(xo+.015,-.052,zb+.35),(xo-.005,-.052,zb+.8),(xo+.015,-.052,zb+1.25),(xo,-.052,zt-.05),(xo-.25,-.052,zt+.015)]),(1,.15),105)
sarmasik(egri([(xo,-.052,zt),(xo-.35,-.052,zt+.02),(.15,-.052,zt+.012),(-.2,-.052,zt+.02),(-xo+.12,-.052,zt+.005)]),(.1,1),75)
sarmasik(egri([(-xo,-.052,zt+.0),(-xo-.012,-.052,zt-.3),(-xo,-.052,zt-.62)]),(-1,-.1),34)
sarmasik(egri([(xo,-.05,zb-.06),(xo-.25,-.05,zb-e-.01),(.1,-.05,zb-e-.02)]),(.1,-1),34)
# --- dışarısı
yuzey((-60,-20,-.05),(60,-20,-.05),(60,90,-.05),(-60,90,-.05),simple('cim',(.10,.20,.045),.9),1,1)
bs=yap('bs',(.03,.09,.02),(.09,.18,.04))
TC=[]
for t in range(3):
    V=[];F=[]
    for i in range(13000):
        d=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized();r=(1+.42*mn.noise(d*2.1+Vector((t*5,0,0)))+.16*mn.noise(d*6))*R.uniform(.74,1.03);c=d*r;c.z*=1.15;u=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)-.4)).normalized();v=u.cross(d+Vector((.01,.02,.03))).normalized();l=R.uniform(.022,.042);k0=len(V);V+=[c-u*l,c+v*l*.45,c+u*l,c-v*l*.45];F.append((k0,k0+1,k0+2,k0+3))
    TC.append(kalip('tac%d'%t,V,F,bs))
for i in range(80):
    a=i<46;x=R.choice((-1,1))*R.uniform(6.5,15) if a else R.uniform(-15,15);y=R.uniform(-3,16) if a else R.uniform(15,26);r=R.uniform(1.5,3.0);koy(R.choice(TC),x,y,r*.8,r)
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];c=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,math.radians(float(os.environ.get('RZ','200'))));nt.links.new(c.outputs['Generated'],mp.inputs[0]);e_=nt.nodes.new('ShaderNodeTexEnvironment');e_.image=bpy.data.images.load(K+'ph/kloofendal_48d_partly_cloudy_puresky.hdr');nt.links.new(mp.outputs[0],e_.inputs[0]);nt.links.new(e_.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1.1
l=bpy.data.lights.new('g','SUN');l.energy=4.6;l.color=(1,.84,.62);l.angle=math.radians(.7);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-3.6,3.4,3.9))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cek((.22,-4.55,1.42),(.02,0,1.62),40,float(os.environ.get('EX','.15')),4,4.55)
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
