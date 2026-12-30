from masa import *
import cv2
random.seed(450);R=random.Random(50);rng=np.random.default_rng(50)
duvar('plastered_wall_04',1.4,(.3,.3),.6,.85,.5,kab=.06)
PW=.462;PH=PW*1500/3800;e=kagit('k50',.000,.200,PW,PH,1.0,.0010,(.0,.0,.0,.006),.0005)
BX,BY,RO=-.078,-.092,-2.0
def kag(n,c):
    m,nt,b=mat(n);nn=noisen(nt,500,4);nt.links.new(mixc(nt,nn,tuple(x*.86 for x in c),tuple(min(1,x*1.08) for x in c)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.7;b.inputs['Sheen Weight'].default_value=.08;return m
RK=dict(be=(.80,.78,.75),ka=(.165,.105,.078),gr=(.078,.098,.122),mo=(.150,.062,.190),ye=(.050,.215,.085),si=(.010,.010,.011))
MT={k:kag('kg'+k,c) for k,c in RK.items()}
class Serit:
    def __init__(s,m):s.V=[];s.F=[];s.m=m
    def ekle(s,P,h,z0=0,t=.00026,ilk=0):
        P=np.asarray(P,float);n=len(P);d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-12;N=np.c_[-d[:,1],d[:,0]]*t/2;i0=len(s.V);hh=np.broadcast_to(h,(n,))
        for k in range(n):s.V+=[(P[k,0]-N[k,0],P[k,1]-N[k,1],z0),(P[k,0]-N[k,0],P[k,1]-N[k,1],z0+hh[k]),(P[k,0]+N[k,0],P[k,1]+N[k,1],z0+hh[k]),(P[k,0]+N[k,0],P[k,1]+N[k,1],z0)]
        for k in range(n-1):a=i0+4*k;b=a+4;s.F+=[(a,b,b+1,a+1),(a+1,b+1,b+2,a+2),(a+2,b+2,b+3,a+3)]
        s.F+=[(i0,i0+1,i0+2,i0+3),(i0+4*n-1,i0+4*n-2,i0+4*n-3,i0+4*n-4)]
    def bit(s):o=obj('serit',s.V,s.F,s.m,smooth=False);return o
S={k:Serit(m) for k,m in MT.items()}
Zt=.0022
def rulo(k,x,y,r,h=.0066,z0=Zt,p=None,ecc=None):
    p=p or R.choice((.00085,.00105,.00125,.00150));p=min(p,r*.30);tur=max(2.2,(r-.0005)/p);n=int(tur*34);th=np.linspace(0,tur*6.28318,n);u=np.linspace(0,1,n);rr=.0005+(r-.0005)*u;ec=(R.uniform(0,.50) if r>.0045 else 0) if ecc is None else ecc;a=R.uniform(0,6.28);dx=(1-u)*r*ec*.8
    rr=np.minimum(rr,r-dx) if ec else rr;yn=R.choice((-1,1));P=np.c_[x+dx*math.cos(a)+rr*np.cos(yn*th+a),y+dx*math.sin(a)+rr*np.sin(yn*th+a)];S[k].ekle(P,h*R.uniform(.96,1.03),z0)
# --- yıldız: tişörttekiyle aynı, dışta dikiş, içte çift çizgi
RR=.138;ic=.40
def yildiz(s):return np.array([((RR*s if i%2==0 else RR*s*ic)*math.sin(math.pi*i/5),(RR*s if i%2==0 else RR*s*ic)*math.cos(math.pi*i/5)) for i in range(10)])
def cevre(P,adim=.0008):
    O=[]
    for i in range(len(P)):
        a,b=P[i],P[(i+1)%len(P)];n=max(2,int(np.linalg.norm(b-a)/adim));O+=[a+(b-a)*k/n for k in range(n)]
    O.append(P[0]);return np.array(O)
bas=set(sc.objects)
karton=kag('karton',(.50,.46,.41));box(-.158,.158,-.142,.158,0,.0022,karton,.0004)
for s,h in((1.0,.0074),(.985,.0074)):S['si'].ekle(cevre(yildiz(s)),h,Zt,.00042)
C=cevre(yildiz(.925));d=np.gradient(C,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;s_=np.arange(len(C))*.0008;w=.0017*np.sin(s_/.0014);S['be'].ekle(C+np.c_[-d[:,1],d[:,0]]*w[:,None],.0060,Zt)
for s in(.855,.825):S['si'].ekle(cevre(yildiz(s)),.0074,Zt,.00042)
# daire yerleştirme
G=900;L=.30;px=lambda q:np.int32(np.round((np.asarray(q)*[1,-1]/L+.5)*G));M=np.zeros((G,G),'u1');cv2.fillPoly(M,[px(yildiz(.812))],1);D=cv2.distanceTransform(M,cv2.DIST_L2,5)*L/G;Y,X=np.mgrid[:G,:G];X=(X/G-.5)*L;Y=-(Y/G-.5)*L;say=0;kol=['be','ye','ka','mo','gr']
for it in range(2600):
    mx=D.max()
    if mx<.00125:break
    cap=min(mx,R.choice((.0112,.0092,.0074,.0060)) if it<34 else (R.uniform(.0040,.0066) if it<150 else .0048));ys,xs=np.where(D>=cap*.999)
    if it<34 and len(ys)==0:continue
    q=R.randrange(len(ys)) if len(ys) else 0;x,y=X[ys[q],xs[q]],Y[ys[q],xs[q]];r=min(D[ys[q],xs[q]],cap);D=np.minimum(D,np.hypot(X-x,Y-y)-r)
    a=(math.atan2(x,y)/(2*math.pi)*5+.5)%5;k=kol[int(a)];rad=math.hypot(x,y)
    if rad<.034+R.gauss(0,.006):k=R.choice(kol+['be','be'])
    elif R.random()<.07:k='be'
    rulo(k,x,y,r*.985);say+=1
print('rulo',say)
# --- kol yanındaki minik yıldız gibi: iki küçük yıldız
def mini(cx,cy,rr,rot,k):
    c,s=math.cos(rot),math.sin(rot);Rm=np.array([[c,-s],[s,c]])
    for q,m in((1,'si'),(.62,'si')):S[m].ekle(cevre(yildiz(q*rr/RR)@Rm.T,.0005)+[cx,cy],.0055,Zt,.00036)
    rulo(k,cx,cy,rr*.21,.0055,ecc=0)
mini(.132,.130,.018,.2,'mo');mini(-.134,-.114,.015,-.3,'ye')
for s in S.values():s.bit()
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],BX,BY,.0006,RO)
# --- sağda: açılmış şeritler, tek tek rulolar, kıvırma iğnesi, cımbız
S={k:Serit(m) for k,m in MT.items()}
def yassi(k,x,y,rot,L_,w=.0066,z=.0008,dal=.0006,yan=0):
    n=70;V=[];F=[];ph=R.uniform(0,6)
    for i in range(n+1):
        u=i/n;xx=(u-.5)*L_;yy=yan*(u-.5)**2;zz=dal*(1+math.sin(u*9+ph))*.5+(.006*max(0,u-.93)**2/.0049)
        V+=[(xx,yy-w/2,zz),(xx,yy+w/2,zz)]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)];o=obj('yassi',V,F,MT[k],smooth=False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.00022;yerles([o],x,y,z,rot)
for j,k in enumerate(('ye','ka','gr','mo','be')):
    for i in range(5):yassi(k,.122+j*.0245+R.gauss(0,.0022),.016+R.gauss(0,.003),90+R.gauss(0,2.6),.150,z=.0008+i*.0010,yan=R.uniform(-.012,.012)/.25)
for k,x,y,r in(('mo',.128,-.098,.0125),('ye',.166,-.090,.0100),('be',.204,-.104,.0125),('ka',.150,-.128,.0080),('gr',.186,-.134,.0105),('be',.122,-.140,.0060),('ye',.222,-.140,.0065)):
    rulo(k,x,y,r,.0066,.0010,.0012 if r>.009 else .0009)
    a=R.uniform(0,6.28)
# yarım rulo: ucu açık şerit
th=np.linspace(0,8*6.283,340);u=th/th[-1];rr=.0006+.0098*u;P=np.c_[.150+rr*np.cos(th),-.170+rr*np.sin(th)];t=np.linspace(0,1,90)[1:];Q=np.c_[P[-1,0]+.018*np.sin(t*2.6),P[-1,1]+.075*t];Q=np.c_[P[-1,0]+.060*t**1.4,P[-1,1]-.010*np.sin(t*3.4)-.002*t];S['mo'].ekle(np.r_[P,Q],.0066,.0010)
for s in S.values():
    if s.V:s.bit()
ah,nt,b=mat('isap');cr=noisen(nt,60,7,1.2,12);nt.links.new(mixc(nt,cr,(.36,.20,.09),(.60,.38,.20)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.35;b.inputs['Coat Weight'].default_value=.4
ce=simple('icel',(.72,.72,.74),.2,1);yerles([boru([(0,.0002),(.001,.0044),(.012,.0054),(.050,.0046),(.078,.0038),(.082,.0024),(.0822,.0002)],ah,40),boru([(.080,.0013),(.112,.0010),(.1125,.0002)],ce,20)],.120,-.236,.0062,16)
cimbiz(.020,-.268,4,.0008,.115)
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k50f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
