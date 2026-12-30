import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
R=random.Random(3);SA='alpine-eagle-nakisli-premium-baggy-ayarlanabilir-esofman-alti';SB='desert-nomad-nakisli-baggy-esofman-alti';SC='alone-sovalye-baggy-esofman-alti'
XW,YD,ZH=2.42,-9.,4.1
dv,nt,b=mat('duvar');b.inputs['Base Color'].default_value=(.80,.785,.755,1);b.inputs['Roughness'].default_value=.75;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.12;bu.inputs['Distance'].default_value=.002;nt.links.new(noise(nt,38,6),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);yuzey((-XW,0,0),(XW,0,0),(XW,0,ZH),(-XW,0,ZH),dv,5.5,ZH);yuzey((-XW,YD,0),(-XW,0,0),(-XW,0,ZH),(-XW,YD,ZH),dv,9,ZH);yuzey((XW,0,0),(XW,YD,0),(XW,YD,ZH),(XW,0,ZH),dv,9,ZH)
bs=simple('supurgelik',(.74,.73,.71),.4);kutu(-XW,XW,-.012,0,0,.11,bs,.003);[kutu(min(s*XW,s*(XW-.012)),max(s*XW,s*(XW-.012)),YD,0,0,.11,bs,.003) for s in(-1,1)]
# meşe parke, derinlemesine tahtalar
pk=kaplama('parke','oak_veneer_01',1.3,(0,0),.95,.80,.8,0);pk.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.35;pk.node_tree.nodes['Principled BSDF'].inputs['Coat Roughness'].default_value=.14
PK=[pk]
for v in(.70,.92):q=kaplama('parke%d'%int(v*100),'oak_veneer_01',1.3,(0,0),.95,v,.8,0);b=q.node_tree.nodes['Principled BSDF'];b.inputs['Coat Weight'].default_value=.35;b.inputs['Coat Roughness'].default_value=.14;PK.append(q)
yuzey((-XW,YD,-.004),(XW,YD,-.004),(XW,0,-.004),(-XW,0,-.004),simple('derz',(.05,.03,.015),.8),1,1)
pw=.155;n=int(2*XW/pw)+1
for i in range(n):
    x=-XW+i*pw;y=YD-R.uniform(0,1.8)
    while y<0:
        L_=1.85;a,b_=max(y,YD),min(y+L_,0)
        if b_>a:u,v=R.uniform(0,9),R.uniform(0,9);g=.0011;gen('t',[(x+g,a+g,0),(x+pw-g,a+g,0),(x+pw-g,b_-g,0),(x+g,b_-g,0)],[(0,1,2,3)],R.choice(PK),[(u,v),(u+pw,v),(u+pw,v+b_-a),(u,v+b_-a)],False)
        y+=L_
# tavan: ışıklık + kiriş
tv=simple('tavan',(.80,.80,.79),.7);sx,y0,y1=1.40,-7.4,-1.1
kutu(-XW,-sx,YD,0,ZH,ZH+.35,tv,0);kutu(sx,XW,YD,0,ZH,ZH+.35,tv,0);kutu(-sx,sx,y1,0,ZH,ZH+.35,tv,0);kutu(-sx,sx,YD,y0,ZH,ZH+.35,tv,0)
for i in range(1,4):x=-sx+i*2*sx/4;kutu(x-.02,x+.02,y0,y1,ZH+.12,ZH+.24,tv,0)
for i in range(1,8):y=y0+i*(y1-y0)/8;kutu(-sx,sx,y-.02,y+.02,ZH+.12,ZH+.24,tv,0)
yuzey((-sx,y0,ZH+.34),(sx,y0,ZH+.34),(sx,y1,ZH+.34),(-sx,y1,ZH+.34),isikli('gok',(.86,.93,1),float(os.environ.get('GK','2.3'))),1,1).visible_shadow=False
# ray spotlar
sp=simple('spot',(.02,.02,.022),.4)
def ray(a,b_):tel([a,b_],.014,sp)
def spot(p,to,e=18,sz=46):
    p=Vector(p);d=(Vector(to)-p).normalized();tel([tuple(p-d*.02),tuple(p+d*.15)],.036,sp);tel([tuple(p),(p.x,p.y,ZH)],.008,sp);l=bpy.data.lights.new('s','SPOT');l.energy=e;l.spot_size=math.radians(sz);l.spot_blend=.9;l.shadow_soft_size=.03;l.color=(1,.90,.78);o=bpy.data.objects.new('s',l);o.location=p+d*.16;o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
ray((-2.0,-.95,ZH-.02),(2.0,-.95,ZH-.02))
for x in(-.75,.75):spot((x,-.95,ZH-.16),(x*.45,0,2.0),24,52)
spot((-1.45,-.95,ZH-.16),(-1.5,0,2.3),9,40)
# --- eserler
ka=simple('cerceve',(.055,.035,.022),.38);pas=simple('paspartu',(.82,.81,.78),.8);EK=[]
def eser(im,W,zc,yer,c):
    """yer: 'arka' (x merkezi c) | 'sol'/'sag' (y merkezi c)"""
    H=W*im.height/im.width;fn='tex/mz_%s.png'%yer;im.save(fn);m,nt,b=mat('es'+yer);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6
    if yer=='arka':f=lambda u,v,d:(c+u,-d,zc+v)
    elif yer=='sol':f=lambda u,v,d:(-XW+d,c+u,zc+v)
    else:f=lambda u,v,d:(XW-d,c-u,zc+v)
    def ku(u0,u1,v0,v1,d0,d1,m,bv=.003):
        a,b_=np.array(f(u0,v0,d0)),np.array(f(u1,v1,d1));l,h=np.minimum(a,b_),np.maximum(a,b_);kutu(l[0],h[0],l[1],h[1],l[2],h[2],m,bv)
    P=.0;F=.045;w,h=W/2,H/2
    ku(-w-F,w+F,-h-F,h+F,.0,.02,ka)
    for q in((-w-F,-w,-h-F,h+F),(w,w+F,-h-F,h+F),(-w,w,h,h+F),(-w,w,-h-F,-h)):ku(*q,.0,.055,ka)
    d=.030;Q=[f(-w,h,d),f(w,h,d),f(w,-h,d),f(-w,-h,d)];yuzey(Q[3],Q[2],Q[1],Q[0],m,1,1);EK.append((Q,im))
    # künye
    ku(w+F+.12,w+F+.32,-h+.02,-h+.16,.0,.008,pas,.001);[ku(w+F+.135,w+F+.135+l_,-h+.13-i*.022,-h+.136-i*.022,.008,.0084,sp,0) for i,l_ in enumerate((.10,.15,.13,.07))];return H
A,B,C=urun(SA,0),urun(SB,0),urun(SC,0)
eser(A,1.62,2.02,'arka',.46);eser(B,1.36,1.92,'sol',-1.42);eser(C,1.36,1.92,'sag',-1.42)
# duvar yazısı
PL,o_=logo_cizgi(SA);lw=.86
for P in PL:
    c=bpy.data.curves.new('h','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.004;q=c.splines.new('POLY');q.points.add(len(P)-1);[setattr(a,'co',(u*lw,-v*lw,0,1)) for a,(u,v) in zip(q.points,P)];q.use_cyclic_u=True;c.materials.append(sp);o=bpy.data.objects.new('h',c);o.location=(-1.95,-.004,2.62);o.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(o)
T=Image.new('RGBA',(2000,700),(20,20,22,0));d=ImageDraw.Draw(T);F_='/usr/share/fonts/opentype/inter/';f1=ImageFont.truetype(F_+'InterDisplay-Bold.otf',150);f2=ImageFont.truetype(F_+'Inter-SemiBoldItalic.otf',84);d.text((0,40),'Nakış',font=f1,fill=(20,20,22,255));d.text((0,250),'Baggy eşofman serisi',font=f2,fill=(20,20,22,255));d.text((0,370),'Mart 2027',font=f2,fill=(20,20,22,255));T.save('tex/mz_y.png')
m,nt,b=mat('yazi');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/mz_y.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);yuzey((-1.95,-.003,1.98),(-.79,-.003,1.98),(-.79,-.003,2.386),(-1.95,-.003,2.386),m,1,1)
# bank: deri minder, meşe ayak
dr=simple('deri',(.16,.052,.020),.42);me=simple('mese',(.20,.115,.055),.45);by=-2.9
for i in range(3):x=-.93+i*.62;o=kutu(x+.004,x+.616,by-.24,by+.24,.36,.47,dr,.028)
kutu(-.95,.95,by-.22,by+.22,.325,.36,me,.004)
for x in(-.78,.78):
    kutu(x-.03,x+.03,by-.20,by+.20,0,.04,me,.004)
    for y in(-.17,.17):kutu(x-.03,x+.03,by+y-.03,by+y+.03,0,.325,me,.004)
# ince müze ipi
for x in(-.62,.42,1.46):
    k=48;t=np.linspace(0,2*np.pi,k,endpoint=False);gen('taban',np.concatenate([np.c_[x+r*np.cos(t),-.85+r*np.sin(t),np.full(k,z)] for r,z in((.10,0),(.10,.012),(.001,.016))]),[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(2) for i in range(k)],sp);tel([(x,-.85,0),(x,-.85,.44)],.006,sp)
tel([(-.62,-.85,.43),(1.46,-.85,.43)],.0022,simple('ip',(.5,.5,.5),.5))
l=bpy.data.lights.new('g','SUN');l.energy=3.4;l.angle=math.radians(.6);l.color=(1,.90,.76);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-.30,-.16,.94))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
dunya((.9,.94,1),.35);alan((0,YD+.3,2),(0,0,1.8),4,2.6,60,(1,.97,.93)).visible_glossy=False
cek((-.12,-8.1,1.55),(.02,0,1.72),46,float(os.environ.get('EX','.08')),9,7.6)
D=oku()
for ks,im in EK:D,_=yapistir(D,ks,im,OUT)
yaz(D)
