import sys,glob;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
R=random.Random(6);SA='samuray-nakisli-oversize-double-zip-hoodie';IL='illusion-nakis-detayli-oversize-deri-ceket'
pr=simple('pirinc',(.72,.47,.18),.22,1);bor=simple('bordo',(.17,.012,.018),.22);ko=simple('koyu',(.018,.016,.018),.35);kr=simple('krem',(.72,.66,.54),.45);amp=isikli('ampul',(1,.60,.26),float(os.environ.get('AM','26')));duy=simple('duy',(.12,.09,.05),.4,.6)
# --- cephe: yivli bordo paneller, pirinç çıtalar
kutu(-5,5,0,.2,0,5,bor,0)
def yiv(a,b,z0=.42,z1=2.5):
    n=int(round((b-a)/.052));w=(b-a)/n
    for i in range(n):tel([(a+(i+.5)*w,.004,z0),(a+(i+.5)*w,.004,z1)],w*.47,bor)
PW=.98;f1=urun(IL,0);f2=urun(SA,0);PZ=.66;L=[]
for cx,im in((-.62,f1),(.62,f2)):
    h=PW*im.height/im.width;L.append((cx-PW/2,PZ,PW,h,im))
yiv(-3.4,-1.24);yiv(-.045,.045);yiv(1.24,3.4)
kutu(-3.4,3.4,-.05,0,.0,.40,ko,.006);kutu(-3.4,3.4,-.06,0,.40,.425,pr,.004);kutu(-3.4,3.4,-.05,0,2.42,2.45,pr,.004)
for x in(-1.24,1.24,-.075,.075):kutu(x-.008,x+.008,-.03,0,.425,2.42,pr,.003)
EK=[]
for k,(x,z,w,h,im) in enumerate(L):
    F=.075;yp=-.045
    for a in((x-F,x+w+F,z-F,z),(x-F,x+w+F,z+h,z+h+F),(x-F,x,z,z+h),(x+w,x+w+F,z,z+h)):kutu(a[0],a[1],-.09,.0,a[2],a[3],ko,.006)
    for a in((x-.012,x+w+.012,z-.012,z),(x-.012,x+w+.012,z+h,z+h+.012),(x-.012,x,z,z+h),(x+w,x+w+.012,z,z+h)):kutu(a[0],a[1],-.096,-.05,a[2],a[3],pr,.002)
    im.save('tex/sn%d.png'%k);yuzey((x,yp,z),(x+w,yp,z),(x+w,yp,z+h),(x,yp,z+h),isikli('af%d'%k,K+'tex/sn%d.png'%k,1.5),1,1);EK.append(([(x,yp,z+h),(x+w,yp,z+h),(x+w,yp,z),(x,yp,z)],im))
    # çerçevede ampuller
    nx,nz=11,16
    for i in range(nx):
        X=x-F/2+(w+F)*i/(nx-1)
        for Z in(z-F/2,z+h+F/2):EK.append(None) if 0 else L.append(None) if 0 else None;bpy.data and tel([(X,-.088,Z),(X,-.097,Z)],.011,duy);L_=(X,-.108,Z);globals().setdefault('AP',[]).append(L_)
    for i in range(1,nz-1):
        Z=z-F/2+(h+F)*i/(nz-1)
        for X in(x-F/2,x+w+F/2):tel([(X,-.088,Z),(X,-.097,Z)],.011,duy);AP.append((X,-.108,Z))
# --- markiz (saçak)
mx,my,m0,m1=1.80,-1.45,2.62,3.27
kutu(-mx,mx,my,0,m0,m0+.03,simple('tavan',(.55,.33,.14),.18,.9),0);kutu(-mx,mx,my+.02,0,m0+.03,m1-.02,ko,0)
for z in(m0-.035,m1-.02):kutu(-mx-.04,mx+.04,my-.05,my+.03,z,z+.075,pr,.012)
for x in(-mx,mx):
    for z in(m0-.035,m1-.02):kutu(x-.04,x+.04,my,0,z,z+.075,pr,.012)
for i in range(13):
    for j in range(5):AP.append((-mx+.16+i*(2*mx-.32)/12,my+.17+j*.29,m0-.028))
for i in range(37):
    X=-mx+.0+i*2*mx/36;AP.append((X,my-.062,m0+.002));AP.append((X,my-.062,m1+.018))
# ışıklı yüz: solda büyük ZAEE, altında harfli program
fn=[p for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf') if os.path.exists(p)];FT=(fn or sorted(glob.glob('/usr/share/fonts/**/*Bold*.ttf',recursive=True)))[0]
Wd,Hd=4100,600;T=Image.new('RGB',(Wd,Hd),(250,238,208));d=ImageDraw.Draw(T)
c,a=logo(SA,1330,(168,18,22));T.paste(c,(150,(Hd-c.height)//2),a);d.rectangle((1640,60,1652,Hd-60),fill=(150,120,80))
for z in(300,):d.rectangle((1690,z-3,Wd-60,z+3),fill=(196,176,138))
ft=ImageFont.truetype(FT,205)
for s,y in(('SAMURAY  21.30',72),('ILLUSION  19.15',344)):
    x=1760
    for ch in s:
        w=d.textlength(ch,font=ft);j=R.randint(-5,5);d.text((x,y+j-30),ch,font=ft,fill=(20,17,16));x+=w+16
T.save('tex/markiz.png');yuzey((-mx+.03,my-.004,m0+.045),(mx-.03,my-.004,m0+.045),(mx-.03,my-.004,m1-.03),(-mx+.03,my-.004,m1-.03),isikli('mk',K+'tex/markiz.png',1.35),1,1)
kutu(-mx,mx,my-.002,my+.02,m0+.03,m1,ko,0)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.0165,segments=20,ring_count=12);b0=bpy.context.object;b0.data.materials.append(amp);b0.location=AP[0];[setattr(p,'use_smooth',True) for p in b0.data.polygons]
for p in AP[1:]:o=bpy.data.objects.new('a',b0.data);o.location=p;sc.collection.objects.link(o)
# --- zemin: ıslak kaldırım, kırmızı halı
ka=kaplama('kaldirim','concrete_floor_worn_001',2.4,(.1,.3),.5,.55,.9,.25,(1.5,.36,.50));yuzey((-6,-7,0),(6,-7,0),(6,0,0),(-6,0,0),ka,12,7)
m,nt,b=mat('hali');b.inputs['Base Color'].default_value=(.20,.004,.007,1);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.06;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.5;bu.inputs['Distance'].default_value=.004;nt.links.new(noise(nt,340,3),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);kutu(-1.12,1.12,-7,-.06,-.01,.012,m,.004)
for x in(-1.07,1.07):kutu(x-.007,x+.007,-7,-.06,.010,.0135,pr,0)
# --- pirinç direkler, kadife ip
kd=simple('kadife',(.30,.006,.012),.8,0,Sheen_Weight=.15)
def cev(x,y,prof,m,k=56):
    t=np.linspace(0,2*np.pi,k,endpoint=False);gen('cv',np.concatenate([np.c_[x+r*np.cos(t),y+r*np.sin(t),np.full(k,z)] for r,z in prof]),[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(prof)-1) for i in range(k)],m)
dr=[]
for s in(-1,1):
    for y in(-.42,-1.37):
        x=s*1.40;cev(x,y,[(.001,.012),(.150,.012),(.152,.020),(.145,.034),(.06,.048),(.030,.062),(.021,.075),(.021,.86),(.032,.868),(.032,.905),(.021,.915),(.021,.93),(.036,.945),(.045,.970),(.045,.990),(.036,1.012),(.018,1.026),(.001,1.028)],pr)
    P=[(s*1.40,-.42-.95*u,.885-.27*(1-(2*u-1)**2)) for u in np.linspace(.035,.965,40)];tel(P,.021,kd)
    for q in(P[0],P[1]),(P[-1],P[-2]):tel([q[0],tuple(np.array(q[0])+(np.array(q[1])-np.array(q[0]))*1.6)],.0245,pr)
# ışık
dunya((.10,.14,.30),.16);alan((0,-.85,2.55),(0,-.7,0),3.4,1.1,34,(1,.62,.30));alan((-4.5,-5,3),(-.5,-.8,.8),1,1,60,(.35,.5,1)).visible_glossy=False;alan((4.5,-4,2.6),(.6,-.6,.9),.8,.8,36,(1,.25,.3)).visible_glossy=False
cek((-.50,-6.0,.95),(.0,-.3,1.68),40.5,float(os.environ.get('EX','.1')),7,5.3)
D=oku();S=np.zeros(D.shape[:2]+(1,),'f4')
B=D.copy();k=W0/2880;hi=np.clip(B-.82,0,1)*2;G=cv2.GaussianBlur(hi,(0,0),14*k)*.35+cv2.GaussianBlur(hi,(0,0),70*k)*.30;D=1-(1-D)*(1-np.clip(G,0,1))
for ks,im in EK:D,_=yapistir(D,ks,im,OUT)
yaz(D)
