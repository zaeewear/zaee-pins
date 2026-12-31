import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
from mathutils import Matrix, noise as mn
R=random.Random(77);SL='studio-line-oversize-yikamali-tisort';FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def pls(ad,c,r=.45):
    m,nt,b=mat(ad);h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=(*c,1);nt.links.new(ramp(nt,noise(nt,3,6),.3,.7,.90,1.06),h.inputs['Value']);nt.links.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;return m
bey=pls('bey',(.72,.72,.70));kr=pls('kr',(.62,.60,.55));gri=pls('gri',(.36,.38,.40));koy=pls('koy',(.055,.060,.070),.5);cel=simple('cel',(.60,.61,.63),.28,1);mav=simple('mav',(.015,.10,.42),.35);sar=simple('sar',(.80,.50,.03),.5);kum=simple('kum',(.40,.37,.31),.9);sy=simple('sy',(.015,.015,.018),.6)
LED=[isikli('L%d'%i,c,6) for i,c in enumerate(((.08,1,.25),(1,.50,.05),(.12,.45,1)))];isk=isikli('isk',(.88,.95,1),2.7)
def etiket(i):
    T=Image.new('RGB',(700,240),(236,234,226));D=ImageDraw.Draw(T);g=ImageFont.truetype(FB,72);c,al=logo(SL,230,(24,26,30));T.paste(c,(30,30),al);D.text((30,130),('RAF %02d'%i),font=g,fill=(24,26,30))
    for k in range(34):
        if R.random()<.6:D.rectangle((400+k*7,40,404+k*7,200),fill=(24,26,30))
    fn='tex/uz_e%d.png'%i;T.save(fn);m,nt,b=mat('et%d'%i);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.5;return m
ET=[etiket(i+1) for i in range(8)]
B=1.62;CH=.50;U=B-CH    # yarım kesit, köşe payı
def kaydet(M,f):
    once=set(sc.collection.objects);f()
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
def raf(y0,boy,sd):
    """yerel: x enine, y boyuna, z içeri"""
    kutu(-U,U,y0,y0+boy,-.10,-.03,koy,0)
    x=-U
    while x<U-.05:
        w=min(R.choice((.28,.37,.56,.74)),U-x);w=w if U-x-w>.12 else U-x;y=y0+.012
        while y<y0+boy-.05:
            h=min(R.choice((.16,.24,.33,.49)),y0+boy-.012-y);h=h if y0+boy-.012-y-h>.08 else y0+boy-.012-y;tp=R.random();a,b_,c,d=x+.006,x+w-.006,y+.006,y+h-.006;m=R.choice((bey,bey,bey,kr,gri));z=R.uniform(0,.028);kutu(a,b_,c,d,-.05,z,m,.010)
            for u in(a+.018,b_-.018):
                for v in(c+.018,d-.018):tel([(u,v,z),(u,v,z+.0025)],.005,cel)
            if tp<.20 and w>.2 and h>.14:
                n=int((h-.08)/.022)
                for k in range(n):kutu(a+.05,b_-.05,c+.04+k*.022,c+.04+k*.022+.011,z,z+.0012,sy,0)
            elif tp<.38 and w>.25 and h>.14:
                cx,cy=(a+b_)/2,(c+d)/2;q=min(w*.30,.16);yuzey((cx-q,cy-q*.343,z+.0015),(cx+q,cy-q*.343,z+.0015),(cx+q,cy+q*.343,z+.0015),(cx-q,cy+q*.343,z+.0015),R.choice(ET),1,1)
            elif tp<.56 and w>.25 and h>.18:
                kutu(a+.04,b_-.04,c+.04,d-.04,z,z+.006,koy,.004)
                for k in range(R.randint(3,9)):u,v=R.uniform(a+.07,b_-.07),R.uniform(c+.07,d-.07);kutu(u-.009,u+.009,v-.006,v+.006,z+.006,z+.012,R.choice(LED) if R.random()<.55 else gri,.001)
                for k in range(R.randint(0,3)):u,v=R.uniform(a+.08,b_-.08),R.uniform(c+.08,d-.08);tel([(u,v,z+.006),(u,v,z+.022)],.015,gri)
            elif tp<.70:
                cx,cy=(a+b_)/2,(c+d)/2;kutu(cx-.05,cx+.05,cy-.013,cy+.013,z+.001,z+.012,sar if R.random()<.4 else cel,.005)
            elif tp<.80 and w>.3:kutu(a+.05,b_-.05,(c+d)/2-.025,(c+d)/2+.025,z,z+.004,kum,.001)
            y+=h
        x+=w
def tutamak(x,y0,y1):
    for y in(y0,y1):kutu(x-.02,x+.02,y-.02,y+.02,0,.03,cel,.004);tel([(x,y,.03),(x,y,.075)],.010,cel)
    tel([(x,y0-.03,.078),(x,y1+.03,.078)],.0145,mav)
YB=3.30;RT=lambda k:Matrix.Rotation(k*math.pi/2,4,'Y')@Matrix.Translation((0,0,-B))
for k in range(4):
    kaydet(RT(k),lambda:kutu(-2.1,2.1,-2.9,YB,-.16,-.11,koy,0))
    for j in range(6):kaydet(RT(k),lambda:raf(-2.75+j*1.01,.99,k*10+j))
    for x in(-U+.12,U-.12):kaydet(RT(k),lambda:[tutamak(x,y,y+.55) for y in(-.9,.35,1.75)])
    # köşe: ışık şeridi
    def kose():
        a,b_=(U,0),(B,CH);d=math.hypot(B-U,CH);M=Matrix.Translation((U,0,.0))@Matrix.Rotation(-math.atan2(CH,B-U),4,'Y')
        kaydet(M,lambda:[kutu(0,d,-2.8,YB,-.06,-.02,gri,0)]+[kutu(.10,d-.10,y,y+.86,-.03,.012,bey,.010) for y in np.arange(-2.7,3.0,.98)]+[kutu(.17,d-.17,y+.05,y+.81,.010,.016,isk,.0) for y in np.arange(-2.7,3.0,.98)])
    kaydet(RT(k),kose)
# ---------- uç duvar + yuvarlak pencere
WX,WZ,WR=.56,.34,1.02
P=[(-U,-B),(U,-B),(B,-U),(B,U),(U,B),(-U,B),(-B,U),(-B,-U)];n=96;V=[];F=[]
def dis_(a):
    d=Vector((math.cos(a),math.sin(a)));best=9;P=[(1.14*x,1.14*y) for x,y in globals()['P']]
    for i in range(8):
        p,q=Vector(P[i]),Vector(P[(i+1)%8]);e=q-p;w_=Vector((WX,WZ))-p;den=d.x*e.y-d.y*e.x
        if abs(den)<1e-9:continue
        t=(e.x*w_.y-e.y*w_.x)/den;s=(d.x*w_.y-d.y*w_.x)/den
        if t>0 and -1e-6<=s<=1+1e-6:best=min(best,t)
    return best
for i in range(n):
    a=2*math.pi*i/n;r=dis_(a)
    for q in(WR,max(WR+.001,r)):V.append((WX+q*math.cos(a),YB,WZ+q*math.sin(a)))
gen('uc',V,[(2*i,2*i+1,(2*i+3)%(2*n),(2*i+2)%(2*n)) for i in range(n)],kr,None,False)
def halka(pr_,m,k=128):
    t=np.linspace(0,2*np.pi,k,endpoint=False);gen('hk',[(WX+r*math.cos(a),y,WZ+r*math.sin(a)) for r,y in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],m)
halka([(WR+.13,YB),(WR+.13,YB-.045),(WR+.115,YB-.06),(WR+.015,YB-.06),(WR,YB-.045),(WR,YB+.05)],bey);halka([(WR,YB+.05),(WR-.035,YB+.05),(WR-.035,YB+.02),(WR-.05,YB+.02),(WR-.05,YB+.35)],gri);halka([(WR+.02,YB-.062),(WR+.004,YB-.062),(WR+.004,YB-.03)],sy)
for i in range(28):
    a=2*math.pi*i/28;x,z=WX+(WR+.068)*math.cos(a),WZ+(WR+.068)*math.sin(a);tel([(x,YB-.05,z),(x,YB-.072,z)],.017,cel);tel([(x,YB-.07,z),(x,YB-.078,z)],.008,koy)
for x0,x1,z0,z1,m in((-1.50,-.72,-.30,.55,bey),(-1.50,-.95,.60,1.05,gri),(-1.50,-.72,-1.05,-.36,kr),(-.62,.10,-1.52,-1.02,gri)):kutu(x0,x1,YB-.05,YB,z0,z1,m,.014)
c,al=logo(SL,1400,(20,24,32));T=Image.new('RGBA',c.size,(20,24,32,0));T.putalpha(al);T.save('tex/uz_l.png');m,nt,b=mat('lg');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/uz_l.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);lw=.74;lh=lw*c.height/c.width;lx,lz=.80,-1.16;yuzey((lx-lw/2,YB-.006,lz-lh/2),(lx+lw/2,YB-.006,lz-lh/2),(lx+lw/2,YB-.006,lz+lh/2),(lx-lw/2,YB-.006,lz+lh/2),m,1,1)
cm,nt,b=mat('cm');b.inputs['Base Color'].default_value=(.8,.92,1,1);b.inputs['Roughness'].default_value=.0;b.inputs['Alpha'].default_value=.05;gen('cam',[(WX+WR*math.cos(a),YB+.10,WZ+WR*math.sin(a)) for a in np.linspace(0,2*np.pi,96,endpoint=False)],[tuple(range(96))],cm,None,False)
# kablolar
for k in range(4):
    z=-.9+k*.05;tel(egri([(-B+.10,-2.6,z),(-B+.14,-1.2,z-.06),(-B+.09,.2,z+.02),(-B+.15,1.6,z-.05),(-B+.10,3.2,z)],14),.012,(mav,sar,sy,gri)[k])
# ---------- dünya
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=256,ring_count=128);E_=bpy.context.object;[setattr(p,'use_smooth',True) for p in E_.data.polygons];ER=60;EC=Vector((40,118,-42));E_.scale=(ER,)*3;E_.location=EC;E_.rotation_euler=(.5,.3,1.1)
m,nt,b=mat('dunya');L=nt.links;tc=nt.nodes.new('ShaderNodeTexCoord')
def no(s,d,dis=0,sc_=(1,1,1),r=.55):
    mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sc_;L.new(tc.outputs['Object'],mp.inputs[0]);n_=nt.nodes.new('ShaderNodeTexNoise');n_.inputs['Scale'].default_value=s;n_.inputs['Detail'].default_value=d;n_.inputs['Distortion'].default_value=dis;n_.inputs['Roughness'].default_value=r;L.new(mp.outputs[0],n_.inputs['Vector']);return n_.outputs[0]
def kar(f_,a,b_):
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA'
    for i,v in((0,f_),(6,a),(7,b_)):
        if isinstance(v,tuple):x.inputs[i].default_value=(*v,1)
        else:L.new(v,x.inputs[i])
    return x.outputs[2]
su=kar(ramp(nt,no(3,6),.35,.65),(.004,.022,.085),(.010,.065,.17));kr_=kar(ramp(nt,no(5,10),.38,.62),(.045,.075,.022),(.24,.165,.085));z=ramp(nt,no(1.7,12,.3,r=.6),.515,.535);y1=kar(z,su,kr_)
bl=nt.nodes.new('ShaderNodeMath');bl.operation='MULTIPLY';L.new(ramp(nt,no(3.2,14,1.6,(1,1,2.2),.62),.47,.66),bl.inputs[0]);L.new(ramp(nt,no(1.1,4,.5),.36,.58),bl.inputs[1]);L.new(kar(bl.outputs[0],y1,(.88,.90,.93)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;E_.data.materials.append(m)
m,nt,b=mat('atm');out=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0];lw_=nt.nodes.new('ShaderNodeLayerWeight');lw_.inputs[0].default_value=.5;tr=nt.nodes.new('ShaderNodeBsdfTransparent');em=nt.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(.16,.45,1,1);em.inputs[1].default_value=1.5;mx=nt.nodes.new('ShaderNodeMixShader');cr=nt.nodes.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.55;e[0].color=(0,0,0,1);e[1].position=.86;e[1].color=(.75,)*3+(1,);q=e.new(1.);q.color=(0,0,0,1);nt.links.new(lw_.outputs[1],cr.inputs[0]);nt.links.new(cr.outputs[0],mx.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(em.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],out.inputs[0])
o=bpy.data.objects.new('atm',E_.data.copy());o.data.materials.clear();o.data.materials.append(m);o.location=EC;o.scale=(ER*1.022,)*3;sc.collection.objects.link(o)
l=bpy.data.lights.new('g','SUN');l.energy=5.5;l.color=(1,.96,.90);l.angle=math.radians(.5);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-7,-3.2,6.))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
# yıldızlar
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];c=nt.nodes.new('ShaderNodeTexCoord');v=nt.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=150;nt.links.new(c.outputs['Generated'],v.inputs['Vector']);nt.links.new(ramp(nt,v.outputs['Distance'],.035,.10,1,0),bg.inputs[0]);bg.inputs[1].default_value=1.4
# ---------- süzülen ürün paneli
f=urun(SL,0);bh=int(f.width*.12);A=Image.new('RGB',(f.width,f.height+bh),(20,24,32));A.paste(f,(0,0));c,al=logo(SL,int(f.width*.28),(240,242,246));A.paste(c,((A.width-c.width)//2,f.height+(bh-c.height)//2),al);A.save('tex/uz_af.png')
w=1.16;h=w*A.height/A.width;MP=Matrix.Translation((-.46,1.05,-.02))@Matrix.Rotation(math.radians(9),4,'Z')@Matrix.Rotation(math.radians(-5),4,'Y')@Matrix.Rotation(math.radians(3),4,'X')
kaydet(MP,lambda:(kutu(-w/2-.030,w/2+.030,.004,.040,-h/2-.030,h/2+.030,koy,.012),[kutu(*sorted((s*(w/2+.028),s*(w/2+.046))),-.004,.046,q-.06,q+.06,sar,.004) for s in(-1,1) for q in(-.5,.5)]))
ks=[(-w/2,-.0005,h/2),(w/2,-.0005,h/2),(w/2,-.0005,-h/2),(-w/2,-.0005,-h/2)];KS=[tuple(MP@Vector(p)) for p in ks];yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/uz_af.png',.85),1,1)
# ---------- süzülenler: su damlaları, portakal, görev arması
su_=simple('su',(1,1,1),.0);b=su_.node_tree.nodes['Principled BSDF'];b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.33
def top_(p,r,m,bz=0,sd=0):
    n1,n2=40,24;V=[]
    for j in range(n2+1):
        for i in range(n1):
            t,a=math.pi*j/n2,2*math.pi*i/n1;d=Vector((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)));V.append(Vector(p)+d*r*(1+bz*mn.noise(d*1.3+Vector((sd,0,0)))))
    return gen('tp',V,[(j*n1+i,j*n1+(i+1)%n1,(j+1)*n1+(i+1)%n1,(j+1)*n1+i) for j in range(n2) for i in range(n1)],m)
for i,(x,y,z,r) in enumerate(((.70,.55,-.30,.075),(.92,.70,-.42,.034),(.46,.40,-.40,.022),(.36,.35,-.80,.018),(.86,.62,-.60,.026),(.98,.60,-.62,.013),(.98,.9,-.30,.016))):top_((x,y,z),r,su_,.16,i)
pr,nt,b=mat('port');b.inputs['Base Color'].default_value=(.90,.27,.015,1);b.inputs['Roughness'].default_value=.38;v=nt.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=170;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],v.inputs['Vector']);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.35;bu.inputs['Distance'].default_value=.002;nt.links.new(v.outputs['Distance'],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);top_((.92,.15,.98),.075,pr,.03);tel([(.885,.125,1.040),(.880,.120,1.048)],.006,simple('sap',(.10,.13,.03),.8))
T=Image.new('RGB',(1400,1400),(16,30,74));D=ImageDraw.Draw(T);D.ellipse((40,40,1360,1360),fill=(232,170,44));D.ellipse((85,85,1315,1315),fill=(16,30,74));D.arc((200,560,1200,1560),190,350,fill=(110,170,235),width=26)
for _ in range(46):x,y=R.uniform(230,1170),R.uniform(200,560);q=R.uniform(3,9);D.ellipse((x-q,y-q,x+q,y+q),fill=(240,242,248))
c,al=logo(SL,760,(244,246,250));T.paste(c,(320,640),al);g=ImageFont.truetype(FB,86);D.text((700,900),'GÖREV 01',font=g,fill=(232,170,44),anchor='mm');T.save('tex/uz_arma.png');m,nt,b=mat('arma');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/uz_arma.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.4;bu.inputs['Distance'].default_value=.001;wv=nt.nodes.new('ShaderNodeTexWave');wv.inputs['Scale'].default_value=130;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],wv.inputs[0]);nt.links.new(wv.outputs[1],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
def arma():
    k=72;r=.135;t=np.linspace(0,2*np.pi,k,endpoint=False);gen('ar',[(r*math.cos(a),0,r*math.sin(a)) for a in t]+[(r*math.cos(a),.006,r*math.sin(a)) for a in t],[tuple(range(k))],m,[(.5+.5*math.cos(a),.5+.5*math.sin(a)) for a in t]*2,False);tel([(r*math.cos(a),.002,r*math.sin(a)) for a in t],.005,simple('ark',(.78,.42,.05),.7),True)
kaydet(Matrix.Translation((.66,-.35,-.92))@Matrix.Rotation(math.radians(-20),4,'Z')@Matrix.Rotation(math.radians(16),4,'Y')@Matrix.Rotation(math.radians(-14),4,'X'),arma)
alan((0,-2.4,.6),(0,2,0),1.6,1.2,14,(1,.95,.88)).visible_glossy=False
cek((.12,-2.72,.02),(.04,1.5,.0),45,float(os.environ.get('EX','.0')),6,3.75);sc.camera.data.clip_end=900
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
