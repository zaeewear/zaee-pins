import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
from mathutils import Matrix
R=random.Random(21);SL='desenli-triko-kazak';FS='/usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf'
def ahsap(ad,c1,c2,eks,r=.35):
    m,nt,b=mat(ad);s=[14,14,14];s[eks]=.8;L=nt.links;n=noise(nt,2.2,8,s);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*c1,1);mx.inputs[7].default_value=(*c2,1);L.new(ramp(nt,n,.35,.68),mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=.25;b.inputs['Coat Roughness'].default_value=.2;return m
C1,C2=(.045,.018,.008),(.135,.058,.024);ax=ahsap('ax',C1,C2,0);az=ahsap('az',C1,C2,2)
alt=simple('altin',(.78,.52,.20),.25,1);kagit_=simple('kagit',(.74,.65,.50),.8)
# ---------- raflar (arka duvar)
Y=3.35;PAL=[(.10,.022,.018),(.018,.042,.026),(.016,.022,.050),(.12,.055,.022),(.055,.026,.014),(.20,.12,.055),(.026,.022,.020),(.16,.075,.028),(.30,.21,.12)]
cilt=[]
for i,c in enumerate(PAL):
    m,nt,b=mat('ci%d'%i);n=noise(nt,9,6);h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=(*c,1);nt.links.new(ramp(nt,n,.3,.7,.7,1.35),h.inputs['Value']);nt.links.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45;cilt.append(m)
KV={i:([],[]) for i in range(len(PAL)+2)}
def kitap(x,w,z,h,d,y,ci,yat=0):
    # yuvarlak sırtlı gövde; ön -y
    n=7;P=[(x+w/2-w/2*math.cos(a),y-.010*math.sin(a)) for a in np.linspace(0,math.pi,n)]+[(x+w,y+d),(x,y+d)]
    def ekle(k,P,z0,z1,kapak=True):
        V,F=KV[k];b=len(V);q=len(P);sh=lambda px,zz:px+yat*(zz-z)
        V+=[(sh(a,z0),c,z0) for a,c in P]+[(sh(a,z1),c,z1) for a,c in P];F+=[(b+i,b+(i+1)%q,b+q+(i+1)%q,b+q+i) for i in range(q)];F.append(tuple(b+q+i for i in range(q)))
    ekle(ci,P,z,z+h)
    G=[(a,c-.0012) for a,c in P[:n]]+[(x+w,y+.01),(x,y+.01)]
    if R.random()<.75:
        for u in R.choice(((.12,.16,.84,.88),(.10,.115,.70,.715,.885,.90),(.2,.215,.25,.265,.8,.815))) and [R.choice(((.12,.14),(.18,.19),(.25,.26))),R.choice(((.70,.72),(.80,.815),(.62,.63))),(.88,.90)]:ekle(9,G,z+h*u[0],z+h*u[1])
    if R.random()<.4:ekle(R.choice((9,0,1)),G,z+h*.66,z+h*.80)
raf=[.10+i*.385 for i in range(13)];BW=1.18
for bx in range(-3,3):
    x0=bx*BW+.25
    kutu(x0-.045,x0+.045,Y-.03,Y+.34,0,5.2,az,.008);kutu(x0-.025,x0+.025,Y-.045,Y-.02,.1,5.2,az,.010)
    for z in raf:
        kutu(x0+.03,x0+BW-.03,Y,Y+.33,z-.032,z,ax,.004)
        x=x0+.05;son=x0+BW-.05
        while x<son-.03:
            if R.random()<.035:
                x+=R.uniform(.03,.09);continue
            if R.random()<.05 and son-x>.30:   # yatay yığın
                zz=z
                for _ in range(R.randint(2,4)):
                    w=R.uniform(.21,.27);t=R.uniform(.025,.05);k=R.randrange(9);V,F=KV[k];b=len(V);V+=[(x+a,y_,q) for q in(zz,zz+t) for a,y_ in((0,Y+.03),(w,Y+.03),(w,Y+.22),(0,Y+.22))];F+=[tuple(b+i for i in f) for f in((4,5,6,7),(0,1,5,4),(1,2,6,5),(3,0,4,7))];zz+=t+.001
                x+=.28;continue
            k=R.randrange(9);hh=R.uniform(.22,.325);n=R.choice((1,1,1,1,3,4,6));w=R.uniform(.022,.058)
            for _ in range(n):
                if x+w>son:break
                kitap(x,w,z,hh if n>1 else R.uniform(.20,.325),.2,Y+.05+(0 if n>1 else R.uniform(-.015,.03)),k);x+=w+.0012
            if n==1 and R.random()<.06 and x<son-.12:kitap(x+.0,w,z,.24,.2,Y+.05,R.randrange(9),.16);x+=w+.055
    for z in(raf[0],):kutu(x0,x0+BW,Y-.02,Y+.3,0,.09,ax,.004)
for k,(V,F) in KV.items():
    if V:gen('kt%d'%k,V,F,cilt[k] if k<9 else alt,None,False)
yuzey((-6,Y+.32,0),(6,Y+.32,0),(6,Y+.32,6),(-6,Y+.32,6),simple('ark',(.02,.009,.005),.7),1,1)
# merdiven ve pirinç ray
tel([(-4,Y-.12,3.05),(4,Y-.12,3.05)],.016,alt);mx_=.98
for s in(-.21,.21):tel([(mx_+s,Y-.95,0),(mx_+s,Y-.13,3.15)],.024,az)
for i in range(1,11):t=i/11*3.05;y=Y-.95+.82*t/3.15;tel([(mx_-.21,y,t),(mx_+.21,y,t)],.015,ax)
# ---------- sol duvar: pencereler, güneş
dv=simple('duvar',(.30,.23,.16),.8);X=-2.9;kutu(X-.2,X,-5,5,0,.95,dv,0);kutu(X-.2,X,-5,5,4.3,6,dv,0)
PY=[-3.1,-1.4,.3,2.0]
for y in PY+[3.7]:kutu(X-.2,X,y-.85+.62-.05,y+.23,.95,4.3,dv,0) if 0 else kutu(X-.2,X,y-.85-.22,y-.85+.22,.95,4.3,dv,0)
for y in PY:
    for q in(-.32,0,.32):kutu(X-.12,X-.08,y+q-.014,y+q+.014,.95,4.3,az,0)
    for z in np.arange(1.45,4.3,.5):kutu(X-.12,X-.08,y-.65,y+.65,z-.014,z+.014,az,0)
yuzey((-7,-5,5.6),(7,-5,5.6),(7,5,5.6),(-7,5,5.6),dv,1,1);yuzey((-7,-6,0),(7,-6,0),(7,5,0),(-7,5,0),ax,1,1);yuzey((4,-6,0),(4,5,0),(4,5,6),(4,-6,6),dv,1,1)
def gunes(d,e,c,a):
    l=bpy.data.lights.new('g','SUN');l.energy=e;l.color=c;l.angle=math.radians(a);o=bpy.data.objects.new('g',l);o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
gunes((1,.80,-.52),9,(1,.74,.44),.7)
alan((X-.05,.2,2.6),(1,.6,1.2),5.5,3,95,(1,.86,.70));alan((1.8,-2.6,2.6),(0,0,1),1.4,1.4,26,(1,.80,.58)).visible_glossy=False
# ---------- masa
TZ=.78;ms=kaplama('masa','dark_wood',1.1,(.1,.2),.95,.62,.7,.0);kutu(-1.6,1.6,-1.1,1.25,TZ-.05,TZ-.0005,az,.01);yuzey((-1.6,-1.1,TZ),(1.6,-1.1,TZ),(1.6,1.25,TZ),(-1.6,1.25,TZ),ms,3.2,2.35)
# ---------- açık kitap + sehpa
f=urun(SL,0);PW,PH=.300,.430;fw=.232;fh=.332;A=f.crop((0,0,f.width,min(f.height,int(f.width*fh/fw))));fh=fw*A.height/A.width
px=4200;ppm=px/PW;Hp=int(PH*ppm);kr=(240,228,204);ink=(58,34,20)
Sg=Image.new('RGB',(px,Hp),kr);D=ImageDraw.Draw(Sg);g=ImageFont.truetype(FS%'Italic',150)
FX0=.046;FZ1=PH-.036   # foto sol kenarı (cilt payından) ve üstü
def orta(D,x,y,t,g,c):D.text((x-D.textlength(t,font=g)/2,y),t,font=g,fill=c)
orta(D,(FX0+fw/2)*ppm,(PH-FZ1+fh+.014)*ppm,'Desenli Triko Kazak',g,ink);A2=A.copy();A2.thumbnail((3200,5000));Sg.paste(A2.resize((int(fw*ppm),int(fh*ppm))),(int(FX0*ppm),int((PH-FZ1)*ppm)));Sg.save('tex/kp_sag.png')
So=Image.new('RGB',(px,Hp),kr);D=ImageDraw.Draw(So);cx=(PW-FX0-fw/2)*ppm;m_=.030*ppm
D.rectangle((cx-fw/2*ppm,.036*ppm,cx+fw/2*ppm,Hp-.036*ppm),outline=ink,width=14);D.rectangle((cx-fw/2*ppm+60,.036*ppm+60,cx+fw/2*ppm-60,Hp-.036*ppm-60),outline=ink,width=5)
c_,al=logo(SL,int(.150*ppm),ink);So.paste(c_,(int(cx-c_.width/2),int(.135*ppm)),al);D.rectangle((cx-.02*ppm,.205*ppm,cx+.02*ppm,.205*ppm+9),fill=ink)
for i,(t,p) in enumerate((('Kahveden beje',250),('geçişli triko',250))):orta(D,cx,.228*ppm+i*320,t,ImageFont.truetype(FS%'Italic',p),ink)
orta(D,cx,.340*ppm,'KIŞ KİTAPLIĞI',ImageFont.truetype(FS%'Regular',150),ink);So.save('tex/kp_sol.png')
def sayfa(ad,fn):
    m,nt,b=mat(ad);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.7;return m
once=set(sc.collection.objects);ZF=.034
def prof(x):return ZF*(1-(1-min(1,x/.040))**2.6)**.5 if x<.040 else ZF
xs=list(np.linspace(0,.04,14))+list(np.linspace(.045,PW,8))
for s in(1,-1):
    V=[(s*x,y,prof(x)+.004) for y in(-PH/2,PH/2) for x in xs];n=len(xs);uv=[((x/PW) if s>0 else 1-x/PW,v) for v in(0,1) for x in xs]
    gen('sy',V,[(i,i+1,n+i+1,n+i) if s>0 else (i+1,i,n+i,n+i+1) for i in range(n-1)],sayfa('sg' if s>0 else 'sl','tex/kp_sag.png' if s>0 else 'tex/kp_sol.png'),uv)
    # sayfa kenarları: ince katmanlar
    for k in range(15):
        z=k*.0021+.0030;w=PW+.0008*R.uniform(-1,1)-.0025*(k/17);e=.0006*R.uniform(-1,1);kutu(*sorted((s*(.006+.03*(k/17)**2.2),s*w)),-PH/2+e,PH/2-e,z,z+.0016,kagit_,0)
    kutu(*sorted((s*.012,s*(PW+.012))),-PH/2-.010,PH/2+.010,-.004,.0025,cilt[0],.0015)
kutu(-.022,.022,-PH/2-.010,PH/2+.010,-.007,-.002,cilt[0],.002)
# ayraç kurdele
V=[]
for i,p in enumerate(egri([(.004,PH/2+.002,.012),(.006,.1,.014),(.004,-.1,.013),(.008,-PH/2-.004,.016),(.014,-PH/2-.030,-.010),(.010,-PH/2-.075,-.018)],6)):V+=[(p[0]-.004,p[1],p[2]),(p[0]+.004,p[1],p[2]+.0005)]
gen('ay',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(V)//2-1)],simple('kur',(.20,.018,.020),.4))
# sehpa: arka tabla + alt çıta + pirinç köşe
kutu(-.27,.27,-PH/2-.02,PH/2-.03,-.026,-.008,ax,.005);kutu(-.31,.31,-PH/2-.034,-PH/2-.0125,-.026,.046,ax,.006)
for s in(-1,1):kutu(s*.22-.012,s*.22+.012,-PH/2-.0365,-PH/2-.034,-.02,.040,alt,.001)
t_=math.radians(66);yaw=Matrix.Rotation(math.radians(-7),4,'Z');MM=Matrix.Translation((0,0,TZ+.045+(PH/2+.034)*math.sin(t_)))@yaw@Matrix(((1,0,0,0),(0,math.cos(t_),-math.sin(t_),0),(0,math.sin(t_),math.cos(t_),0),(0,0,0,1)))
for o in set(sc.collection.objects)-once:o.matrix_world=MM@o.matrix_world
once=set(sc.collection.objects);kutu(-.24,.24,-.13,.20,TZ+.001,TZ+.030,ax,.008);tel([(0,.17,TZ+.03),(0,.04,TZ+.30)],.012,alt);
for o in set(sc.collection.objects)-once:o.matrix_world=yaw@o.matrix_world
yz=ZF+.0045;KS=[tuple(MM@Vector((x,y-PH/2,yz))) for x,y in((FX0,FZ1),(FX0+fw,FZ1),(FX0+fw,FZ1-fh),(FX0,FZ1-fh))]
# ---------- masadakiler: kitap yığını, lamba
def torna(x,y,z,pr_,M_,k=72):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('tn',[(x+r_*math.cos(a),y+r_*math.sin(a),z+h_) for r_,h_ in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],M_)
z=TZ
for i,(w,d,t,k,a) in enumerate(((.27,.20,.045,1,8),(.25,.185,.036,0,-6),(.235,.17,.050,3,14),(.20,.15,.028,2,2))):
    once=set(sc.collection.objects);kutu(-w/2,w/2,-d/2,d/2,0,.003,cilt[k],.001);kutu(-w/2,w/2,-d/2,d/2,t-.003,t,cilt[k],.001);kutu(-w/2+.004,w/2-.004,-d/2+.004,d/2-.005,.003,t-.003,kagit_,0);kutu(-w/2,w/2,-d/2-.002,-d/2+.004,.0,t,cilt[k],.002)
    for q in(-.38,-.30,.30,.38):kutu(w*q-.002,w*q+.002,-d/2-.0028,-d/2,.001,t-.001,alt,0)
    if i in(0,2):
        T=Image.new('RGBA',(900,int(900*t/.09)),(0,0,0,0));c,al=logo(SL,620,(226,178,92));T.paste(c,((900-c.width)//2,(T.height-c.height)//2),al);fn='tex/sirt%d.png'%i;T.save(fn);m,nt,b=mat('sr%d'%i);q=nt.nodes.new('ShaderNodeTexImage');q.image=bpy.data.images.load(K+fn);nt.links.new(q.outputs[0],b.inputs['Base Color']);nt.links.new(q.outputs[1],b.inputs['Alpha']);b.inputs['Metallic'].default_value=.6;b.inputs['Roughness'].default_value=.35;yuzey((-.045,-d/2-.0024,0),(.045,-d/2-.0024,0),(.045,-d/2-.0024,t),(-.045,-d/2-.0024,t),m,1,1)
    M=Matrix.Translation((-.36,-.24,z))@Matrix.Rotation(math.radians(a),4,'Z')
    if i==0:M=Matrix.Translation((.285,-.27,z))@Matrix.Rotation(math.radians(-9),4,'Z')
    if i>=1:M=Matrix.Translation((.285+.008*i,-.27,z))@Matrix.Rotation(math.radians(a*.7-6),4,'Z')
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
    z+=t+.0008
    if i==1:break
# bankacı lambası
lx,ly=-.455,.50;torna(lx,ly,TZ,[(.001,.022),(.03,.024),(.078,.014),(.085,.004),(.085,0)],alt);tel([(lx,ly,TZ+.02),(lx,ly,TZ+.40)],.009,alt);tel([(lx-.10,ly,TZ+.40),(lx+.10,ly,TZ+.40)],.006,alt)
cam=simple('yesil',(.004,.075,.026),.10);b=cam.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(.02,.40,.10,1);b.inputs['Emission Strength'].default_value=.22
V=[];n=22;q=14
for j in range(q):
    u=j/(q-1)*2-1;s=(1-abs(u)**6*.35)
    for i in range(n):a=math.radians(12)+math.radians(150)*i/(n-1);V.append((lx+u*.155,ly-.085*s*math.cos(a)*1.0,TZ+.345+.085*s*math.sin(a)))
F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(q-1) for i in range(n-1)];F+=[tuple(range(n)),tuple((q-1)*n+i for i in range(n))];gen('ls',V,F,cam)
tel([(lx-.09,ly,TZ+.375),(lx+.09,ly,TZ+.375)],.014,isikli('amp',(1,.72,.40),14));alan((lx,ly,TZ+.34),(lx,ly-.02,TZ),.26,.10,3.2,(1,.72,.42))
# dolma kalem
once=set(sc.collection.objects);sk=simple('kalem',(.012,.012,.014),.12)
for r0,r1,x0,x1,m in((.0045,.0058,0,.045,sk),(.0060,.0064,.045,.050,alt),(.0062,.0066,.050,.118,sk),(.0066,.0066,.118,.122,alt),(.0064,.0045,.122,.138,sk)):o=torna(0,0,0,[(.0001,x0),(r0,x0),(r1,x1),(.0001,x1)],m,40);o.matrix_world=Matrix.Rotation(math.pi/2,4,'Y')
gen('uc',[(0,-.0035,.0025),(0,.0035,.0025),(-.020,0,.001),(-.006,-.0038,.002),(-.006,.0038,.002)],[(0,3,2,4,1)],alt,None,False);tel([(.052,0,.0072),(.095,0,.0085)],.0012,alt)
for o in set(sc.collection.objects)-once:o.matrix_world=Matrix.Translation((-.27,-.40,TZ+.0068))@Matrix.Rotation(math.radians(24),4,'Z')@o.matrix_world
alan((-.9,-1.3,1.7),(-.1,0,1.05),.5,.5,5,(1,.88,.72)).visible_glossy=False
dunya((1,.80,.58),.07)
cek((.10,-1.42,1.37),(.0,0,1.065),32,float(os.environ.get('EX','.35')),4.5,1.42)
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
