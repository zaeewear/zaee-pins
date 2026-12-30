import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from mathutils import Matrix
R=random.Random(8);rng=np.random.default_rng(8);HS='yildiz-detay-oversize-premium-fermuarli-hoodie'
lg=urun(HS,1).convert('L');q=np.array(lg);ys,xs=np.nonzero(q<110);lg=lg.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1));Lm=lg.point(lambda v:255-v)
def logo(w,c,dik=False):
    a=Lm.resize((w,int(w*Lm.height/Lm.width)),Image.LANCZOS);a=a.rotate(90,expand=True) if dik else a;return Image.new('RGB',a.size,c),a
def kapak(sl,i,ust,obi=None,ink=(20,20,22)):
    f=urun(sl,i);W,H=f.size;y=int(ust*H)
    if obi:
        o=int(W*.17);w=W-o;x=(W-w)//2;im=Image.new('RGB',(W,W),obi);im.paste(f.crop((x,y,x+w,y+W)),(o,0));c,a=logo(int(W*.46),ink,True);im.paste(c,((o-c.width)//2,W-c.height-int(W*.05)),a);d=np.array(im).astype('f4');im=Image.fromarray(np.uint8(d));return im
    return f.crop((0,y,W,y+W))
# --- duvar: koyu yeşil boya, lambri
m,nt,b=mat('duvar');L=nt.links;mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.020,.052,.040,1);mx.inputs[7].default_value=(.034,.078,.060,1);L.new(ramp(nt,noise(nt,2.2,7),.35,.7),mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.5;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.25;bu.inputs['Distance'].default_value=.003;L.new(noise(nt,55,5),bu.inputs['Height']);L.new(bu.outputs[0],b.inputs['Normal'])
yuzey((-2,0,0),(2,0,0),(2,0,3),(-2,0,3),m,1,1)
def tahta(ad,c1,c2,olc=(.8,17,17),r=.42):
    m,nt,b=mat(ad);L=nt.links;mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*c1,1);mx.inputs[7].default_value=(*c2,1);v=noise(nt,7,12,olc);L.new(ramp(nt,v,.3,.7),mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.2;bu.inputs['Distance'].default_value=.001;L.new(v,bu.inputs['Height']);L.new(bu.outputs[0],b.inputs['Normal']);return m
me=tahta('mese',(.30,.17,.075),(.50,.32,.16));ce=tahta('ceviz',(.075,.032,.014),(.19,.090,.042));cam_=tahta('cam',(.42,.26,.12),(.62,.43,.23),(1.2,10,10),.6)
sy=simple('siyah',(.010,.010,.011),.35);cr=simple('krom',(.75,.75,.77),.15,1);alu=simple('alu',(.58,.58,.6),.32,1);krt=simple('kart',(.70,.68,.63),.7)
EK=[]
def plakm():
    m,nt,b=mat('vinil');L=nt.links;b.inputs['Base Color'].default_value=(.006,.006,.0065,1);b.inputs['Roughness'].default_value=.24;c=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');L.new(c.outputs['Object'],s.inputs[0]);cb=nt.nodes.new('ShaderNodeCombineXYZ');L.new(s.outputs[0],cb.inputs[0]);L.new(s.outputs[1],cb.inputs[1]);ln=nt.nodes.new('ShaderNodeVectorMath');ln.operation='LENGTH';L.new(cb.outputs[0],ln.inputs[0])
    n=nt.nodes.new('ShaderNodeTexNoise');n.noise_dimensions='1D';n.inputs['Scale'].default_value=900;n.inputs['Detail'].default_value=5;L.new(ln.outputs['Value'],n.inputs['W']);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.55;bu.inputs['Distance'].default_value=.0009;L.new(n.outputs[0],bu.inputs['Height']);L.new(bu.outputs[0],b.inputs['Normal']);return m
VM=plakm()
E_=Image.new('RGB',(900,900),(150,20,20));c,a=logo(520,(240,236,226));E_.paste(c,(190,250),a);from PIL import ImageDraw;d=ImageDraw.Draw(E_);d.ellipse((60,60,840,840),outline=(240,236,226),width=6);d.line((230,600,670,600),fill=(240,236,226),width=5);d.line((290,640,610,640),fill=(240,236,226),width=5);E_.save('tex/etiket.png')
em,nt,b=mat('etiket');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/etiket.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55
def disk(M):
    k=160;t=np.linspace(0,2*np.pi,k,endpoint=False);P=[(.0,.0009),(.049,.0009),(.0495,.0011),(.1465,.0011),(.1475,.0014),(.1500,.0008),(.1500,-.0008),(.0,-.0009)];V=np.concatenate([np.c_[r*np.cos(t),r*np.sin(t),np.full(k,z)] for r,z in P]);F=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i)[::-1] for j in range(len(P)-1) for i in range(k)];o=gen('disk',V,F,VM);o.matrix_world=M
    q=np.r_[np.c_[.048*np.cos(t),.048*np.sin(t),np.full(k,.0012)],[[0,0,.0012]]];o=gen('et',q,[(i,(i+1)%k,k) for i in range(k)],em,np.r_[np.c_[np.cos(t)/2+.5,np.sin(t)/2+.5],[[.5,.5]]],False);o.matrix_world=M
B=.315
def albüm(im,x,y,z,eg,dn=0,cik=0):
    """z: alt kenar; eg: geriye yatış derecesi"""
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(dn),4,'Z')@Matrix.Rotation(math.radians(-eg),4,'X');fn=f'tex/pl{len(EK)}.png';im.resize((900,900),Image.LANCZOS).save(fn);m,nt,b=mat('alb%d'%len(EK));t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.4
    o=kutu(-B/2,B/2,0,.0042,0,B,krt,.0008);o.matrix_world=M;o=yuzey((-B/2+.0004,-.0003,.0004),(B/2-.0004,-.0003,.0004),(B/2-.0004,-.0003,B-.0004),(-B/2+.0004,-.0003,B-.0004),m,1,1);o.matrix_world=M
    EK.append(([tuple(M@Vector(p)) for p in((-B/2,-.0003,B),(B/2,-.0003,B),(B/2,-.0003,0),(-B/2,-.0003,0))],im))
    if cik:disk(M@Matrix.Translation((cik,.002,B/2))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(R.uniform(0,6),4,'Z'))
# --- duvar rafları
X=(-.415,0,.415);Z=(1.835,1.405)
for z in Z:
    kutu(-.66,.66,-.085,-.001,z-.020,z,me,.0025)
    for x in(-.45,.45):kutu(x-.010,x+.010,-.075,-.001,z-.050,z-.020,sy,.002)
KP=[('sakura-flow-premium-embroidered-zip-hoodie',0,.02,None,None,0),('zaee-be-different-oversize-tisort',0,.05,(196,30,32),(245,242,234),.052),('premium-kadife-dokulu-oversize-denim-ceket',0,.03,None,None,0),
('couture-nakis-detayli-oversize-hoodie',0,.03,(238,234,222),(24,34,120),0),('blue-eye-nakisli-premium-oversize-sweatshirt',0,.0,None,None,0),('zaeestudio-renge-renk-baskili-oversize-sweatshirt',0,.04,(18,18,20),(232,228,218),.05)]
for k,(s,i,u,ob,ink,c) in enumerate(KP):albüm(kapak(s,i,u,ob,ink),X[k%3]+R.uniform(-.006,.006)-c*.45,-.052,Z[k//3],7,0,c)
# --- tezgâh ve altında sırt sırta plaklar
TZ=.83;kutu(-1.3,1.3,-.78,0,TZ-.035,TZ,me,.004);kutu(-1.3,1.3,-.74,-.70,.34,.375,ce,.003);kutu(-1.3,1.3,-.74,0,.34,.36,ce,.003);kutu(-1.3,1.3,-.40,-.38,.36,TZ-.035,sy,0)
for x in(-.86,-.29,.29,.86):kutu(x-.012,x+.012,-.74,-.38,.36,TZ-.035,ce,.002)
pal=[(.55,.52,.45),(.03,.03,.032),(.32,.03,.025),(.05,.09,.20),(.42,.26,.06),(.06,.13,.09),(.16,.16,.17),(.62,.60,.56),(.20,.06,.10),(.44,.17,.05)];PM=[simple('s%d'%i,c,.5) for i,c in enumerate(pal)]
for a,b_ in((-.848,-.302),(-.278,.278),(.302,.848)):
    x=a+.003
    while x<b_-.012:
        w=R.uniform(.0032,.0062);y=-.722+R.uniform(0,.012);kutu(x,x+w-.0005,y,y+.31,.361,.361+.314,R.choice(PM),0);
        if R.random()<.55:h=R.uniform(.05,.20);z=.40+R.uniform(0,.06);kutu(x+w*.3,x+w*.62,y-.0003,y,z,z+h,R.choice((PM[1],PM[7],PM[4])),0)
        x+=w+(.0 if R.random()<.97 else .002)
# --- plak kasası (solda)
kx,ky=-.445,-.44;kw,kd,kh=.36,.42,.235
for i in range(3):
    z=TZ+.004+i*.078
    for y in(ky-kd/2,ky+kd/2-.011):kutu(kx-kw/2,kx+kw/2,y,y+.011,z,z+.070,cam_,.0015)
    for x in(kx-kw/2,kx+kw/2-.011):kutu(x,x+.011,ky-kd/2+.011,ky+kd/2-.011,z,z+.070,cam_,.0015)
for x in(kx-kw/2+.012,kx+kw/2-.034):kutu(x,x+.022,ky-kd/2+.011,ky-kd/2+.030,TZ,TZ+kh,cam_,.001)
T=np.zeros((400,1600,4),'u1');c,a=logo(1100,(22,20,19));g=np.zeros((400,1600),'f4');g[(400-a.height)//2:(400-a.height)//2+a.height,250:1350]=np.array(a)/255;g*=np.clip(.92-.5*np.clip(cv2.GaussianBlur(rng.normal(0,1,g.shape).astype('f4'),(0,0),3)*9-1.0,0,1),0,1);T[...,:3]=(24,20,18);T[...,3]=np.uint8(g*255);Image.fromarray(T).save('tex/damga.png')
m,nt,b=mat('damga');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/damga.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.7;z=TZ+.082+.035;yuzey((kx-.12,ky-kd/2-.0006,z-.030),(kx+.12,ky-kd/2-.0006,z-.030),(kx+.12,ky-kd/2-.0006,z+.030),(kx-.12,ky-kd/2-.0006,z+.030),m,1,1)
y=ky-kd/2+.035
while y<ky+kd/2-.03:
    w=R.uniform(.0035,.0055);e_=16-20*(y-(ky-kd/2))/kd*0;o=kutu(kx-B/2+R.uniform(-.004,.004),kx+B/2+R.uniform(-.004,.004),0,w-.0006,0,.313,R.choice(PM),.0006);o.matrix_world=Matrix.Translation((0,y,TZ+.006))@Matrix.Rotation(math.radians(-9+R.uniform(-1.2,1.2)),4,'X');y+=w+R.uniform(.0,.0035)
# --- öndeki albüm: turkuaz hoodie, küçük ahşap ayakta
albüm(kapak(HS,0,.02),.0,-.50,TZ+.014,11,0,.062)
kutu(-.09,.09,-.525,-.44,TZ,TZ+.012,ce,.002);kutu(-.09,.09,-.527,-.519,TZ,TZ+.014,ce,.0015);o=kutu(-.05,.05,0,.008,0,.20,ce,.002);o.matrix_world=Matrix.Translation((0,-.478,TZ+.01))@Matrix.Rotation(math.radians(-11),4,'X')
# --- pikap
px,py=.44,-.46;kutu(px-.215,px+.215,py-.175,py+.175,TZ+.012,TZ+.078,ce,.006);kutu(px-.209,px+.209,py-.169,py+.169,TZ+.076,TZ+.081,sy,.002)
for sx in(-1,1):
    for s2 in(-1,1):tel([(px+sx*.18,py+s2*.14,TZ),(px+sx*.18,py+s2*.14,TZ+.014)],.018,sy)
cx=px-.045;k=120;t=np.linspace(0,2*np.pi,k,endpoint=False);H=[np.c_[cx+r*np.cos(t),py+r*np.sin(t),np.full(k,z)] for r,z in((.150,TZ+.081),(.150,TZ+.092),(.148,TZ+.095),(.001,TZ+.095))];gen('tabla',np.concatenate(H),[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(3) for i in range(k)],alu)
disk(Matrix.Translation((cx,py,TZ+.0975))@Matrix.Rotation(math.radians(14),4,'Z'));tel([(cx,py,TZ+.095),(cx,py,TZ+.106)],.0032,cr)
ax,ay=px+.165,py+.115;tel([(ax,ay,TZ+.08),(ax,ay,TZ+.112)],.017,alu);tel([(ax,ay,TZ+.111),(ax,ay,TZ+.124)],.010,cr);tel(egri([(ax+.004,ay+.045,TZ+.121),(ax,ay,TZ+.121),(ax-.004,ay-.08,TZ+.119),(ax-.020,ay-.15,TZ+.114),(ax-.058,ay-.195,TZ+.108)]),.0040,cr);tel([(ax+.0045,ay+.024,TZ+.121),(ax+.0065,ay+.052,TZ+.121)],.0135,alu);o=kutu(-.009,.009,-.022,.012,-.007,.004,sy,.002);o.matrix_world=Matrix.Translation((ax-.064,ay-.203,TZ+.107))@Matrix.Rotation(math.radians(-38),4,'Z')
tel([(px+.175,py-.135,TZ+.081),(px+.175,py-.135,TZ+.090)],.014,alu);kutu(px+.152,px+.170,py-.06,py+.02,TZ+.0805,TZ+.0815,alu,0);kutu(px+.150,px+.172,py-.032,py-.018,TZ+.081,TZ+.089,cr,.001)
# --- ışıklar
def spot(x,y,z,to,e,sz,c=(1,.86,.68)):
    l=bpy.data.lights.new('s','SPOT');l.energy=e;l.spot_size=math.radians(sz);l.spot_blend=.8;l.shadow_soft_size=.035;l.color=c;o=bpy.data.objects.new('s',l);o.location=(x,y,z);o.rotation_euler=(Vector(to)-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
for x in(-.55,0,.55):spot(x,-.75,2.75,(x,-.03,1.55),34,62)
spot(.2,-1.5,2.7,(.1,-.45,.85),46,46,(1,.90,.78))
dunya((.8,.85,.9),.10);alan((-1.8,-3.2,2.0),(0,0,1.2),1.2,1.6,46,(.86,.92,1));alan((0,-3.5,.9),(0,0,.6),2.2,.6,10,(1,.95,.9))
cek((-.10,-3.0,1.50),(.0,-.2,1.315),float(os.environ.get('FOV','30')),float(os.environ.get('EX','.4')),7,2.62)
D=oku()
for kose,im in EK:D,_=yapistir(D,kose,im,OUT)
yaz(D)
