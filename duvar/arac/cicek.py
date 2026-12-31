import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw
from mathutils import Matrix, noise as mn
R=random.Random(44);SL='98-baskili-oversize-tisort'
def ahsap(ad,c1,c2,eks,r=.5):
    m,nt,b=mat(ad);s=[13,13,13];s[eks]=.7;L=nt.links;n=noise(nt,2.4,9,s);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*c1,1);mx.inputs[7].default_value=(*c2,1);L.new(ramp(nt,n,.33,.68),mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;return m
wx=ahsap('wx',(.20,.105,.048),(.40,.235,.115),0);wz=ahsap('wz',(.20,.105,.048),(.40,.235,.115),2)
mavi=simple('mavi',(.18,.34,.40),.45);mavi2=simple('mavi2',(.12,.25,.30),.45);sy=simple('siyah',(.02,.02,.022),.5);alt=simple('altin',(.80,.54,.21),.25,1);amp=isikli('amp',(1,.70,.36),14)
cn,nt,b=mat('cinko');b.inputs['Metallic'].default_value=.85;nt.links.new(ramp(nt,noise(nt,26,5),.35,.65,.30,.55),b.inputs['Roughness']);b.inputs['Base Color'].default_value=(.72,.74,.75,1)
def yaprak(ad,c,c2=None,tr=.4,r=.55):
    m,nt,b=mat(ad);L=nt.links;out=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0];oi=nt.nodes.new('ShaderNodeObjectInfo');h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=(*c,1);L.new(ramp(nt,oi.outputs['Random'],0,1,.72,1.18),h.inputs['Value']);L.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;t=nt.nodes.new('ShaderNodeBsdfTranslucent');L.new(h.outputs[0],t.inputs[0]);mx=nt.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=tr;L.new(b.outputs[0],mx.inputs[1]);L.new(t.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],out.inputs[0]);return m
yes=yaprak('yes',(.055,.16,.035));yes2=yaprak('yes2',(.13,.22,.09));sar=simple('gobek',(.75,.42,.03),.8)
def ekle(V,F,P):
    b=len(V);n=len(P);q=len(P[0]);V+=[p for r in P for p in r];F+=[(b+i*q+j,b+i*q+j+1,b+(i+1)*q+j+1,b+(i+1)*q+j) for i in range(n-1) for j in range(q-1)]
def tac(V,F,a,s,w,egim,kiv,cup,z0=0,r0=0,nv=8,nu=7,uc=.8):
    """tek taç yaprağı: a yön, s boy, w en, egim dikeyden açı, kiv uçta dışa kıvrım"""
    P=[];x=r0;z=z0
    for i in range(nv):
        v=i/(nv-1);t=egim+kiv*v*v;
        if i:x+=s/(nv-1)*math.sin(t);z+=s/(nv-1)*math.cos(t)
        g=w*math.sin(math.pi*min(1,(.10+uc*v)))**.65 if v<1 else w*.38
        row=[]
        for j in range(nu):
            u=j/(nu-1)*2-1;rr=x-cup*g*(u*u)*math.cos(t);zz=z+cup*g*u*u*math.sin(t)*.6+(.06*s*(1-abs(u)) if i==nv-1 else 0);yy=g*u
            row.append((rr*math.cos(a)-yy*math.sin(a),rr*math.sin(a)+yy*math.cos(a),zz))
        P.append(row)
    ekle(V,F,P)
def me_(ad,V,F,ms,ix=None):
    o=gen(ad,V,F,ms[0]);d=o.data
    for m in ms[1:]:d.materials.append(m)
    if ix:d.polygons.foreach_set('material_index',ix)
    bpy.data.objects.remove(o);return d
def canak(V,F,r=.010):
    k=len(F)
    for i in range(5):tac(V,F,i*1.257,r*2.6,r*.7,1.9,.4,.2,-.004,.002,5,4)
    return len(F)-k
def gul(ad,m,n=30,s=.034,ac=1.):
    V=[];F=[]
    for k in range(n):q=k/n;tac(V,F,k*2.39996+R.uniform(-.15,.15),s*(.72+.40*q),s*(.30+.52*q),math.radians(4+q*46*ac),math.radians(14+75*q*q),.55-.25*q,.0,.0015+.006*q)
    a=len(F);canak(V,F);return me_(ad,V,F,[m,yes],[0]*a+[1]*(len(F)-a))
def lale(ad,m):
    V=[];F=[]
    for k in range(6):tac(V,F,k*math.pi/3+(.0 if k%2 else .05),.055,.021,math.radians(38 if k%2 else 32),math.radians(-46),.75,0,.002)
    return me_(ad,V,F,[m])
def papatya(ad,m,n=20,s=.030):
    V=[];F=[]
    for k in range(n):tac(V,F,k*2*math.pi/n,s*R.uniform(.92,1.05),s*.16,math.radians(80+R.uniform(-7,9)),math.radians(12),.3,.0,.006,5,3,.72)
    a=len(F);P=[[(.0095*math.sin(t)*math.cos(p),.0095*math.sin(t)*math.sin(p),.001+.006*math.cos(t)) for p in np.linspace(0,2*np.pi,13)] for t in np.linspace(.02,1.6,6)];ekle(V,F,P);return me_(ad,V,F,[m,sar],[0]*a+[1]*(len(F)-a))
def basak(ad,m,h=.15,n=150,r=.017,s=.011):
    V=[];F=[]
    for k in range(n):
        q=k/n;a=k*2.39996;rr=r*(1-.75*q);c=Vector((rr*math.cos(a),rr*math.sin(a),-h*.2+h*q));d=Vector((math.cos(a),math.sin(a),.45)).normalized();u=d.cross(Vector((0,0,1))).normalized();w=d.cross(u);l=s*(1-.5*q)
        for e in range(4):t=e*1.571;f=(u*math.cos(t)+w*math.sin(t));g=u*math.cos(t+1.57)+w*math.sin(t+1.57);b_=len(V);V+=[c,c+f*l*.55+g*l*.4+d*l*.35,c+f*l+d*l*.45,c+f*l*.55-g*l*.4+d*l*.35];F.append((b_,b_+1,b_+2,b_+3))
    return me_(ad,V,F,[m])
def bulut(ad,m,n=130,r=.075):
    V=[];F=[]
    for k in range(n):
        d=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)+.4)).normalized()*r*R.uniform(.45,1)
        for e in range(5):a=e*1.257;b_=len(V);l=.0050;V+=[d,d+Vector((math.cos(a-.5)*l*.7,math.sin(a-.5)*l*.7,.002)),d+Vector((math.cos(a)*l,math.sin(a)*l,.0015)),d+Vector((math.cos(a+.5)*l*.7,math.sin(a+.5)*l*.7,.002))];F.append((b_,b_+1,b_+2,b_+3))
    return me_(ad,V,F,[m])
C=dict(kir=(.55,.010,.018),pem=(.80,.20,.28),pud=(.86,.52,.46),bey=(.86,.82,.74),mor=(.20,.07,.42),lil=(.46,.30,.68),sari=(.90,.55,.045),tur=(.88,.24,.035),bor=(.20,.006,.018),mav=(.10,.16,.62))
Mt={k:yaprak('t_'+k,c) for k,c in C.items()}
CI={'gkir':gul('gkir',Mt['kir']),'gpem':gul('gpem',Mt['pem']),'gpud':gul('gpud',Mt['pud'],38,.040,1.1),'gbey':gul('gbey',Mt['bey']),'gsari':gul('gsari',Mt['sari']),'gbor':gul('gbor',Mt['bor']),'gtur':gul('gtur',Mt['tur']),
 'lpem':lale('lpem',Mt['pem']),'lsari':lale('lsari',Mt['sari']),'lmor':lale('lmor',Mt['mor']),'ltur':lale('ltur',Mt['tur']),'lbey':lale('lbey',Mt['bey']),
 'pbey':papatya('pbey',Mt['bey']),'ppem':papatya('ppem',Mt['pem'],26,.036),'psari':papatya('psari',Mt['sari'],24,.038),
 'bmor':basak('bmor',Mt['mor']),'blil':basak('blil',Mt['lil'],.20,190,.023,.015),'bmav':basak('bmav',Mt['mav'],.20,190,.023,.015),'cip':bulut('cip',Mt['bey'])}
# yaprak kalıpları
def yap(ad,m,l,w,n=1,eg=.5):
    V=[];F=[]
    for k in range(n):tac(V,F,k*2.39996,l*R.uniform(.8,1.1),w,eg+R.uniform(-.15,.25),.7,.35,0,.0,9,5,.84)
    return me_(ad,V,F,[m])
Yg=[yap('yg%d'%i,yes,.055,.016,5,.8) for i in range(3)];Yl=[yap('yl%d'%i,yes2,.20,.015,2,.22) for i in range(3)];ok=[yap('ok%d'%i,yes2,.05,.020,7,.9) for i in range(2)]
def kop(me,M):o=bpy.data.objects.new('i',me);o.matrix_world=M;sc.collection.objects.link(o)
def torna(x,y,z,pr_,m,k=56):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('tn',[(x+r*math.cos(a),y+r*math.sin(a),z+h) for r,h in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],m)
def demet(x,y,z,tip,n=None,s=1.,kova=True,yay=.155,h=.27):
    if kova:
        torna(x,y,z,[(.0,.004),(.098*s,.004),(.100*s,.0),(.128*s,h*s),(.133*s,h*s+.003),(.133*s,h*s+.009),(.127*s,h*s+.010),(.123*s,h*s),(.10*s,.02)],cn)
        for q in(.30,.72):r=(.100+.028*q)*s;tel([(x+(r+.001)*math.cos(a),y+(r+.001)*math.sin(a),z+h*s*q) for a in np.linspace(0,6.283,48,endpoint=False)],.0028,cn,True)
    n=n or {'g':23,'l':25,'p':30,'b':24,'c':16}[tip[0]];T0=Vector((x,y,z+h*s*.75));sp=[]
    for k in range(n):
        q=math.sqrt((k+.5)/n);a=k*2.39996+R.uniform(-.3,.3);hh=(.27+R.uniform(-.03,.045))*s*(1-.30*q*q)+{'g':0,'l':.02,'p':.0,'b':.05,'c':.03}[tip[0]];p=T0+Vector((yay*1.12*q*s*math.cos(a),yay*1.12*q*s*math.sin(a),hh));t=q*.62;ax_=Vector((-math.sin(a),math.cos(a),0));M=Matrix.Translation(p)@Matrix.Rotation(t*R.uniform(.7,1.25),4,ax_)@Matrix.Rotation(R.uniform(0,6.3),4,'Z')@Matrix.Scale(s*R.uniform(.88,1.14)*(1.12 if tip[0]!='c' else 1),4);kop(CI[tip],M)
        P0=T0+Vector((.05*q*s*math.cos(a),.05*q*s*math.sin(a),0));sp.append((P0,p))
        for w in range(2 if tip[0] in'gp' else 1):
            u=R.uniform(.35,.85);c=P0.lerp(p,u);kop(R.choice(Yl if tip[0] in 'lb' else Yg),Matrix.Translation(c-Vector((0,0,.05 if tip[0] in'lb' else 0)))@Matrix.Rotation(R.uniform(0,6.3),4,'Z')@Matrix.Scale(s*R.uniform(.8,1.2),4))
    V=[];F=[]
    for p,q in sp:
        b_=len(V)
        for c in(p,q):V+=[c+Vector((.0021*math.cos(a),.0021*math.sin(a),0)) for a in(0,2.09,4.19)]
        F+=[(b_+i,b_+(i+1)%3,b_+3+(i+1)%3,b_+3+i) for i in range(3)]
    gen('sap',V,F,yes)
    for k in range(7):a=k*.9+R.uniform(-.2,.2);kop(R.choice(ok),Matrix.Translation(T0+Vector((.09*s*math.cos(a),.09*s*math.sin(a),.06*s)))@Matrix.Rotation(.5,4,Vector((-math.sin(a),math.cos(a),0)))@Matrix.Rotation(R.uniform(0,6),4,'Z')@Matrix.Scale(1.25*s,4))
# ---------- dükkân cephesi
Y=1.95
def pk(x0,x1,z0,z1,d=.0,m=mavi,b=.005):return kutu(x0,x1,Y-d-.04,Y-d,z0,z1,m,b)
siv=kaplama('siva','plastered_wall_04',2.4,(.1,.1),.8,1.9,.8,.3)
yuzey((-6,Y+.02,2.9),(6,Y+.02,2.9),(6,Y+.02,6),(-6,Y+.02,6),siv,12,3.1);yuzey((-6,Y+.02,0),(-2.62,Y+.02,0),(-2.62,Y+.02,2.9),(-6,Y+.02,2.9),siv,3.4,2.9);yuzey((2.62,Y+.02,0),(6,Y+.02,0),(6,Y+.02,2.9),(2.62,Y+.02,2.9),siv,3.4,2.9)
for x in(-2.52,-.86,.86,2.52):kutu(x-.10,x+.10,Y-.10,Y+.04,0,2.9,mavi,.010);kutu(x-.055,x+.055,Y-.112,Y-.10,.25,2.7,mavi2,.006)
kutu(-2.62,2.62,Y-.12,Y+.04,2.62,2.95,mavi,.01);kutu(-2.62,2.62,Y-.10,Y+.04,0,.82,mavi,.006);kutu(-2.62,2.62,Y-.16,Y+.02,.82,.87,mavi,.01)
for a in(-2.42,-.76,.96):
    for z in(1.45,2.05):kutu(a,a+1.46,Y-.03,Y,z-.012,z+.012,mavi,.002)
    for q in(.487,.973):kutu(a+q-.012,a+q+.012,Y-.03,Y,.87,2.62,mavi,.002)
cm,nt,b=mat('cm');b.inputs['Base Color'].default_value=(.8,.9,.9,1);b.inputs['Roughness'].default_value=.02;b.inputs['Alpha'].default_value=.16;yuzey((-2.6,Y-.01,.87),(2.6,Y-.01,.87),(2.6,Y-.01,2.62),(-2.6,Y-.01,2.62),cm,1,1)
ic=simple('ic',(.33,.24,.17),.8)
for q in(((-2.6,Y+2.2,0),(2.6,Y+2.2,0),(2.6,Y+2.2,2.9),(-2.6,Y+2.2,2.9)),((-2.6,Y,2.9),(2.6,Y,2.9),(2.6,Y+2.2,2.9),(-2.6,Y+2.2,2.9)),((-2.6,Y,.0),(2.6,Y,.0),(2.6,Y+2.2,.0),(-2.6,Y+2.2,.0)),((-2.6,Y,0),(-2.6,Y+2.2,0),(-2.6,Y+2.2,2.9),(-2.6,Y,2.9)),((2.6,Y,0),(2.6,Y+2.2,0),(2.6,Y+2.2,2.9),(2.6,Y,2.9))):yuzey(*q,ic,1,1)
for x in(-1.9,-1.15,-.3,.45,1.3,2.0):
    z=R.uniform(2.05,2.25);tel([(x,Y+.7,2.9),(x,Y+.7,z)],.004,sy);torna(x,Y+.7,z-.045,[(.001,-.032),(.022,-.024),(.032,0),(.022,.026),(.014,.045)],amp,24)
alan((0,Y+1.,2.8),(0,Y+1,0),4,1.2,60,(1,.76,.50))
for z in(1.0,1.55,2.1):
    kutu(-2.5,2.5,Y+1.85,Y+2.18,z-.03,z,wx,.003)
    for x in np.arange(-2.2,2.3,.44):demet(x,Y+2.0,z-.20,R.choice(list(CI)),9,.9,False)
# ---------- tente: üstünde ZAEE
TY,TZ=.82,2.56;tm=simple('tente',(.62,.20,.20),.85);n=60
V=[(x,y,z+.012*math.sin(x*9)*(u*(1-u)*4)) for u,y,z in((0,Y-.05,3.12),(.33,1.55,2.96),(.66,1.18,2.77),(1,TY,TZ)) for x in np.linspace(-2.7,2.7,n+1)];gen('tnt',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(3) for i in range(n)],tm)
T=Image.new('RGB',(6000,340),(208,122,120));c,al=logo(SL,1180,(255,248,236));T.paste(c,((6000-c.width)//2,(270-c.height)//2),al);T.save('tex/cc_tente.png');m,nt,b=mat('sacak');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/cc_tente.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85
n=540;V=[];uv=[]
for v in(0,1):
    for i in range(n+1):x=-2.7+5.4*i/n;sc_=.045*abs(math.sin(math.pi*x/.30+math.pi/2*0))**.6;V.append((x,TY+.006*math.sin(x*21)*(v),TZ-v*(.255+sc_)));uv.append((i/n,1-v*(.255+sc_)/.306))
gen('sac',V,[(n+1+i,n+2+i,i+1,i) for i in range(n)],m,uv)
for x in(-2.6,2.6):tel([(x,TY,TZ),(x,Y,2.45)],.014,sy)
# ---------- basamaklı tezgâh ve kovalar
ST=((1.52,.62),(1.12,.34),(.70,.0))
for y,z in ST[:2]:
    for q in range(3):kutu(-2.45,2.45,y-.19+q*.13,y-.19+q*.13+.118,z-.028,z,wx,.004)
    for x in(-2.4,-1.2,0,1.2,2.4):kutu(x-.02,x+.02,y-.19,y-.16,0,z-.028,wz,.003);kutu(x-.02,x+.02,y+.16,y+.19,0,z-.028,wz,.003)
    kutu(-2.45,2.45,y-.195,y-.175,z-.09,z-.028,wx,.003)
SR=[['bmav','gbey','lpem','blil','gsari','cip','gpud','bmor','lbey','gtur','blil','gpem','bmav'],['gpem','psari','bmor','gkir','lbey','gpud','cip','gbor','lsari','ppem','gbey','lmor','gsari'],['lsari','gkir','pbey','lmor','gpud','gbor','lpem','cip','gsari','bmor','ltur','gpem','pbey']]
for (y,z),S_ in zip(ST,SR):
    for i,tp in enumerate(S_):
        x=-2.22+i*.37
        if z==0 and abs(x)<.50:continue
        demet(x+R.uniform(-.02,.02),y+R.uniform(-.02,.02),z,tp,s=R.uniform(.94,1.05))
for x,y,tp,s in((-1.02,.02,'gpud',1.1),(-1.36,.28,'bmav',1.12),(1.10,.06,'gkir',1.1),(1.42,.32,'lsari',1.1),(-1.12,-.62,'pbey',1.0),(1.20,-.58,'lpem',1.02)):demet(x,y,0,tp,s=s,n=31 if tp[0]!='c' else 14)
# ---------- ayaklı pano
f=urun(SL,0);w=.86;f=f.crop((0,0,f.width,min(f.height,int(f.width*1.38))));bh=int(f.width*.135);A=Image.new('RGB',(f.width,f.height+bh),(244,236,222));A.paste(f,(0,bh));c,al=logo(SL,int(f.width*.30),(28,24,24));A.paste(c,((A.width-c.width)//2,(bh-c.height)//2),al);A.save('tex/cc_af.png');h=w*A.height/A.width
tilt=math.radians(9);MP=Matrix.Translation((.02,-.22,0))@Matrix.Rotation(math.radians(-4),4,'Z');MF=MP@Matrix.Rotation(-tilt,4,'X');MB=MP@Matrix.Translation((0,2*(h+.30)*math.sin(tilt),0))@Matrix.Rotation(tilt,4,'X')
def pn(M,arka):
    once=set(sc.collection.objects);z0=.17;e=.055
    for s in(-1,1):kutu(*sorted((s*w/2,s*(w/2+e))),-.0,.035,0,z0+h+e,wz,.006)
    for q in((z0-e,z0),(z0+h,z0+h+e)):kutu(-w/2,w/2,0,.035,q[0],q[1],wx,.005)
    kutu(-w/2,w/2,.012,.030,z0,z0+h,sy,0)
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
pn(MF,0);pn(MB,1);z0=.17;ks=[(-w/2,.010,z0+h),(w/2,.010,z0+h),(w/2,.010,z0),(-w/2,.010,z0)];KS=[tuple(MF@Vector(p)) for p in ks];yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/cc_af.png',.85),1,1)
# ---------- kaldırım
zm=kaplama('kal','concrete_floor_worn_001',2.1,(.2,.4),.55,2.5,.8,.3);dz=simple('dz',(.08,.075,.07),.95);yuzey((-6,-5,-.006),(6,-5,-.006),(6,Y,-.006),(-6,Y,-.006),dz,1,1)
for j in range(-13,6):
    for i in range(-9,9):
        x0=i*.62+(.31 if j%2 else 0);y0=j*.40;o=yuzey((x0+.005,y0+.005,0),(x0+.615,y0+.005,0),(x0+.615,y0+.395,0),(x0+.005,y0+.395,0),zm,.61,.39);u=R.random()*5;v=R.random()*5
        for l in o.data.uv_layers[0].data:l.uv=(l.uv[0]+u,l.uv[1]+v)
PV=[];PF=[];tac(PV,PF,0,.024,.012,1.35,.4,.5,0,0,6,5);tp_=[me_('dus%d'%i,PV,PF,[Mt[k]]) for i,k in enumerate(('pem','pud','kir','bey'))]
for _ in range(120):x=R.gauss(0,1.1);y=R.uniform(-1.9,.6);kop(R.choice(tp_),Matrix.Translation((x,y,.003))@Matrix.Rotation(R.uniform(0,6.3),4,'Z')@Matrix.Rotation(R.uniform(-.2,.2),4,'X'))
# ---------- sabah güneşi + gök
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];c=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,math.radians(200));nt.links.new(c.outputs['Generated'],mp.inputs[0]);e_=nt.nodes.new('ShaderNodeTexEnvironment');e_.image=bpy.data.images.load(K+'ph/kloofendal_48d_partly_cloudy_puresky.hdr');nt.links.new(mp.outputs[0],e_.inputs[0]);nt.links.new(e_.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.85
l=bpy.data.lights.new('g','SUN');l.energy=4.6;l.color=(1,.84,.64);l.angle=math.radians(.8);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-3.6,-4.4,2.9))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cek((.30,-3.35,1.28),(.0,.4,1.18),41,float(os.environ.get('EX','.22')),4.5,3.15)
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
