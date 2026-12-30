import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
R=random.Random(5);rng=np.random.default_rng(5);SL='leopar-desenli-premium-oversize-fermuarli-ceket'
f=urun(SL,0);w,h=f.size;bh=int(w*.13);A=Image.new('RGB',(w,h+bh),(246,245,242));A.paste(f,(0,0))
lg=urun(SL,1).convert('L');q=np.array(lg);ys,xs=np.nonzero(q<110);lg=lg.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1));lw=int(w*.24);l2=lg.resize((lw,int(lw*lg.height/lg.width)),Image.LANCZOS);A.paste(Image.merge('RGB',(l2.point(lambda v:min(246,v+18)),)*3),((w-lw)//2,h+(bh-l2.height)//2));A.save('tex/metro.png')
PW=1.52;PH=PW*A.height/A.width;x0,z0=-1.33,.40;x1,z1=x0+PW,z0+PH;yp=-.10
# --- fayans duvar
def fayans(ad,c1,c2,derz,mx):
    m,nt,b=mat(ad);L=nt.links;uv=nt.nodes.new('ShaderNodeUVMap');br=nt.nodes.new('ShaderNodeTexBrick');br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=.20;br.inputs['Row Height'].default_value=.10;br.inputs['Mortar Size'].default_value=.0022;br.inputs['Mortar Smooth'].default_value=.0;br.inputs['Color1'].default_value=(*c1,1);br.inputs['Color2'].default_value=(*c2,1);br.inputs['Mortar'].default_value=(*derz,1);L.new(uv.outputs[0],br.inputs['Vector'])
    kir=noise(nt,1.1,6);k=ramp(nt,kir,.42,.75,1,mx);mu=nt.nodes.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;L.new(br.outputs['Color'],mu.inputs[6]);cb=nt.nodes.new('ShaderNodeCombineColor');L.new(k,cb.inputs[0]);L.new(ramp(nt,kir,.42,.75,1,mx*.93),cb.inputs[1]);L.new(ramp(nt,kir,.42,.75,1,mx*.82),cb.inputs[2]);L.new(cb.outputs[0],mu.inputs[7]);L.new(mu.outputs[2],b.inputs['Base Color'])
    L.new(ramp(nt,br.outputs['Fac'],0,1,.10,.8),b.inputs['Roughness'])
    b2=nt.nodes.new('ShaderNodeTexBrick')
    for i in('Scale','Brick Width','Row Height'):b2.inputs[i].default_value=br.inputs[i].default_value
    b2.inputs['Mortar Size'].default_value=.0060;b2.inputs['Mortar Smooth'].default_value=1;L.new(uv.outputs[0],b2.inputs['Vector']);bu=nt.nodes.new('ShaderNodeBump');bu.invert=True;bu.inputs['Distance'].default_value=.0022;bu.inputs['Strength'].default_value=1;L.new(b2.outputs['Fac'],bu.inputs['Height']);bv=nt.nodes.new('ShaderNodeBump');bv.inputs['Distance'].default_value=.004;bv.inputs['Strength'].default_value=.10;L.new(noise(nt,9,2),bv.inputs['Height']);L.new(bu.outputs[0],bv.inputs['Normal']);L.new(bv.outputs[0],b.inputs['Normal']);return m
fb=fayans('beyaz',(.84,.83,.79),(.77,.76,.72),(.10,.095,.09),.55);fk=fayans('kirmizi',(.23,.012,.014),(.18,.010,.012),(.05,.045,.04),.6)
def duv(z0_,z1_,m):yuzey((-5,0,z0_),(5,0,z0_),(5,0,z1_),(-5,0,z1_),m,1,1).data.uv_layers[0].data.foreach_set('uv',np.float32([[0,z0_+2],[10,z0_+2],[10,z1_+2],[0,z1_+2]]).ravel())
duv(-1.1,2.8,fb);duv(2.8,3.1,fk);duv(3.1,4.4,fb)
bt=kaplama('beton','concrete_floor_worn_001',2.2,(.2,.3),.4,.35,1,.5)
# --- pano
al=simple('alu',(.30,.30,.31),.3,1);kn=.05;kutu(x0-kn,x1+kn,-.085,-.002,z0-kn,z1+kn,simple('ic',(.02,.02,.02),.5),.004)
for a in((x0-kn,x0,z0-kn,z1+kn),(x1,x1+kn,z0-kn,z1+kn),(x0,x1,z0-kn,z0),(x0,x1,z1,z1+kn)):kutu(a[0],a[1],-.12,-.075,a[2],a[3],al,.006)
yuzey((x0,yp,z0),(x1,yp,z0),(x1,yp,z1),(x0,yp,z1),isikli('pano',K+'tex/metro.png',1.7),1,1)
# --- istasyon tabelası (emaye)
T=Image.new('RGB',(1600,400),(12,12,14));l3=lg.resize((900,int(900*lg.height/lg.width)),Image.LANCZOS);T.paste((236,234,228),(350,(400-l3.height)//2),l3.point(lambda v:255-v));T.save('tex/ist.png')
m,nt,b=mat('ist');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/ist.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.12
for cx in(1.18,-3.6):yuzey((cx-.56,-.036,1.52),(cx+.56,-.036,1.52),(cx+.56,-.036,1.80),(cx-.56,-.036,1.80),m,1,1);kutu(cx-.575,cx+.575,-.034,-.002,1.505,1.815,al,.004)
# --- hat çukuru, travers, ray
yuzey((-5,-2.25,-1.1),(5,-2.25,-1.1),(5,0,-1.1),(-5,0,-1.1),bt,10,2.25)
tr=simple('travers',(.045,.038,.032),.8);ry=simple('ray',(.42,.40,.38),.22,1);pas=simple('raypas',(.10,.045,.022),.7)
for i in range(20):kutu(-5+i*.55,-4.78+i*.55,-2.1,-.25,-1.1,-1.02,tr,.01)
for y in(-.52,-1.76):kutu(-5,5,y-.035,y+.035,-1.02,-.90,pas,.004);kutu(-5,5,y-.032,y+.032,-.902,-.892,ry,.003)
# --- peron kenarı
g,nt,b=mat('peron')if False else (kaplama('peron','concrete_floor_worn_001',1.6,(.5,.1),.4,.62,.8,.2),0,0);yuzey((-5,-9,0),(5,-9,0),(5,-2.25,0),(-5,-2.25,0),g,10,6.75);yuzey((-5,-2.25,-1.1),(5,-2.25,-1.1),(5,-2.25,0),(-5,-2.25,0),bt,10,1.1)
kutu(-5,5,-2.36,-2.235,-.05,.006,simple('kenar',(.50,.49,.46),.5),.008)
sr=simple('sari',(.62,.40,.018),.5);sa=simple('sari2',(.55,.35,.02),.42);kutu(-5,5,-2.80,-2.42,-.01,.005,sr,.002)
V=[];F=[];k=20;t=np.linspace(0,2*np.pi,k,endpoint=False)
for i in range(130):
    for j in range(6):
        cx=-3.2+i*.05;cy=-2.455-j*.062
        n=len(V);V+=[(cx+.0135*math.cos(a),cy+.0135*math.sin(a),.005) for a in t]+[(cx+.009*math.cos(a),cy+.009*math.sin(a),.0100) for a in t];F+=[(n+q_,n+(q_+1)%k,n+k+(q_+1)%k,n+k+q_) for q_ in range(k)]+[tuple(range(n+k,n+2*k))]
gen('nokta',V,F,sa,smooth=False)
# --- tavan boruları, kablo rafı, floresan
bo=simple('boru',(.32,.31,.29),.4,.3);tel([(-5,-.10,3.36),(5,-.10,3.36)],.045,bo);tel([(-5,-.09,3.50),(5,-.09,3.50)],.026,simple('b2',(.36,.02,.016),.35));sy=simple('kab',(.012,.012,.013),.5)
for i in range(4):tel(egri([(x,-.05-.0*i,3.22-i*.024-.016*(abs(((x+5)%1.2)/1.2-.5)*-2+1)) for x in np.arange(-5,5.01,.3)],4),.0095,sy)
for x in np.arange(-4.7,5,1.2):kutu(x-.012,x+.012,-.16,0,3.10,3.56,al,.003)
fl=isikli('flo',(1,.97,.90),7)
for cx in(-2.9,-.55,1.8,4.1):tel([(cx-.95,-.55,3.78),(cx+.95,-.55,3.78)],.019,fl);kutu(cx-1.0,cx+1.0,-.61,-.49,3.80,3.86,al,.004)
# --- hızla geçen tren: hareket izi (ışıklı + saydam kaplama)
Hz,Wz=1500,2600;zz=np.linspace(3.05,-.95,Hz);C=np.zeros((Hz,Wz,3),'f4');xx=np.linspace(0,5.2,Wz)
def bant(a,b_,c):s=1/(1+np.exp(-(zz-a)/.006))*(1/(1+np.exp((zz-b_)/.006)));C[:]=C*(1-s[:,None,None])+np.float32(c)*s[:,None,None]
bant(-.95,-.45,(.015,.015,.017));bant(-.45,.98,(.42,.43,.45));bant(.10,.30,(.30,.012,.016));bant(.34,.37,(.30,.012,.016));bant(.98,1.02,(.05,.05,.05));bant(1.02,2.02,(1.35,1.20,.92));bant(2.02,2.06,(.05,.05,.05));bant(2.06,2.62,(.40,.41,.43));bant(2.62,3.05,(.06,.06,.065))
kap=np.zeros(Wz,'f4')
for i,a in enumerate(np.arange(.1,5.2,.92)):kap[(xx>a)&(xx<a+.20)]=1
def bl(v,s):return cv2.GaussianBlur(np.float32(v)[None],(0,0),s*Wz/5.2)[0]
kk=bl(kap,.13);kk=(kk-kk.min())/(kk.max()-kk.min());win=((zz>1.02)&(zz<2.02)).astype('f4')[:,None];C*=(1-.62*kk[None]*win)[...,None]
yol=cv2.GaussianBlur(np.interp(np.arange(Wz),np.linspace(0,Wz,40),rng.uniform(.0,1,40)).astype('f4')[None],(0,0),50)[0];insan=np.exp(-((zz-1.25)/.28)**2)[:,None];C*=(1-.45*insan*win*yol[None])[...,None]
C*=(1+.10*cv2.GaussianBlur(rng.normal(0,1,(Hz,1)).astype('f4'),(0,0),sigmaX=1,sigmaY=1.6)*1.8)[...,None]
AL=np.clip((xx-.28)/.72,0,1);AL=AL*AL*(3-2*AL);AL=np.repeat(AL[None],Hz,0).astype('f4');AL*=((zz>-.93)&(zz<3.0))[:,None]
# far izi
for zc,c,g_ in((.62,(6,5.6,4.6),.030),(.62,(3.2,2.9,2.2),.075),(.80,(2.4,.10,.08),.014)):
    s=np.exp(-((zz-zc)/g_)**2)[:,None]*(np.clip((xx-.02)/.35,0,1)*np.clip((2.3-xx)/1.6,0,1))[None];C+=s[...,None]*np.float32(c);AL=np.maximum(AL,s*.9)
O=np.dstack([C,AL]).astype('f4');cv2.imwrite('tex/tren.exr' if False else 'tex/tren.hdr',C[...,::-1]);cv2.imwrite('tex/trena.png',np.uint16(AL*65535))
m=bpy.data.materials.new('tren');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();N=nt.nodes;L=nt.links;uv=N.new('ShaderNodeUVMap')
def tx(p,c):t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+p);t.image.colorspace_settings.name=c;t.extension='EXTEND';L.new(uv.outputs[0],t.inputs[0]);return t.outputs[0]
e=N.new('ShaderNodeEmission');L.new(tx('tex/tren.hdr','Linear Rec.709'),e.inputs[0]);e.inputs[1].default_value=.80;tp=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader');L.new(tx('tex/trena.png','Non-Color'),mx.inputs[0]);L.new(tp.outputs[0],mx.inputs[1]);L.new(e.outputs[0],mx.inputs[2]);o=N.new('ShaderNodeOutputMaterial');L.new(mx.outputs[0],o.inputs[0])
TX=float(os.environ.get('TX','.0'));yuzey((TX,-1.98,-.95),(TX+5.2,-1.98,-.95),(TX+5.2,-1.98,3.05),(TX,-1.98,3.05),m,1,1)
dunya((.7,.75,.8),.12);alan((0,-5.2,3.9),(0,-3.2,0),5,.25,75,(1,.96,.88));alan((-3.5,-3.2,3.9),(-1.4,0,1.2),2.2,.2,46,(1,.97,.9))
cek((.0,-6.0,1.42),(.0,0,1.13),float(os.environ.get('FOV','35')),float(os.environ.get('EX','.35')),7,5.95)
D=oku();D,M=yapistir(D,[(x0,yp,z1),(x1,yp,z1),(x1,yp,z0),(x0,yp,z0)],A,OUT)
g=D*M;k=W0/2880;G=cv2.GaussianBlur(g,(0,0),30*k)*.10+cv2.GaussianBlur(g,(0,0),160*k)*.07;D=D*M+(1-(1-D)*(1-np.clip(G,0,1)))*(1-M);yaz(D)
