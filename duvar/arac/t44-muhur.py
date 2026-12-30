from masa import *
from scipy.ndimage import map_coordinates
random.seed(444);R=random.Random(44)
duvar('white_bricks',1.2,(.2,.3),.5,.75,.5,kab=.05) if 0 else duvar('oak_veneer_01',1.0,(.2,.3),.75,.72,.5,kab=.05)
PW=.330;PH=PW*2150/3000;e=kagit('k44',-.050,.188,PW,PH,1.4,.0010,(.0,.006,.0,.0),.0005)
Y0=np.array(Image.open('tex/k44y.png').resize((700,700),Image.LANCZOS)).astype('f4')/255;ST=np.pad(Y0,150);ST=cv2.GaussianBlur(ST,(0,0),4)
def mum(n,c,met=0,r=.30):
    m,nt,b=mat(n);nn=noisen(nt,120,5);nt.links.new(mixc(nt,nn,tuple(x*.80 for x in c),tuple(min(1,x*1.10) for x in c)),b.inputs['Base Color']);b.inputs['Metallic'].default_value=met;b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=.35;b.inputs['Coat Roughness'].default_value=.18
    if not met:b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Radius'].default_value=(.004,.002,.001)
    bumps(nt,b,[(noisen(nt,55,3),.25,.0010)]);return m
GU=mum('gumus',(.62,.62,.63),.85,.30);BO=mum('bordo',(.26,.012,.022));SI=mum('siyahm',(.012,.012,.013));KR=mum('kremm',(.72,.64,.50));LA=mum('laci',(.018,.030,.105));KI=mum('kirm',(.48,.018,.022))
def muhur(x,y,rot,m,rr=.0215,z=0,s=1):
    # damganın taşırdığı kenar, çukur taban ve kabarık yıldız
    q=random.Random(s*7+3);n,k=480,190;ph=[(q.uniform(.012,.050)/(1+.25*j),q.uniform(0,6.28),j) for j in range(2,9)];V=[(0,0,0)];F=[]
    th=np.linspace(0,2*np.pi,n,endpoint=False);Ro=rr*1.27*(1+sum(a*np.sin(j*th+p) for a,p,j in ph));t=np.linspace(0,1,k+1)[1:]
    rad=np.outer(t,Ro);X=rad*np.cos(th);Y=rad*np.sin(th);d=rad/rr
    px=(X/(rr*.66)/2+.5)*699+150;py=(.5-Y/(rr*.66)/2)*699+150;st=map_coordinates(ST,[py,px],order=1,mode='constant');st=np.where(d<.95,st,0);st=np.clip((st-.25)/.5,0,1)
    taban=.0016+.0017*st+.0006*np.clip(1-np.abs(d-.90)/.022,0,1)**.5
    u=np.clip((rad-rr)/(Ro-rr),0,1);du=.0016+.0026*np.sin(np.pi*np.clip(u*.80+.16,0,1))**.7*(1+.12*np.sin(3*th+s)+.08*np.sin(5*th));du*=np.sqrt(np.clip(1-u**5,0,1));k_=np.clip((d-.985)/.03,0,1);Z=taban*(1-k_)+du*k_
    V=np.c_[X.ravel(),Y.ravel(),Z.ravel()].tolist()+[(0,0,float(Z[0].mean()))];c=len(V)-1;F=[(c,i,(i+1)%n) for i in range(n)]+[(a*n+i,(a+1)*n+i,(a+1)*n+(i+1)%n,a*n+(i+1)%n) for a in range(k-1) for i in range(n)];o=obj('muh',V,F,m,smooth=True);o.data.materials.append(SI if m is GU else GU);sf=st.ravel()>.80;mi=[int(sf[f[0]] and sf[f[1]] and sf[f[2]] and (len(f)<4 or sf[f[3]])) if f[0]<len(sf) else int(sf[f[1]]) for f in F];o.data.polygons.foreach_set('material_index',mi);yerles([o],x,y,.0004+z,rot)
# --- zarflar
def kagitmat(n,c,r=.75):
    m,nt,b=mat(n);nn=noisen(nt,500,5);nt.links.new(mixc(nt,nn,tuple(x*.82 for x in c),tuple(min(1,x*1.12) for x in c)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;bumps(nt,b,[(nn,.35,.0003)]);return m
def zarf(x,y,rot,w,h,m,ic,z=0,ka=.60):
    bas=set(sc.objects)
    def yap(P,z0,egri,mt,t=.00035):
        # üçgen kanat: ucu hafif kalkık
        (ax,ay),(bx,by),(cx,cy)=P;n=40;V=[];F=[]
        for i in range(n+1):
            for j in range(n+1):
                u=i/n;v=j/n;px=(ax+(bx-ax)*v)*(1-u)+cx*u;py=(ay+(by-ay)*v)*(1-u)+cy*u;V.append((px,py,z0+egri*u**2+.0006*math.sin(math.pi*u)))
        F=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(n) for j in range(n)];o=obj('kan',V,F,mt,smooth=True);q=o.modifiers.new('s','SOLIDIFY');q.thickness=t;q.offset=1
    box(-w/2,w/2,-h/2,h/2,0,.0018,m,.0004)
    yap([(-w/2,h/2-.001),(-w/2,-h/2+.001),(-.004,0)],.0019,.0006,m);yap([(w/2,-h/2+.001),(w/2,h/2-.001),(.004,0)],.0019,.0006,m);yap([(w/2-.001,-h/2),(-w/2+.001,-h/2),(0,h*.08)],.0024,.0006,m);yap([(-w/2+.0005,h/2),(w/2-.0005,h/2),(0,h/2-h*ka)],.0031,.0008,m)
    bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],x,y,.0004+z,rot)
KZ=kagitmat('siyahk',(.022,.021,.022),.68);KF=kagitmat('kraft',(.42,.27,.14));BE=kagitmat('beyazk',(.72,.69,.62))
def Rt(x,y,r,a,b):c,s=math.cos(math.radians(r)),math.sin(math.radians(r));return x+a*c-b*s,y+a*s+b*c
zarf(-.126,-.062,17,.150,.105,BE,None);zarf(-.056,-.146,-5,.236,.162,KZ,None,.0046)
u=Rt(-.056,-.146,-5,0,.162/2-.162*.60+.004);muhur(*u,-5+4,GU,.0290,.0085,3)
u=Rt(-.120,-.085,17,0,.105/2-.105*.6+.002)
# --- dökülmüş mühür denemeleri
for i,(x,y,r,m) in enumerate(((.178,.232,8,KI),(.206,.166,-14,SI),(.166,.108,20,LA),(.214,.092,-6,KR),(.192,.030,12,BO))):muhur(x,y,r,m,.0185,0,i+10)
# --- pirinç damga: yan yatmış, ahşap sap
pr,nt,b=mat('pirinc');cn=noisen(nt,60,5);nt.links.new(mixc(nt,cn,(.60,.40,.16),(.82,.60,.28)),b.inputs['Base Color']);b.inputs['Metallic'].default_value=1;nt.links.new(ramp(nt,cn,.2,.8,.16,.34),b.inputs['Roughness'])
ah,nt,b=mat('sapa');cr=noisen(nt,60,7,1.2,12);nt.links.new(mixc(nt,cr,(.050,.018,.010),(.17,.065,.030)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.25;b.inputs['Coat Weight'].default_value=.6
P1=[(0,.0002),(0,.0166),(.0006,.0175),(.0060,.0175),(.0068,.0166),(.0072,.0120),(.0110,.0085),(.0150,.0072),(.0170,.0088),(.0190,.0088),(.0200,.0074),(.0240,.0074)]
P2=[(.0240,.0074),(.0245,.0098),(.0300,.0112),(.0400,.0104),(.0520,.0088),(.0640,.0100),(.0760,.0132),(.0860,.0142),(.0940,.0126),(.0990,.0080),(.1005,.0002)]
def yum(P,n=90):
    P=np.array(P);from scipy.interpolate import PchipInterpolator as I;x=np.linspace(P[0,0],P[-1,0],n);return list(zip(x,I(P[:,0],P[:,1])(x)))
d1=boru(P1,pr,72);d1.modifiers.new('k','EDGE_SPLIT').split_angle=math.radians(35);d2=boru(yum(P2),ah,72);yerles([d1,d2],.128,-.090,.0180,-58)
# --- balmumu çubukları ve eritme kaşığı
for x,y,r,m in((.182,-.250,64,KI),(.214,-.262,70,GU)):
    o=boru([(0,.0002),(0,.0044),(.0008,.0050),(.072,.0050),(.0735,.0046),(.0755,.0030),(.076,.0002)],m,36);yerles([o],x,y,.0054,r)
bas=set(sc.objects);t=.0008;KR_=[(.0001,.0010),(.010,.0012),(.0155,.0040),(.0180,.0088),(.0186,.0092),(.0188,.0088),(.0163,.0032),(.0105,.0002),(.0001,0)];lathe(KR_[::-1],0,0,0,pr,72);lathe([(.0001,.0),(.0150,.0),(.0164,.0004)],0,0,.0058,KI,64);strand([(-.0180,0,.0086),(-.026,0,.0098),(-.050,0,.0090),(-.075,0,.0070)],.0014,pr);yerles([boru(yum([(0,.0030),(.006,.0046),(.030,.0052),(.052,.0060),(.060,.0040),(.0615,.0002)],50),ah,40)],-.072,0,.0070,180)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],-.182,.018,.0006,-172) if 0 else yerles([o for o in sc.objects if o not in bas],.058,-.278,.0006,8)
area((-.95,.70,.55),(0,0,0),.40,.6,24,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.2,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k44f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
