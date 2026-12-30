import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
from mathutils import Matrix, noise as mn
R=random.Random(9);UR=['escape-baskili-biye-gecisli-oversize-tisort','dark-thorn-baskili-oversize-tisort'];SL=UR[0]
F_='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def deri(ad,c):
    m=simple(ad,c,.42);nt=m.node_tree;b=nt.nodes['Principled BSDF'];bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.22;bu.inputs['Distance'].default_value=.0012;nt.links.new(noise(nt,330,4),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);return m
dk=deri('deri',(.52,.36,.22));lac=deri('lac',(.018,.030,.075));pl=simple('plastik',(.62,.60,.57),.38);pk=simple('koyup',(.10,.105,.115),.4);sy=simple('siyah',(.012,.012,.014),.25);kr=simple('krom',(.75,.75,.76),.15,1);dkis=simple('dikis',(.80,.66,.46),.7);bey=simple('beyaz',(.80,.79,.76),.5)
def res(ad,im,q,r=.4,em=None):
    fn='tex/uc_%s.png'%ad;im.save(fn)
    if em:return yuzey(q[3],q[2],q[1],q[0],isikli(ad,K+fn,em),1,1)
    m,nt,b=mat(ad);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r
    if im.mode=='RGBA':nt.links.new(t.outputs[1],b.inputs['Alpha'])
    return yuzey(q[3],q[2],q[1],q[0],m,1,1)
def loft(cx,cy,lev,M_,n=5,k=96):
    """lev: (z, genişlik, derinlik, y kayması)"""
    V=[]
    for z,w,d,yo in lev:
        for j in range(k):a=2*math.pi*j/k;c,q=math.cos(a),math.sin(a);r=(abs(c)**n+abs(q)**n)**(-1/n);V.append((cx+w/2*r*c,cy+yo+d/2*r*q,z))
    return gen('lf',V,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(lev)-1) for j in range(k)]+[tuple(range(k))[::-1],tuple(range((len(lev)-1)*k,len(lev)*k))],M_)
EK=[]
def koltuk(cx,y,no,sl,acik):
    # gövde
    lev=[]
    for i in range(40):
        u=i/39;z=.20+u*1.00;w=.475-.02*u;e=min(1,(1-u)*11)**.5 if u<1 else 0;lev.append((z,w*(.90+.10*e),.115*(.45+.55*e),.0))
    loft(cx,y+.06,lev,dk)
    for x in(-.17,.17):kutu(cx+x-.022,cx+x+.022,y+.03,y+.09,0,.24,kr,.006)
    kutu(cx-.2,cx+.2,y-.0135,y+.02,.27,.415,pk,.01)
    # baş yastığı
    lev=[]
    for i in range(30):
        u=i/29;e=max(0,1-abs(2*u-1)**5)**.5;lev.append((1.205+u*.225,.36*(.86+.14*e)+.03*math.sin(math.pi*u),.12*(.35+.65*e),.0))
    loft(cx,y+.065,lev,dk)
    for x in(-.07,.07):tel([(cx+x,y+.06,1.17),(cx+x,y+.06,1.23)],.008,kr)
    # baş örtüsü: lacivert, ZAEE
    hz0,hz1=1.262,1.405;yq=y+.0025;n=24;V=[];uv=[]
    kutu(cx-.135,cx+.135,yq-.0015,yq+.02,hz0,hz1,lac,.006)
    T=Image.new('RGBA',(900,300),(0,0,0,0));c,al=logo(SL,700,(238,230,214));T.paste(c,((900-c.width)//2,(300-c.height)//2),al);w=.095;zc=(hz0+hz1)/2;res('bo%d'%no,T,[(cx-w,yq-.0022,zc+w/3),(cx+w,yq-.0022,zc+w/3),(cx+w,yq-.0022,zc-w/3),(cx-w,yq-.0022,zc-w/3)],.8)
    # arka kabuk: ekran paneli
    kutu(cx-.195,cx+.195,y-.012,y+.05,.700,1.172,pl,.020)
    f=urun(sl,0);W=f.width;H=min(f.height,int(W*1.24));A=f.crop((0,0,W,H));pw=.315;ph=pw*H/W;zb=1.150-ph;yy=y-.0165
    kutu(cx-pw/2-.010,cx+pw/2+.010,y-.0155,y+.02,zb-.010,zb+ph+.010,sy,.006);q=[(cx-pw/2,yy,zb+ph),(cx+pw/2,yy,zb+ph),(cx+pw/2,yy,zb),(cx-pw/2,yy,zb)];res('ek%d'%no,A,q,em=.9);EK.append((q,A))
    # düğme, kulaklık girişi, usb
    for x in(-.015,.015):kutu(cx+.12+x-.006,cx+.12+x+.006,y-.0145,y,.722,.730,pk,.002)
    t=np.linspace(0,2*np.pi,24,endpoint=False);tel([(cx-.13+.007*math.cos(a),y-.0135,.727+.007*math.sin(a)) for a in t],.0018,kr,True)
    # tepsi: altta kapalı ya da açık
    if acik:
        kutu(cx-.205,cx+.205,y-.335,y-.045,.640,.662,pl,.010);kutu(cx-.19,cx+.19,y-.02,y+.03,.44,.685,pk,.012)
        for s in(-1,1):kutu(cx+s*.215-.008,cx+s*.215+.008,y-.20,y+.03,.62,.648,pk,.005)
        tel([tuple((cx+a*.188,y-.19+b_*.128,.6625)) for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1))],.0016,pk,True)
    else:
        kutu(cx-.20,cx+.20,y-.022,y+.03,.43,.690,pl,.012);kutu(cx-.022,cx+.022,y-.034,y-.015,.668,.700,pk,.005)
Y=.80;koltuk(-.155,Y,0,UR[0],True);koltuk(.375,Y,1,UR[1],False)
kutu(.085,.135,Y-.24,Y+.05,.60,.635,pk,.012)
# --- yan duvar (eğri) ve pencereler
dv=simple('duvar',(.70,.69,.66),.5);X0=-.535
xf=lambda z:X0+.20*max(0,z-1.0)**1.7+.10*max(0,.75-z)**1.6
PEN=[(.30+.53*i,1.045) for i in range(4)];pw_,ph_=.118,.175
def ic(y,z,s=1.0):
    return any((abs((y-a)/(pw_*s))**3+abs((z-b_)/(ph_*s))**3)<1 for a,b_ in PEN)
ny,nz=620,330;ys=np.linspace(-.3,2.4,ny);zs=np.linspace(-.02,1.75,nz);V=[(xf(z),y,z) for z in zs for y in ys];F=[(j*ny+i,j*ny+i+1,(j+1)*ny+i+1,(j+1)*ny+i) for j in range(nz-1) for i in range(ny-1) if not ic((ys[i]+ys[i+1])/2,(zs[j]+zs[j+1])/2,1.02)];gen('duv',V,F,dv)
gc,nt,b=mat('gc');b.inputs['Base Color'].default_value=(1,1,1,1);b.inputs['Roughness'].default_value=.0;b.inputs['Alpha'].default_value=.06
for a,b_ in PEN:
    t=np.linspace(0,2*np.pi,96,endpoint=False);sp=lambda s:[(a+pw_*s*math.copysign(abs(math.cos(u))**(2/3),math.cos(u)),b_+ph_*s*math.copysign(abs(math.sin(u))**(2/3),math.sin(u))) for u in t]
    lv=[(1.13,.000),(1.10,.010),(1.03,.012),(.99,.004),(.95,-.02),(.90,-.055),(.89,-.062)];V=[(xf(z)+dx if dx>-.03 else xf(b_)+dx,y,z) for s,dx in lv for y,z in sp(s)];gen('cer',V,[(i*96+j,i*96+(j+1)%96,(i+1)*96+(j+1)%96,(i+1)*96+j) for i in range(len(lv)-1) for j in range(96)],pl)
    gen('gc',[(xf(b_)-.058,y,z) for y,z in sp(.90)],[tuple(range(96))],gc,None,False)
    # perde (biraz inik)
    zt=b_+ph_*.95;P=[(y,z) for y,z in sp(.93) if z>b_+ph_*.60];y0,y1=min(p[0] for p in P),max(p[0] for p in P);gen('per',[(xf(b_)-.040,y,max(z,b_+ph_*.60)) for y,z in sp(.94)],[tuple(range(96))],bey,None,False);kutu(xf(b_)-.044,xf(b_)-.030,a-.03,a+.03,b_+ph_*.60-.001,b_+ph_*.60+.008,pl,.002)
for y in(.035,.565,1.095,1.625):tel([(xf(z)+.0005,y,z) for z in np.linspace(.2,1.75,60)],.0016,pk)
# üst dolap ve tavan
kutu(-.62,.02,-.4,2.6,1.66,1.9,pl,.05);kutu(-.35,-.06,-.4,2.6,1.652,1.664,pk,.004)
for y in(.35,.95):
    for x in(-.27,-.15):t=np.linspace(0,2*np.pi,28,endpoint=False);tel([(x+.022*math.cos(a),y+.022*math.sin(a),1.650) for a in t],.004,kr,True)
yuzey((-1,2.6,0),(2,2.6,0),(2,2.6,2.4),(-1,2.6,2.4),simple('bolme',(.42,.41,.40),.7),1,1);yuzey((-.6,-.5,.0),(2,-.5,0),(2,2.6,0),(-.6,2.6,0),simple('hali',(.09,.10,.14),.95),1,1)
# --- tepsi üstü: karton bardak, biniş kartı
TZ=.6625
def torna(x,y,z,pr_,M_,k=64):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('tn',[(x+r*math.cos(a),y+r*math.sin(a),z+h) for r,h in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],M_)
bx,byy=-.285,Y-.135;torna(bx,byy,TZ,[(.001,.002),(.025,.002),(.0255,0),(.0345,.090),(.0365,.0915),(.0355,.0935),(.0335,.0925),(.0325,.078)],lac);torna(bx,byy,TZ,[(.0322,.078),(.001,.0782)],simple('kahve',(.045,.018,.007),.06))
T=Image.new('RGBA',(700,240),(0,0,0,0));c,al=logo(SL,600,(238,230,214));T.paste(c,((700-c.width)//2,(240-c.height)//2),al);T.save('tex/uc_bar.png');m,nt,b=mat('bar');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/uc_bar.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);V=[];uv=[]
for i in range(21):
    u=i/20;a=-1.10+(u-.5)*1.75
    for v in(0,1):h=.040+v*.018*1.0;r=.0255+.009*h/.09+.0004;V.append((bx+r*math.cos(a),byy+r*math.sin(a),TZ+h));uv.append((u,v))
gen('bl',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(20)],m,uv)
T=Image.new('RGB',(1600,680),(240,235,224));D=ImageDraw.Draw(T);D.rectangle((0,0,1600,130),fill=(18,28,62));c,al=logo(SL,300,(240,234,220));T.paste(c,(60,(130-c.height)//2),al);g=lambda s:ImageFont.truetype(F_,s)
D.text((1020,38),'BİNİŞ KARTI',font=g(54),fill=(240,234,220));D.text((60,190),'IST',font=g(200),fill=(18,28,62));D.text((760,190),'ZAEE',font=g(200),fill=(18,28,62));D.line((480,300,690,300),fill=(196,120,50),width=10);D.polygon([(690,270),(735,300),(690,330)],fill=(196,120,50))
for x,a,v in((60,'KOLTUK','1A'),(420,'KAPI','34'),(760,'TARİH','22 MART')):D.text((x,460),a,font=g(38),fill=(120,116,106));D.text((x,510),v,font=g(84),fill=(18,28,62))
x=1400
while x<1545:w_=R.choice((4,8,12));D.rectangle((x,185,x+w_,630),fill=(20,20,24));x+=w_+R.choice((5,8))
an=math.radians(-13);ox,oy=-.10,Y-.205;U=np.array((math.cos(an),math.sin(an)));Vv=np.array((-math.sin(an),math.cos(an)));q=lambda a,b_,z:(ox+U[0]*a+Vv[0]*b_,oy+U[1]*a+Vv[1]*b_,TZ+z);a_,b1=.080,.034;res('kart',T,[q(-a_,b1,.0016),q(a_,b1,.0016),q(a_,-b1,.0010),q(-a_,-b1,.0010)],.45)
# --- dışarısı: bulut denizi, kanat
V=[];nx,ny=460,460
for j in range(ny):
    r=25+2600*(j/(ny-1))**2.4
    for i in range(nx):
        a=math.radians(70+115*i/(nx-1));x,y=r*math.cos(a),r*math.sin(a);h=0
        for o_,(f,am) in enumerate(((1/160,34),(1/60,15),(1/24,6.5),(1/10,2.6),(1/4,.9))):h+=am*(1-abs(mn.noise((x*f,y*f,o_*3.1)))*2)
        V.append((x,y,-95+h))
blt,nt,b=mat('bulut');b.inputs['Base Color'].default_value=(.92,.93,.95,1);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;L=nt.links;cd=nt.nodes.new('ShaderNodeCameraData');k_=ramp(nt,cd.outputs[2],100,2400,.10,.95);e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.62,.75,.95,1);e.inputs[1].default_value=1.0;mm=nt.nodes.new('ShaderNodeMixShader');L.new(k_,mm.inputs[0]);L.new(b.outputs[0],mm.inputs[1]);L.new(e.outputs[0],mm.inputs[2]);o=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0];L.new(mm.outputs[0],o.inputs[0])
gen('blt',V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],blt)
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;L=nt.links;bg=nt.nodes['Background'];c=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');L.new(c.outputs['Generated'],s.inputs[0]);cr=nt.nodes.new('ShaderNodeValToRGB');L.new(s.outputs[2],cr.inputs[0]);E=cr.color_ramp.elements;E[0].position=0;E[0].color=(.62,.76,.95,1);E[1].position=.7;E[1].color=(.03,.10,.36,1);e=E.new(.18);e.color=(.20,.42,.80,1);L.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1.15
l=bpy.data.lights.new('g','SUN');l.energy=4.2;l.color=(1,.90,.76);l.angle=math.radians(.55);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-5,-1.4,3.1))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
# kabin içi yumuşak ışık
yuzey((-1,-1.2,2.05),(2.2,-1.2,2.05),(2.2,2.6,2.05),(-1,2.6,2.05),pl,1,1);yuzey((2.2,-1.2,-.1),(2.2,2.6,-.1),(2.2,2.6,2.1),(2.2,-1.2,2.1),pl,1,1);yuzey((-1,-1.2,-.1),(2.2,-1.2,-.1),(2.2,-1.2,2.1),(-1,-1.2,2.1),pl,1,1);yuzey((-.6,-1.2,0),(-.6,-.3,0),(-.6,-.3,2.1),(-.6,-1.2,2.1),pl,1,1);alan((.75,.0,2.0),(.1,.8,.8),1.4,1.0,24,(1,.86,.70));alan((-.2,.4,1.64),(-.2,.7,.6),.5,1.2,4,(1,.84,.66));o=alan((.9,-.6,1.2),(0,.8,.95),.5,.8,7,(1,.90,.80));o.visible_glossy=False
cek((.27,-.47,1.17),(.015,.8,1.01),50.5,float(os.environ.get('EX','.3')),8,1.22);sc.camera.data.clip_start=.02;sc.camera.data.clip_end=9000
D=oku()
for q,im in EK:D,_=yapistir(D,q,im,OUT)
yaz(D)
