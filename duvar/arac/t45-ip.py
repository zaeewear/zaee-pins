from masa import *
import pickle
random.seed(445);R=random.Random(45)
duvar('concrete_floor_worn_001',1.4,(.3,.2),.6,.85,.5,kab=.06)
PW=.392;PH=PW*1960/3300;e=kagit('k45',-.010,.186,PW,PH,-1.3,.0010,(.0,.007,.0,.0),.0005)
BX,BY,RO,S_=-.052,-.140,1.8,.322;T=.016
bas=set(sc.objects)
ta,nt,b=mat('levha');cr=noisen(nt,16,7,1.2,16);nt.links.new(mixc(nt,cr,(.010,.009,.010),(.034,.029,.029)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55;bumps(nt,b,[(cr,.45,.0006)])
box(-.166,.166,-.163,.163,0,T,ta,.0022)
cl=simple('civi',(.78,.78,.80),.22,1);pr=simple('pirc',(.78,.58,.28),.24,1)
def civi_mesh(n,m,r=.00062,h=.0125,rh=.00145):
    k=16;V=[];pf=[(r,0),(r,h-.0009),(rh,h-.0007),(rh*1.02,h-.0002),(rh*.8,h+.0002),(.00001,h+.0003)]
    for rr,z in pf:V+=[(rr*math.cos(6.2832*i/k),rr*math.sin(6.2832*i/k),z) for i in range(k)]
    F=[(a*k+i,a*k+(i+1)%k,(a+1)*k+(i+1)%k,(a+1)*k+i) for a in range(len(pf)-1) for i in range(k)];me=bpy.data.meshes.new(n);me.from_pydata(V,[],F);me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(F));me.update();return me
CM=civi_mesh('civi',cl)
def civi(x,y,z=T):
    o=bpy.data.objects.new('c',CM);o.location=(x,y,z);o.rotation_euler=(R.gauss(0,.03),R.gauss(0,.03),R.uniform(0,6));sc.collection.objects.link(o)
class Ip:
    # tek örgüde yüzlerce gergin iplik
    def __init__(s,m):s.V=[];s.F=[];s.m=m
    def hat(s,a,b,r=.00021):
        a=np.array(a,float);b=np.array(b,float);d=b-a;L=np.linalg.norm(d)
        if L<1e-5:return
        d/=L;u=np.cross(d,(0,0,1));u/=np.linalg.norm(u)+1e-9;v=np.cross(d,u);i0=len(s.V);k=6
        for p in(a-d*.0003,b+d*.0003):s.V+=[tuple(p+r*(math.cos(6.2832*i/k)*u+math.sin(6.2832*i/k)*v)) for i in range(k)]
        s.F+=[(i0+i,i0+(i+1)%k,i0+k+(i+1)%k,i0+k+i) for i in range(k)]
    def bit(s):
        o=obj('ip',s.V,s.F,s.m,smooth=True);return o
def ipmat(n,c):
    m,nt,b=mat(n);nn=noisen(nt,1800,3);nt.links.new(mixc(nt,nn,tuple(x*.75 for x in c),tuple(min(1,x*1.1) for x in c)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;b.inputs['Sheen Weight'].default_value=.3;return m
BZ=ipmat('beyazip',(.82,.80,.76));PE=ipmat('pembeip',(.78,.14,.30));BO=ipmat('bordoip',(.22,.010,.018));LA=ipmat('laciip',(.022,.035,.12))
P=pickle.load(open('tex/k45.pkl','rb'));G=2400
def ornek(p,ad):
    # kenar boyunca çivi yerleri: köşeler + eşit aralık
    o=[]
    for i in range(len(p)):
        a,b=p[i],p[(i+1)%len(p)];L=np.linalg.norm(b-a);n=max(1,int(round(L/ad)))
        for k in range(n):o.append(a+(b-a)*k/n)
    t=[]
    for q in o:
        if not t or min(np.linalg.norm(q-w) for w in t)>.0024:t.append(q)
    return np.array(t)
I1,I2=Ip(BZ),Ip(PE)
for no,d in enumerate(sorted(P,key=lambda d:-len(d['p']))):
    p=d['p']*S_;p=p+np.array([0,.0]);al_=abs(np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]))/2;harf=p[:,1].mean()<-.118;kucuk=al_<.0006 and not harf
    N_=ornek(p,.0042 if harf else .0062);[civi(*q) for q in N_]
    m=np.zeros((G,G),'u1');t=lambda q:np.int32(np.round((np.asarray(q)/.36+.5)*G));cv2.fillPoly(m,[t(p)],1);m=cv2.dilate(m,np.ones((9,9),'u1'));I=I2 if kucuk else I1;n=len(N_)
    for tur in range(3):
        for i in range(n):I.hat((*N_[i],T+.0048+.0006*tur),(*N_[(i+1)%n],T+.0048+.0006*tur))
    C=[(i,j) for i in range(n) for j in range(i+2,n) if not(i==0 and j==n-1)];R.shuffle(C);say=0;hed=int(n*(2.6 if harf else 4.6));der=[0]*n
    for i,j in C:
        if say>=hed:break
        if der[i]>13 or der[j]>13:continue
        a,b_=t(N_[i]),t(N_[j]);k=max(8,int(np.hypot(*(a-b_))/4));xs=np.linspace(a,b_,k).astype(int)
        if m[xs[:,1],xs[:,0]].mean()<.985 or np.hypot(*(a-b_))<G*.010:continue
        z1,z2=T+R.uniform(.0052,.0100),T+R.uniform(.0052,.0100);I.hat((*N_[i],z1),(*N_[j],z2));der[i]+=1;der[j]+=1;say+=1
I1.bit();I2.bit()
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],BX,BY,.0004,RO)
# --- sağ taraf: makaralar, sarkan ip, çiviler, çekiç
for x,y,c,rr in((.178,.012,(.80,.78,.73),0),(.214,-.034,(.70,.10,.24),0),(.170,-.060,(.20,.009,.016),0)):makara(x,y,c,rr)
c,s=math.cos(math.radians(RO)),math.sin(math.radians(RO))
strand([(.166,.004,.030),(.150,-.010,.012),(.136,-.030,.018),(.122,-.050,.0195),(.112,-.066,.0192)],.00024,BZ)
YM=civi_mesh('yatik',cl,.0007,.0170,.0016)
for i in range(34):
    o=bpy.data.objects.new('yc',YM);x,y=R.gauss(.192,.017),R.gauss(-.130,.014);o.location=(x,y,.0004+.0012+(.0010 if i%3==0 else 0));o.rotation_euler=(0,math.radians(92),R.uniform(0,6.28));sc.collection.objects.link(o)
bas=set(sc.objects);ah,nt,b=mat('csap');cr=noisen(nt,70,7,1.2,12);nt.links.new(mixc(nt,cr,(.38,.22,.10),(.62,.41,.22)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.4
from scipy.interpolate import PchipInterpolator as PI
q=np.array([(0,.0060),(.02,.0056),(.06,.0048),(.10,.0062),(.135,.0074),(.150,.0066),(.154,.0002)]);xs=np.linspace(0,.154,80);boru(list(zip(xs,PI(q[:,0],q[:,1])(xs))),ah,48)
ba=simple('cbas',(.16,.16,.17),.30,1);h1=boru([(-.034,.0002),(-.034,.0082),(-.0330,.0090),(-.024,.0090),(-.021,.0070),(-.012,.0066),(-.010,.0090),(.010,.0090),(.012,.0066),(.020,.0060),(.038,.0022),(.0395,.0006),(.0396,.0001)],ba,56);h1.modifiers.new('k','EDGE_SPLIT').split_angle=math.radians(35);h1.matrix_world=__import__('mathutils').Matrix.Rotation(math.radians(90),4,'Z')
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],.158,-.196,.0094,-68)
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k45f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
