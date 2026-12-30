from masa import *
from mathutils import Matrix
random.seed(447);R=random.Random(47)
duvar('rough_linen',.9,(.3,.1),.25,.95,.7,kab=.05)
PW=.440;PH=PW*1950/3700;e=kagit('k47',.000,.186,PW,PH,-1.2,.0010,(.0,.006,.0,.0),.0005)
S=np.load('tex/k47.npy');NY,NX=S.shape;DX,DY=.00238,.00252;BX,BY,RO=-.072,-.128,1.6
# --- boncuk: ortası delik cam silindir
def bmesh_(n,m,r=.00124,h=.00205):
    k=20;pf=[(.00045,-h/2),(r*.72,-h/2),(r*.93,-h*.40),(r,-h*.22),(r,h*.22),(r*.93,h*.40),(r*.72,h/2),(.00045,h/2)];V=[];F=[]
    for rr,x in pf:V+=[(x,rr*math.cos(6.28318*i/k),rr*math.sin(6.28318*i/k)) for i in range(k)]
    p=len(pf);F=[(a*k+i,((a+1)%p)*k+i,((a+1)%p)*k+(i+1)%k,a*k+(i+1)%k) for a in range(p) for i in range(k)];me=bpy.data.meshes.new(n);me.from_pydata(V,[],F);me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(F));me.update();return me
def cam(n,c,r=.10,met=0):return simple(n,c,r,met,Coat_Weight=.6,Coat_Roughness=.05)
SI=[bmesh_('s%d'%i,cam('s%d'%i,c,r)) for i,(c,r) in enumerate((((.010,.010,.011),.10),((.014,.014,.016),.16),((.007,.007,.008),.07)))]
BE=[bmesh_('b%d'%i,cam('b%d'%i,c,r)) for i,(c,r) in enumerate((((.80,.79,.77),.12),((.74,.73,.71),.18),((.86,.85,.83),.10)))]
KR=[bmesh_('k%d'%i,cam('k%d'%i,c,r)) for i,(c,r) in enumerate((((.120,.003,.020),.10),((.150,.004,.025),.14),((.095,.002,.016),.08)))]
def bon(ms,x,y,z,rot=(0,0,0),s=1):
    o=bpy.data.objects.new('b',R.choice(ms));o.location=(x,y,z);o.rotation_euler=rot;o.scale=(s,s*R.uniform(.97,1.03),s*R.uniform(.97,1.03));sc.collection.objects.link(o)
bas=set(sc.objects)
Wd,Hd=NX*DX,NY*DY;y0=-.122;ZB=.0135;ip=simple('cozgu',(.74,.72,.67),.6)
wob=lambda i,j:(.00022*math.sin(j*.31+i*.05),.00020*math.sin(i*.17+1.3*math.sin(j*.21)))
X=lambda i:(i-(NX-1)/2)*DX;Yy=lambda j:y0+.010+(j+.5)*DY
for j in range(NY):
    for i in range(NX):
        a,b=wob(i,j);bon(BE if S[NY-1-j,i] else SI,X(i)+a+R.gauss(0,.00004),Yy(j)+b+R.gauss(0,.00005),ZB+R.gauss(0,.00005),(R.uniform(0,6),R.gauss(0,.02),R.gauss(0,.025)))
# üst üste iki yeni sıra: biri yarım, iğnesi ipte
yt=Yy(NY+.15)
for i in range(38):bon(SI,X(i)+R.gauss(0,.00005),yt+.0004*math.sin(i*.4),ZB+.0002,(R.uniform(0,6),R.gauss(0,.03),R.gauss(0,.04)))
# çözgü ipleri
HF=.128
for i in range(NX+1):
    x=X(i-.5);strand([(x*1.02,-HF-.004,ZB+.0030),(x,-HF+.012,ZB+.0006),(x,Yy(0),ZB),(x,Yy(NY),ZB),(x*1.0,HF-.010,ZB+.0006),(x*1.02,HF+.004,ZB+.0030)],.00016,ip)
xb=X(37);strand([(xb-.004,yt,ZB+.0004),(xb+.012,yt+.0008,ZB+.0025),(xb+.030,yt+.0040,ZB+.0040),(xb+.050,yt+.0035,ZB+.0045)],.00016,ip)
ig=boru([(0,.00012),(.002,.00030),(.044,.00028),(.050,.00004)],simple('igne',(.80,.80,.82),.16,1),14);ig.matrix_world=Matrix.Translation((xb+.049,yt+.0035,ZB+.0045))@Matrix.Rotation(math.radians(-5),4,'Z')
# tezgâh
ah,nt,b=mat('kayin');cr=noisen(nt,26,7,1.2,16);nt.links.new(mixc(nt,cr,(.33,.18,.080),(.55,.35,.18)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.38;b.inputs['Coat Weight'].default_value=.25;bumps(nt,b,[(cr,.25,.0004)])
for s in(-1,1):
    box(s*.1235-.0075,s*.1235+.0075,-HF-.018,HF+.018,0,.013,ah,.0018)
    box(-.131,.131,min(s*HF,s*(HF+.012)),max(s*HF,s*(HF+.012)),.0130,.0162,ah,.0010)
vi=simple('vida',(.76,.56,.26),.25,1)
for sx in(-1,1):
    for sy in(-1,1):
        x,y=sx*.1235,sy*(HF+.006);lathe([(.0001,.0021),(.0022,.0019),(.0034,.0010),(.0036,0)],x,y,.0162,vi,40)
# taraklı yay: ipleri aralayan
ce=simple('yay',(.72,.72,.73),.22,1)
for s in(-1,1):
    yy=s*(HF+.0035);N=(NX+1)*10;P=[(-.109+.218*i/N,yy+.0014*math.cos(6.28318*i/10),.0170+.0014*math.sin(6.28318*i/10)) for i in range(N+1)];strand(P,.00026,ce)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],BX,BY,.0008,RO)
# --- sağ taraf: kâselerde boncuk, saçılanlar, ip
def dolu(x,y,r,ms,n):
    kase(x,y,.0008,r,.0125,(.78,.77,.74));ri=r-.0026
    for q in range(n):
        a=R.uniform(0,6.283);u=math.sqrt(R.random());rr=u*ri;h=.0085+.0050*(1-u**2);bon(ms,x+rr*math.cos(a),y+rr*math.sin(a),.0008+h-R.uniform(0,.0024),(R.uniform(0,3),R.uniform(0,3),R.uniform(0,3)))
dolu(.128,.018,.030,SI,1500);dolu(.196,-.012,.030,BE,1500);dolu(.136,-.060,.030,KR,1500)
for q in range(64):
    c,m=R.choice((((.128,.018),SI),((.196,-.012),BE),((.136,-.060),KR)));a=R.uniform(0,6.283);r=.034+abs(R.gauss(0,.013));x,y=c[0]+r*math.cos(a),c[1]+r*math.sin(a)
    if any((x-p)**2+(y-w)**2<.033**2 for p,w in((.128,.018),(.196,-.012),(.136,-.060))) or x<.078 or x>.24 or y>.052:continue
    bon(m,x,y,.0008+.00126,(0,0,R.uniform(0,6))) if R.random()<.6 else bon(m,x,y,.0008+.00105,(0,math.pi/2,0))
# bordo minik yıldız denemesi: küçük dokuma parça
import cv2
s2=(cv2.resize(S[7:-6,9:-9].astype('f4'),(27,26),interpolation=cv2.INTER_AREA)>.5);n2y,n2x=s2.shape;bas=set(sc.objects)
s2=np.pad(s2,3);n2y,n2x=s2.shape
for j in range(n2y):
    for i in range(n2x):a,b=wob(i,j);bon(KR if s2[n2y-1-j,i] else SI,(i-n2x/2)*DX+a,(j-n2y/2)*DY+b,.0013+.0006*math.sin(j*.22+1)**2,(R.uniform(0,6),0,R.gauss(0,.03)))
for i in range(0,n2x+1):
    x=(i-.5-n2x/2)*DX
    for s in(-1,1):yb=s*n2y/2*DY;q=R.gauss(0,.0016);strand([(x,yb*.97,.0012),(x+q*.5,yb+s*.006,.0008),(x+q,yb+s*R.uniform(.010,.014),.0004)],.00016,ip)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],.166,-.190,.0008,-9)
makara(.226,-.090,(.80,.78,.73),0)
area((-.95,.70,.55),(0,0,0),.40,.6,24,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.2,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k47f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
