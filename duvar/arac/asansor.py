import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
R=random.Random(5);SL='arabic-art-nakis-detayli-premium-oversize-hoodie'
def mermer(ad,c0,c1,vc,s=1.2,r=.08,vk=(.0,.045)):
    m,nt,b=mat(ad);L=nt.links;tc=nt.nodes.new('ShaderNodeTexCoord');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=s*1.5;n.inputs['Detail'].default_value=9;L.new(tc.outputs['Object'],n.inputs['Vector'])
    mx=nt.nodes.new('ShaderNodeVectorMath');mx.operation='MULTIPLY_ADD';mx.inputs[1].default_value=(1.1,1.1,1.1);L.new(n.outputs[1],mx.inputs[0]);L.new(tc.outputs['Object'],mx.inputs[2])
    def damar(sc_,w,k):
        v=nt.nodes.new('ShaderNodeTexNoise');v.inputs['Scale'].default_value=sc_;v.inputs['Detail'].default_value=3;L.new(mx.outputs[0],v.inputs['Vector']);a=nt.nodes.new('ShaderNodeMath');a.operation='SUBTRACT';a.inputs[1].default_value=.5;L.new(v.outputs[0],a.inputs[0]);q=nt.nodes.new('ShaderNodeMath');q.operation='ABSOLUTE';L.new(a.outputs[0],q.inputs[0]);return ramp(nt,q.outputs[0],0,w,k,0)
    c=nt.nodes.new('ShaderNodeMix');c.data_type='RGBA';c.inputs[6].default_value=(*c0,1);c.inputs[7].default_value=(*c1,1);L.new(ramp(nt,n.outputs[0],.35,.68),c.inputs[0]);o=c.outputs[2]
    for sc_,w,k in((s,.010,.9),(s*2.6,.013,.4)):
        d=nt.nodes.new('ShaderNodeMix');d.data_type='RGBA';d.inputs[7].default_value=(*vc,1);L.new(damar(sc_,w,k),d.inputs[0]);L.new(o,d.inputs[6]);o=d.outputs[2]
    L.new(o,b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=.4;b.inputs['Coat Roughness'].default_value=.03;return m
YS=mermer('yesil',(.010,.045,.034),(.022,.085,.062),(.46,.50,.42));KR=mermer('krem',(.55,.50,.42),(.70,.65,.56),(.30,.20,.11),1.0,.06);SM=mermer('siyahm',(.010,.010,.011),(.022,.021,.021),(.55,.50,.42),1.1,.05)
pr=simple('pirinc',(.74,.49,.19),.20,1);prm=simple('pirincmat',(.66,.43,.17),.34,1);sy=simple('siyah',(.012,.012,.013),.3);ay=simple('ayna',(.88,.86,.82),.02,1);cv=simple('ceviz',(.16,.065,.028),.3)
# kapı işlemeli, fırçalanmış pirinç
nt=prm.node_tree;b=nt.nodes['Principled BSDF'];bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.12;bu.inputs['Distance'].default_value=.0006;nt.links.new(noise(nt,9,8,(60,60,1)),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
OW,OH=.66,2.42       # açıklık yarı genişlik, yükseklik
# --- duvar levhaları
def levha(x0,x1,z0,z1,m=YS):kutu(x0+.002,x1-.002,-.03,0,z0+.002,z1-.002,m,.003)
for a,b_ in((-3.6,-2.5),(-2.5,-1.4),(-1.4,-OW-.17),(OW+.17,1.4),(1.4,2.5),(2.5,3.6)):levha(a,b_,.16,1.65);levha(a,b_,1.65,3.2);levha(a,b_,3.2,4.6)
levha(-OW-.17,OW+.17,OH+.17,3.6);levha(-OW-.17,OW+.17,3.6,4.6)
for a,b_ in((-3.6,-OW-.17),(OW+.17,3.6)):kutu(a,b_,-.045,0,0,.16,SM,.004);kutu(a,b_,-.048,-.02,.16,.172,pr,.002)
# kasa
for k,(e,y) in enumerate(((.17,-.055),(.11,-.075),(.05,-.095))):
    w=.06 if k<2 else .05
    for s in(-1,1):kutu(min(s*(OW+e-w),s*(OW+e)),max(s*(OW+e-w),s*(OW+e)),y,.0,0,OH+e,pr if k!=1 else sy,.004)
    kutu(-OW-e+w,OW+e-w,y,0,OH+e-w,OH+e,pr if k!=1 else sy,.004)
for s in(-1,1):kutu(min(s*OW,s*(OW+.004)),max(s*OW,s*(OW+.004)),0,.26,0,OH,prm,0)
kutu(-OW,OW,0,.26,OH,OH+.004,prm,0)
# --- kapı kanatları: açılmış, kenarda birer parça görünüyor
AC=.50;PLg=simple('kapicizgi',(.05,.035,.015),.4,.6)
for s in(-1,1):
    x0,x1=s*AC,s*1.2;a,b_=min(x0,x1),max(x0,x1);kutu(a,b_,.12,.155,.012,OH,prm,.003)
    for i in range(5):X=s*(AC+.018+i*.024);kutu(X-.0035,X+.0035,.1165,.121,.10,OH-.08,sy if i%2 else pr,.0)
# --- kabin
KD=1.20;KW=.80;KH=2.40
kutu(-KW,KW,.27,KD,-.02,.0,KR,0)
yuzey((-KW,KD,0),(KW,KD,0),(KW,KD,KH),(-KW,KD,KH),cv,1,1)
for s in(-1,1):
    x=s*KW;yuzey((x,.27,0),(x,KD,0),(x,KD,KH),(x,.27,KH),cv,1,1);kutu(min(x,x-s*.006),max(x,x-s*.006),.42,KD-.10,1.02,KH-.12,ay,0);tel([(x-s*.06,.45,.92),(x-s*.06,KD-.08,.92)],.017,pr)
    for y in(.6,1.0):tel([(x-s*.06,y,.92),(x,y,.92)],.009,pr)
    kutu(min(x,x-s*.012),max(x,x-s*.012),.27,KD,0,.12,pr,.002)
kutu(-KW,KW,KD-.012,KD,0,.12,pr,.002)
yuzey((-KW,.27,KH),(KW,.27,KH),(KW,KD,KH),(-KW,KD,KH),simple('ktavan',(.70,.66,.58),.4),1,1)
is_=isikli('lamba',(1,.86,.66),9);t=np.linspace(0,2*np.pi,64,endpoint=False);gen('disk',np.r_[np.c_[.34*np.cos(t),0.72+.34*np.sin(t),np.full(64,KH-.012)]],[tuple(range(64))[::-1]],is_,None,False);tel([(.35*math.cos(a),0.72+.35*math.sin(a),KH-.012) for a in t],.014,pr,True)
alan((0,.72,KH-.03),(0,.72,0),.6,.6,34,(1,.86,.68))
# --- ışıklı pano (kabinin arkasında)
f=urun(SL,0);bh=int(f.width*.15);A=Image.new('RGB',(f.width,f.height+bh),(240,234,222));A.paste(f,(0,0));c,al=logo(SL,int(f.width*.27),(24,24,46));A.paste(c,((A.width-c.width)//2,f.height+(bh-c.height)//2),al);A.save('tex/asn.png')
PW=1.0;PH=PW*A.height/A.width;pz=.44;yp=KD-.05;yuzey((-PW/2,yp,pz),(PW/2,yp,pz),(PW/2,yp,pz+PH),(-PW/2,yp,pz+PH),isikli('pano',K+'tex/asn.png',1.7),1,1)
kutu(-PW/2-.03,PW/2+.03,yp+.002,KD,pz-.03,pz+PH+.03,pr,.003)
for q in((-PW/2-.03,-PW/2,pz-.03,pz+PH+.03),(PW/2,PW/2+.03,pz-.03,pz+PH+.03),(-PW/2,PW/2,pz+PH,pz+PH+.03),(-PW/2,PW/2,pz-.03,pz)):kutu(q[0],q[1],yp-.018,yp+.004,q[2],q[3],pr,.003)
# --- kat göstergesi: yarım kadran
cz=OH+.36;k=72;t=np.linspace(0,np.pi,k);fil=simple('kadran',(.74,.68,.55),.35);r=.27
gen('kad',np.r_[np.c_[r*np.cos(t),np.full(k,-.045),cz+r*np.sin(t)]],[tuple(range(k))[::-1]],fil,None,False);gen('kads',np.concatenate([np.c_[(r+.018)*np.cos(t),np.full(k,y),cz+(r+.018)*np.sin(t)] for y in(-.05,-.03)]),[(i,i+1,k+i+1,k+i) for i in range(k-1)],pr);tel([(r*math.cos(a),-.05,cz+r*math.sin(a)) for a in t],.013,pr);tel([(-r-.012,-.05,cz),(r+.012,-.05,cz)],.013,pr)
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',150)
T=Image.new('RGBA',(1200,600),(0,0,0,0));D=ImageDraw.Draw(T)
for i in range(7):
    a=math.pi*(1-(i+.5)/7);x,y=600+470*math.cos(a),600-470*math.sin(a);s=str(i+1);w=D.textlength(s,font=ft.font_variant(size=104));D.text((x-w/2,y-62),s,font=ft.font_variant(size=104),fill=(26,20,14,255))
    a=math.pi*(1-i/7);D.line((600+340*math.cos(a),600-340*math.sin(a),600+375*math.cos(a),600-375*math.sin(a)),fill=(26,20,14,255),width=8)
T.save('tex/kad.png');m,nt,b=mat('kadyazi');tx=nt.nodes.new('ShaderNodeTexImage');tx.image=bpy.data.images.load(K+'tex/kad.png');nt.links.new(tx.outputs[0],b.inputs['Base Color']);nt.links.new(tx.outputs[1],b.inputs['Alpha']);yuzey((-r,-.0465,cz),(r,-.0465,cz),(r,-.0465,cz+r),(-r,-.0465,cz+r),m,1,1)
a=math.pi*(1-1.5/7);gen('ibre',[(-.010*math.sin(a),-.056,cz+.012+.010*math.cos(a)),(.010*math.sin(a),-.056,cz+.012-.010*math.cos(a)),(.185*math.cos(a),-.056,cz+.012+.185*math.sin(a))],[(0,1,2)],sy,None,False);tel([(0,-.06,cz+.012),(0,-.046,cz+.012)],.018,pr)
# --- ZAEE harfleri (sağ üst değil, kadranın üstünde)
PL,o_=logo_cizgi(SL);lw=.74
for P in PL:
    c=bpy.data.curves.new('h','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.010;c.bevel_depth=.0015;q=c.splines.new('POLY');q.points.add(len(P)-1);[setattr(a_,'co',(-lw/2+u*lw,o_*lw/2-v*lw,0,1)) for a_,(u,v) in zip(q.points,P)];q.use_cyclic_u=True;c.materials.append(pr);o=bpy.data.objects.new('h',c);o.location=(0,-.042,3.30);o.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(o)
# --- çağırma düğmeleri
bx=OW+.42;kutu(bx-.055,bx+.055,-.042,-.03,1.02,1.28,pr,.006)
for z,on in((1.20,1),(1.10,0)):
    t=np.linspace(0,2*np.pi,40,endpoint=False);tel([(bx,-.042,z),(bx,-.050,z)],.026,sy);tel([(bx+.026*math.cos(a),-.048,z+.026*math.sin(a)) for a in t],.0028,isikli('halka',(1,.55,.18),7) if on else pr,True);d=.011 if on else -.011;gen('ok',[(bx-.010,-.0512,z-d*.6),(bx+.010,-.0512,z-d*.6),(bx,-.0512,z+d*.8)],[(0,1,2)],isikli('okis',(1,.62,.25),5) if on else pr,None,False)
# --- zemin: krem mermer, siyah kuşak, pirinç çizgi
g=.92
for i in range(-5,5):
    for j in range(8):
        x,y=i*g+g/2-g/2,-.42-j*g;kutu(x+.0015,x+g-.0015,y-g+.0015,y-.0015,-.02,0,KR,.0012)
kutu(-4.6,4.6,-.415,-.05,-.02,0,SM,.001);kutu(-4.6,4.6,-.425,-.415,-.02,.0006,pr,0);kutu(-OW,OW,-.06,.27,-.02,.001,prm,0)
# --- iki yanda saksıda paşa kılıcı
def cevr(x,y,prof,m,k=72):
    t=np.linspace(0,2*np.pi,k,endpoint=False);gen('cv',np.concatenate([np.c_[x+r*np.cos(t),y+r*np.sin(t),np.full(k,z)] for r,z in prof]),[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(prof)-1) for i in range(k)],m)
m,nt,b=mat('yaprak');tc=nt.nodes.new('ShaderNodeUVMap');w=nt.nodes.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=5;w.inputs['Detail'].default_value=3;mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.2,9,1);nt.links.new(tc.outputs[0],mp.inputs[0]);nt.links.new(mp.outputs[0],w.inputs['Vector']);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.018,.075,.028,1);mx.inputs[7].default_value=(.12,.24,.09,1);nt.links.new(ramp(nt,w.outputs[0],.44,.58),mx.inputs[0]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.38;YM=m
for px in(-1.42,1.42):
    py=-.40;cevr(px,py,[(.001,.0),(.17,.0),(.175,.01),(.175,.40),(.170,.408),(.155,.408),(.152,.36),(.001,.36)],sy);cevr(px,py,[(.1765,.05),(.1765,.062)],pr);cevr(px,py,[(.1765,.345),(.1765,.357)],pr)
    for i in range(15):
        a=i*2.4;rr=.018+.105*math.sqrt(i/15);L_=R.uniform(.62,1.02)*(1-.25*i/15);yn=.05+.16*rr/.12;n=26;V=[];uv=[];tw=R.uniform(-.7,.7);ca=a+R.uniform(-.5,.5)
        for j in range(n):
            u=j/(n-1);w=.034*(.55+.75*math.sin(math.pi*min(1,u*.62+.12)))*(1-max(0,(u-.72)/.28)**2.2);c0=np.array((px+rr*math.cos(a)+math.cos(a)*yn*u**1.5*L_,py+rr*math.sin(a)+math.sin(a)*yn*u**1.5*L_,.35+u*L_));th=ca+math.pi/2+tw*u;d=np.array((math.cos(th),math.sin(th),0));q=np.array((-d[1],d[0],0))
            for s in(-1,0,1):V.append(c0+d*w*s+q*(.010*(1-abs(s))*(1-u)));uv.append(((s+1)/2,u))
        gen('yp',V,[(j*3+s,j*3+s+1,j*3+s+4,j*3+s+3) for j in range(n-1) for s in(0,1)],YM,uv)
# --- lobi ışığı
dunya((.55,.62,.8),.10)
for x in(-1.42,1.42):
    l=bpy.data.lights.new('s','SPOT');l.energy=62;l.spot_size=math.radians(58);l.spot_blend=.9;l.shadow_soft_size=.05;l.color=(1,.82,.60);o=bpy.data.objects.new('s',l);o.location=(x,-.62,4.2);o.rotation_euler=(Vector((x,-.15,1.0))-o.location).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
alan((0,-3.6,4.4),(0,-1.0,.6),2.6,.8,80,(1,.86,.68)).visible_glossy=False;alan((-3.4,-4.6,2.2),(0,0,1.5),1.0,2.0,26,(.70,.80,1)).visible_glossy=False
CP=bpy.data.collections.new('pirincler')
for o in list(sc.collection.objects):
    if o.type in('MESH','CURVE') and o.data.materials and o.data.materials[0] in(pr,prm):CP.objects.link(o)
for q in(alan((0,-4.2,4.4),(0,0,2.9),3.4,1.6,130,(1,.90,.74)),alan((-3.2,-3.6,1.9),(0,0,1.4),1.2,3.0,70,(1,.88,.70)),alan((3.2,-3.6,1.9),(0,0,1.4),.5,3.0,50,(1,.92,.80))):q.light_linking.receiver_collection=CP
cek((0,-5.4,1.38),(0,0,1.62),36.5,float(os.environ.get('EX','.15')),8,6.2)
D=oku();D,_=yapistir(D,[(-PW/2,yp,pz+PH),(PW/2,yp,pz+PH),(PW/2,yp,pz),(-PW/2,yp,pz)],A,OUT);yaz(D)
