import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from mathutils import Matrix
R=random.Random(4);SL='zaee-camo-nakisli-oversize-premium-hoodie'
UR=[SL,'cheetah-baskili-oversize-tisort','washed-grey-boxy-denim-ceket','hrdstudios-baskili-oversize-tisort']
def daire(sl):
    f=urun(sl,0);q=np.array(f).astype('i2');ys,xs=np.nonzero(q.min(2)<225);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();(cx,cy),r=cv2.minEnclosingCircle(np.argwhere(q.min(2)<225)[:,::-1].astype('f4'));cx,cy=.45*cx+.55*(x0+x1)/2,.45*cy+.55*(y0+y1)/2;r=np.sqrt(((np.argwhere(q.min(2)<225)-np.array((cy,cx)))**2).sum(1).max())*1.03;s=int(2*r);A=Image.new('RGB',(s,s),tuple(int(v) for v in np.median(q[:40].reshape(-1,3),0)));A.paste(f,(int(r-cx),int(r-cy)));return A
G=[daire(s) for s in UR]
# --- malzemeler
ink=simple('govde',(.42,.56,.50),.25);kr=simple('krom',(.78,.78,.79),.13,1);ck=simple('celik',(.52,.53,.54),.30,1);sy=simple('siyah',(.012,.012,.013),.35);las=simple('lastik',(.02,.02,.022),.55);bey=simple('beyaz',(.78,.77,.73),.35);kir=simple('kirmizi',(.55,.03,.02),.35);am=isikli('ledy',(.25,1,.45),5);ek=isikli('ekran',(1,.22,.05),4)
# duvar: üst pembe boya, yan karolar
dv=simple('duvar',(.66,.17,.15),.6);yuzey((-4,.0,0),(4,.0,0),(4,.0,4),(-4,.0,4),dv,1,1)
# zemin: dama
for i in range(-9,10):
    for j in range(14):
        c=(i+j)%2;m=bpy.data.materials.get('z%d'%c) or simple('z%d'%c,((.72,.70,.64),(.035,.04,.045))[c],.16);x=i*.305;y=-.75-j*.305+.305;kutu(x-.1515,x+.1515,y-.3035,y-.0005,-.02,0,m,.0008)
yuzey((-4,-6,-.004),(4,-6,-.004),(4,0,-.004),(-4,0,-.004),simple('derz',(.12,.11,.10),.8),1,1)
def halka(cx,cz,prof,m,k=128):
    t=np.linspace(0,2*np.pi,k,endpoint=False);V=np.concatenate([np.c_[cx+r*np.cos(t),np.full(k,y),cz+r*np.sin(t)] for r,y in prof]);return gen('halka',V,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(prof)-1) for i in range(k)],m)
W_,H_=.86,1.06;YF=-.78;RC=.268;DK=[]
def makine(x,z,im,k):
    kutu(x-W_/2+.004,x+W_/2-.004,YF,0,z+.004,z+H_-.004,ink,.014)
    kutu(x-W_/2+.03,x+W_/2-.03,YF-.006,YF+.01,z+H_-.185,z+H_-.035,ck,.004)
    cz=z+.44;halka(x,cz,[(.375,YF+.002),(.375,YF-.020),(.366,YF-.030),(.335,YF-.034),(.322,YF-.050),(.300,YF-.056),(.284,YF-.050),(.278,YF-.030),(.276,YF-.004)],kr);halka(x,cz,[(.279,YF-.034),(.274,YF-.040),(.268,YF-.036),(.267,YF-.012)],las)
    m,nt,b=mat('ic%d'%k);t=nt.nodes.new('ShaderNodeTexImage');im.resize((900,900)).save('tex/cm%d.png'%k);t.image=bpy.data.images.load(K+'tex/cm%d.png'%k);nt.links.new(t.outputs[0],b.inputs['Emission Color']);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Emission Strength'].default_value=.5
    yuzey((x-RC,YF-.014,cz-RC),(x+RC,YF-.014,cz-RC),(x+RC,YF-.014,cz+RC),(x-RC,YF-.014,cz+RC),bpy.data.materials['govde'] if 0 else m,1,1) if 0 else None
    n=96;tt=np.linspace(0,2*np.pi,n,endpoint=False);gen('cam',np.c_[x+RC*np.cos(tt),np.full(n,YF-.014),cz+RC*np.sin(tt)],[tuple(range(n))],m,np.c_[.5+.5*np.cos(tt),.5+.5*np.sin(tt)],False);DK.append((x,cz,im))
    # menteşe, kol
    kutu(x-.405,x-.345,YF-.045,YF,cz-.07,cz+.07,kr,.008);tel([(x-.385,YF-.03,cz-.085),(x-.385,YF-.03,cz+.085)],.012,ck);kutu(x+.335,x+.402,YF-.062,YF-.012,cz-.055,cz+.055,kr,.014)
    # panel: ekran, düğmeler, jeton, çekmece
    zp=z+H_-.110;kutu(x-.37,x-.15,YF-.012,YF,zp-.045,zp+.045,sy,.006)
    seg={'0':'abcdef','2':'abged','3':'abgcd','4':'fgbc','8':'abcdefg','5':'afgcd','1':'bc','7':'abc'}
    for i,ch in enumerate(('28','34','15','40')[k]):
        gx=x-.315+i*.060;gz=zp;w,h=.034,.026
        S={'a':(gx,gx+w,gz+h-.002,gz+h+.003),'g':(gx,gx+w,gz-.0025,gz+.0025),'d':(gx,gx+w,gz-h-.003,gz-h+.002),'f':(gx-.003,gx+.002,gz+.002,gz+h),'b':(gx+w-.002,gx+w+.003,gz+.002,gz+h),'e':(gx-.003,gx+.002,gz-h,gz-.002),'c':(gx+w-.002,gx+w+.003,gz-h,gz-.002)}
        for q in seg[ch]:a=S[q];kutu(a[0],a[1],YF-.0135,YF-.012,a[2],a[3],ek,0)
    for i in range(4):
        X=x-.095+i*.052;tel([(X,YF-.006,zp),(X,YF-.016,zp)],.0165,bey if i<3 else kir)
        if i==k%4:tel([(X,YF-.004,zp+.034),(X,YF-.009,zp+.034)],.004,am)
    kutu(x+.13,x+.235,YF-.022,YF,zp-.055,zp+.055,ck,.006);kutu(x+.180,x+.186,YF-.0235,YF-.018,zp+.002,zp+.036,sy,0);kutu(x+.150,x+.215,YF-.0235,YF-.02,zp-.042,zp-.018,sy,.002)
    kutu(x+.26,x+.375,YF-.014,YF,zp-.05,zp+.05,bey,.006);kutu(x+.285,x+.35,YF-.024,YF-.01,zp-.032,zp-.020,kr,.003)
Z0=.14;kutu(-2.6,2.6,-.74,0,0,Z0,simple('kaide',(.10,.105,.11),.4),.004)
k=0
P=[(-W_/2,Z0+H_),(W_/2,Z0+H_),(-W_/2,Z0),(W_/2,Z0)]
for k,(x,z) in enumerate(P):makine(x,z,G[k],k)
for x in(-1.5*W_,1.5*W_):
    for z in(Z0,Z0+H_):kutu(x-W_/2+.004,x+W_/2-.004,YF,0,z+.004,z+H_-.004,ink,.014)
zt=Z0+2*H_;kutu(-2.6,2.6,-.80,0,zt,zt+.05,ck,.006)
# neon ZAEE tabela
PL,o_=logo_cizgi(SL);lw=1.02;nm=isikli('neon',(1,.86,.70),7)
for p in PL:
    Q=[(-lw/2+u*lw,-.075,zt+.33+(o_/2-v)*lw) for u,v in p];tel(Q,.0085,nm,True)
    for u in Q[::2]:tel([(u[0],-.07,u[2]),(u[0],0,u[2])],.004,sy)
# tel sepetli araba, katlı giysiler
bx,by=1.13,-1.22
def tl(a,b,r=.0045):tel([a,b],r,kr)
bw,bd,z0,z1=.31,.21,.34,.60
for z,s in((z0,.88),(z0+.09,.92),(z0+.18,.96),(z1,1)):tel([(bx-bw*s,by-bd*s,z),(bx+bw*s,by-bd*s,z),(bx+bw*s,by+bd*s,z),(bx-bw*s,by+bd*s,z)],.0075 if z==z1 else .0045,kr,True)
for i in range(15):
    u=-1+2*i/14
    for sy_ in(-1,1):tl((bx+u*bw*.88,by+sy_*bd*.88,z0),(bx+u*bw,by+sy_*bd,z1),.0032)
    tl((bx+u*bw*.88,by-bd*.88,z0),(bx+u*bw*.88,by+bd*.88,z0),.0032)
for i in range(10):
    u=-1+2*i/9
    for sx in(-1,1):tl((bx+sx*bw*.88,by+u*bd*.88,z0),(bx+sx*bw,by+u*bd,z1),.0032)
for sx in(-1,1):
    for s2 in(-1,1):tl((bx+sx*bw*.8,by+s2*bd*.8,z0),(bx+sx*bw*.8,by+s2*bd*.8,.075),.010);tel([(bx+sx*bw*.8-.012,by+s2*bd*.8,.035),(bx+sx*bw*.8+.012,by+s2*bd*.8,.035)],.035,las)
    tl((bx+sx*bw*.8,by-bd*.8,.14),(bx+sx*bw*.8,by+bd*.8,.14),.007);tl((bx+sx*bw*.96,by+bd,z1),(bx+sx*bw*.96,by+bd,1.0),.009)
tl((bx-bw*.96,by+bd,1.0),(bx+bw*.96,by+bd,1.0),.009)
def kumas(ad,c):
    m,nt,b=mat(ad);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.3;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.35;bu.inputs['Distance'].default_value=.002;nt.links.new(noise(nt,260,3),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);return m
KM=[kumas('k%d'%i,c) for i,c in enumerate(((.60,.56,.48),(.03,.03,.035),(.42,.05,.04),(.10,.15,.28),(.55,.38,.12),(.12,.19,.13)))]
def katli(x,y,z,w,d,h,m,a=0):
    """katlı giysi: yumuşak kenarlı, önde kat izi"""
    o=kutu(-w/2,w/2,-d/2,d/2,0,h,m,0);s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=5
    e=o.data.edges;at=o.data.attributes.new('crease_edge','FLOAT','EDGE');[setattr(v,'value',.80) for v in at.data]
    t=bpy.data.textures.new('dl','CLOUDS');t.noise_scale=.13;q=o.modifiers.new('d','DISPLACE');q.texture=t;q.strength=.014;q.texture_coords='GLOBAL';o.location=(x,y,z);o.rotation_euler=(0,0,a);[setattr(p,'use_smooth',True) for p in o.data.polygons]
z=z0+.008
for i,c in enumerate((3,0,2,1,4,0)):h=R.uniform(.050,.062);katli(bx-.125+R.uniform(-.008,.008),by,z,.235,.33,h+.012,KM[c],R.uniform(-.04,.04));z+=h
z=z0+.008
for i,c in enumerate((1,4,5,0,3)):h=R.uniform(.052,.064);katli(bx+.125+R.uniform(-.008,.008),by,z,.235,.33,h+.012,KM[c],R.uniform(-.04,.04));z+=h
# deterjan kutusu (ZAEE) + şişe, makinenin üst rafında değil yerde solda taburede
tx,ty=-1.0,-1.20;ah=simple('ahsap',(.42,.24,.11),.45);tel([(tx,ty,.44),(tx,ty,.475)],.185,ah)
for i in range(4):a=i*math.pi/2+.6;tl((tx+.11*math.cos(a),ty+.11*math.sin(a),.44),(tx+.17*math.cos(a),ty+.17*math.sin(a),0),.011)
c,a=logo(SL,700,(250,246,236));T=Image.new('RGB',(900,1200),(196,40,30));d=__import__('PIL.ImageDraw',fromlist=['x']).Draw(T);d.rectangle((0,760,900,1200),fill=(244,238,222));[d.ellipse((R.randint(-60,880),R.randint(520,900))+(0,0),fill=None) if 0 else None for _ in range(1)]
for i in range(46):
    x,y,r=R.randint(-40,940),R.randint(640,880),R.randint(18,82);d.ellipse((x-r,y-r,x+r,y+r),fill=(244,238,222))
T.paste(c,(100,270),a);T.save('tex/kutu.png');m,nt,b=mat('kutu');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/kutu.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.4
M=Matrix.Translation((tx-.03,ty,.476))@Matrix.Rotation(math.radians(-10),4,'Z');o=kutu(-.095,.095,-.035,.035,0,.253,simple('kk',(.55,.02,.012),.4),.001);o.matrix_world=M;o=yuzey((-.0945,-.0353,.0005),(.0945,-.0353,.0005),(.0945,-.0353,.2525),(-.0945,-.0353,.2525),m,1,1);o.matrix_world=M
halka_=[(.0,0),(.036,0),(.040,.004),(.040,.135),(.034,.155),(.016,.172),(.016,.185),(.022,.186),(.022,.215),(.0,.215)];t=np.linspace(0,2*np.pi,48,endpoint=False);sx_,sy_=tx+.118,ty-.06
for a,b_,m in((0,7,simple('sise',(.80,.62,.10),.3)),(7,10,bey)):q=halka_[a:b_+1];gen('sise',np.concatenate([np.c_[sx_+r*np.cos(t),sy_+r*np.sin(t),np.full(48,.476+z)] for r,z in q]),[(j*48+i,j*48+(i+1)%48,(j+1)*48+(i+1)%48,(j+1)*48+i) for j in range(len(q)-1) for i in range(48)],m)
# ışık: yandan pencere güneşi + tavan floresanı
dunya((.85,.92,1),.35);alan((0,-1.9,3.6),(0,-.6,.9),2.6,.25,55,(1,.95,.88));alan((-3.6,-3.6,2.3),(0,-.6,1),1.6,1.8,130,(.92,.96,1));o=alan((3.0,-4.5,3.0),(.2,-.6,.8),.12,.12,150,(1,.80,.56))
cek((-.55,-5.2,1.38),(.0,-.5,1.33),32,float(os.environ.get('EX','-.05')),7,4.5)
D=oku()
for x,cz,im in DK:
    S=im.width;yy,xx=np.mgrid[0:S,0:S];
    kos=[(x-RC,YF-.014,cz+RC),(x+RC,YF-.014,cz+RC),(x+RC,YF-.014,cz-RC),(x-RC,YF-.014,cz-RC)];Y,_=yapistir(np.zeros_like(D),kos,im,OUT)
    n=256;t=np.linspace(0,2*np.pi,n,endpoint=False);pt=np.float32([[(q:=wtc(sc,sc.camera,Vector((x+(RC-.0015)*math.cos(a),YF-.014,cz+(RC-.0015)*math.sin(a))))).x*W0,(1-q.y)*H0] for a in t]);m=np.zeros((H0*2,W0*2),'f4');cv2.fillPoly(m,[np.int32(np.round(pt*32))],1.,cv2.LINE_AA,4);m=cv2.resize(m,(W0,H0),interpolation=cv2.INTER_AREA)[...,None];D=D*(1-m)+Y*m
yaz(D)
