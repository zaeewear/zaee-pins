from masa import *
from mathutils import Matrix
import cv2
random.seed(430)
src=open('t20-bere.py').read();exec(src[src.index('def yun'):src.index('PA=yun')])
duvar('oak_veneer_01',1.2,(.1,.4),.80,1.0,.5,kab=.08)
PW=.330;PH=PW*3000/2700;e=kagit('k30',-.098,.130,PW,PH,1.7,.0010,(.0,.007,.0,.0),.0005)
def lin(c,k=.92):return tuple((v/255)**2.2*k for v in c)
RN=[(24,33,72),(20,20,21),(150,150,150),(250,168,200),(82,16,30)];RA=[(17,24,54),(17,17,18),(128,128,129),(236,126,172),(70,13,25)]
Yz=np.load('tex/k30y.npy');nc,Lb,St,Cn=cv2.connectedComponentsWithStats(Yz);ys,xs=np.where(Yz);OX,OY=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2;BO=max(np.ptp(xs),np.ptp(ys))
def ipmat(n,c,r=.38):
    m,nt,b=mat(n);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Sheen Weight'].default_value=.25;b.inputs['Specular IOR Level'].default_value=.5;bumps(nt,b,[(noisen(nt,5200,2),.3,.0001)]);return m
BY=ipmat('beyazip',(.66,.66,.645))
def saten(cx,cy,boy,rot,z,d,m,kac=5,yarim=None,h=1.0,sd=1):
    """yıldızı sıra sıra gerçek iplikle doldurur"""
    g=np.random.default_rng(sd);k=boy/BO;ca,sa=math.cos(math.radians(rot)),math.sin(math.radians(rot));SEG=6;V=[];F=[];nv=0;son=None
    for c in range(1,kac+1+(yarim is not None)):
        Y,X=np.where(Lb==c);P=np.c_[X-OX,OY-Y]*k;mu=P.mean(0);w,v=np.linalg.eigh(np.cov(P.T));ax=v[:,1];cen=np.array([0,0]);ax=ax if ax@(mu-cen)>0 else -ax
        th=math.radians(22);ax=np.array([ax[0]*math.cos(th)-ax[1]*math.sin(th),ax[0]*math.sin(th)+ax[1]*math.cos(th)]);pr=np.array([-ax[1],ax[0]]);t=(P-mu)@ax;lo,hi=t.min(),t.max()
        if yarim is not None and c==kac+1:hi=lo+(hi-lo)*yarim
        S=np.arange(lo+d*.4,hi,d*.86);ss=(P-mu)@pr;s0,s1=ss.min()-.001,ss.max()+.001;qs=np.arange(s0,s1,k*.8)
        for j,tt in enumerate(S):
            C=mu[None]+ax[None]*tt+pr[None]*qs[:,None];ix=np.int32(C[:,0]/k+OX+.5);iy=np.int32(OY-C[:,1]/k+.5);on=np.zeros(len(qs),bool);ok=(ix>=0)&(iy>=0)&(ix<Lb.shape[1])&(iy<Lb.shape[0]);on[ok]=Lb[iy[ok],ix[ok]]==c
            dd=np.diff(np.r_[0,on.astype(int),0]);A=np.where(dd==1)[0];B=np.where(dd==-1)[0]-1
            for a,b in zip(A,B):
                qa,qb=qs[a]-d*.25+g.normal(0,d*.10),qs[b]+d*.25+g.normal(0,d*.10);Lm=.0085*max(.6,boy/.15)
                kes_=[qa]
                if qb-qa>Lm*1.35:
                    of=(j%4)/4*Lm;p=qa+Lm*.45+of*.55
                    while p<qb-Lm*.35:kes_.append(p);p+=Lm
                kes_.append(qb)
                for u0,u1 in zip(kes_[:-1],kes_[1:]):
                    n=7;u=np.linspace(0,1,n);q=u0+(u1-u0)*u;hh=np.clip(np.minimum(u,1-u)*(u1-u0)/(d*1.6),0,1)**.6*d*1.15*h;tj=tt+g.normal(0,d*.05)+(u-.5)*g.normal(0,d*.22)
                    pt=mu[None]+ax[None]*tj[:,None]+pr[None]*q[:,None];zz=z-d*.10+hh+g.uniform(0,d*.12);aa=np.arange(SEG)*2*math.pi/SEG;rr=d*.50
                    Q=np.stack([pt[:,None,0]+ax[0]*rr*np.cos(aa)[None],pt[:,None,1]+ax[1]*rr*np.cos(aa)[None],zz[:,None]+rr*.85*np.sin(aa)[None]],2).reshape(-1,3);V.append(Q);i0=np.arange(n-1)[:,None]*SEG;j0=np.arange(SEG)[None];F.append(np.stack([i0+j0,i0+(j0+1)%SEG,i0+SEG+(j0+1)%SEG,i0+SEG+j0],2).reshape(-1,4)+nv);nv+=len(Q);son=pt[-1]
    V=np.concatenate(V);F=np.concatenate(F);x_=V[:,0]*ca-V[:,1]*sa+cx;y_=V[:,0]*sa+V[:,1]*ca+cy;V=np.c_[x_,y_,V[:,2]]
    me=bpy.data.meshes.new('sat');me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype('f4').ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.astype('i4').ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4'));me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.update(calc_edges=True);me.materials.append(m);sc.collection.objects.link(bpy.data.objects.new('sat',me))
    return (son[0]*ca-son[1]*sa+cx,son[0]*sa+son[1]*ca+cy)
def kumasm(n,c,sc_=2100,g=.6):
    m,nt,b=mat(n);b.inputs['Roughness'].default_value=.9;b.inputs['Sheen Weight'].default_value=.12;N=nt.nodes;co=N.new('ShaderNodeTexCoord');wv=[]
    for d_ in('X','Y'):w=N.new('ShaderNodeTexWave');w.bands_direction=d_;w.inputs['Scale'].default_value=sc_/6.28;w.inputs['Distortion'].default_value=.6;nt.links.new(co.outputs['Object'],w.inputs['Vector']);wv.append(w.outputs['Fac'])
    nt.links.new(mixc(nt,noisen(nt,900,4),tuple(v*.80 for v in c),tuple(min(1,v*1.18) for v in c)),b.inputs['Base Color']);bumps(nt,b,[(wv[0],.35*g,.00025),(wv[1],.35*g,.00025),(noisen(nt,1500,3),.3,.0002)]);return m
# --- kasnak
KX,KY,KR_=.118,-.158,.112;kd=(.52,.30,.13)
def ahsap(n,a,b_):
    m,nt,b=mat(n);co=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(30,30,260);t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1;t.inputs['Detail'].default_value=6;nt.links.new(co.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],t.inputs[0]);nt.links.new(mixc(nt,ramp(nt,t.outputs[0],.3,.7,0,1),a,b_),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42;b.inputs['Coat Weight'].default_value=.2;bumps(nt,b,[(t.outputs[0],.2,.0002)]);return m
kas=ahsap('kasnak',(.46,.24,.10),(.66,.40,.20));bor=kumasm('bordo',lin(RN[4]),1500,.9)
ZK=.0120
def halka(r0,r1,z0,z1,m):
    b=.0008;P=[(r0,z0+b),(r0+b,z0),(r1-b,z0),(r1,z0+b),(r1,z1-b),(r1-b,z1),(r0+b,z1),(r0,z1-b),(r0,z0+b)];S=256;V=[(KX+r*math.cos(2*math.pi*k/S),KY+r*math.sin(2*math.pi*k/S),z) for r,z in P for k in range(S)];obj('hal',V,[(i*S+k,i*S+(k+1)%S,(i+1)*S+(k+1)%S,(i+1)*S+k) for i in range(len(P)-1) for k in range(S)],m,smooth=True).modifiers.new('e','EDGE_SPLIT').split_angle=math.radians(50)
halka(KR_+.0012,KR_+.0076,.0004,.0150,kas);halka(KR_-.0070,KR_-.0004,.0004,.0112,kas)
# gergin kumaş + kasnağın dışına taşan pay
n1=40;S=360;V=[];rg=np.random.default_rng(4);dal=[(rg.uniform(.6,1.4),rg.integers(5,19),rg.uniform(0,6.3)) for _ in range(6)]
RS=[KR_*i/n1 for i in range(n1+1)]+[KR_+.0010,KR_+.0011]
for i,r in enumerate(RS):
    for k in range(S):a=2*math.pi*k/S;V.append((KX+r*math.cos(a),KY+r*math.sin(a),(ZK if r<=KR_-.0003 else ZK+.0010)+.00015*math.sin(a*3)*(r/KR_)))
obj('kum',V,[(i*S+k,i*S+(k+1)%S,(i+1)*S+(k+1)%S,(i+1)*S+k) for i in range(len(RS)-1) for k in range(S)],bor,smooth=True)
RD=[(KR_+.0060,.0148),(KR_+.0080,.0152),(KR_+.0105,.0120),(KR_+.0150,.0060),(KR_+.022,.0034),(KR_+.030,.0026)]
V=[]
for i,(r,z_) in enumerate(RD):
    for k in range(S):
        a=2*math.pi*k/S;q=sum(A_*math.sin(f*a+p) for A_,f,p in dal)/4;u=i/(len(RD)-1);kare=1+((1/(abs(math.cos(a+.08))**5+abs(math.sin(a+.08))**5)**.2)-1)*u*.95;V.append((KX+(r*kare+.0011*u*q)*math.cos(a),KY+(r*kare+.0011*u*q)*math.sin(a),z_+max(-.0004,.0030*u*(.4+q)*(1-.3*u)) if i>1 else z_))
obj('pay',V,[(i*S+k,i*S+(k+1)%S,(i+1)*S+(k+1)%S,(i+1)*S+k) for i in range(len(RD)-1) for k in range(S)],bor,smooth=True).modifiers.new('s','SUBSURF').render_levels=1
halka(KR_+.0011,KR_+.0077,.0130,.0166,kas)
# kasnak vidası
prc=simple('pirinc',(.72,.50,.20),.28,1);bas=set(sc.objects)
box(-.0065,-.0015,-.0045,.0045,.004,.0158,prc,.0006);box(.0015,.0065,-.0045,.0045,.004,.0158,prc,.0006);o=boru([(-.013,.0002),(-.0129,.0018),(.0150,.0018),(.0152,.0040),(.0158,.0046),(.0215,.0046),(.0220,.0040),(.0221,.0002)],prc,32);o.matrix_world=Matrix.Translation((0,.0008,.0105))@o.matrix_world
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],KX+(KR_+.011)*math.cos(math.radians(62)),KY+(KR_+.011)*math.sin(math.radians(62)),.0075,62-90)
# nakış
SB=.158;OXK,OYK=KX-.004,KY+.002;uc=saten(OXK,OYK,SB,0,ZK+.0001,.00062,BY,kac=3,yarim=.55,sd=2)
# tebeşir çizgisi: tüm yıldızın dış hattı
tb,nt,b=mat('tebc');b.inputs['Base Color'].default_value=(.72,.72,.70,1);b.inputs['Roughness'].default_value=.95
for c in(4,5):
    cs,_=cv2.findContours(np.uint8(Lb==c),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);q=cs[0][:,0].astype('f8');k=SB/BO;q=np.r_[q,q[:1]];P=np.c_[(q[:,0]-OX)*k+OXK,(OY-q[:,1])*k+OYK,np.full(len(q),ZK+.00005)];P[:,:2]=np.c_[np.convolve(np.pad(P[:,0],4,'wrap'),np.ones(9)/9,'valid'),np.convolve(np.pad(P[:,1],4,'wrap'),np.ones(9)/9,'valid')]
    st=26
    for i in range(0,len(P)-4,st):ipt(P[i:i+int(st*.72)],.00034,tb)
# iğne + ipi
def egri(C,n=200):
    C=np.array(C,'f8');Q=[]
    for w in np.linspace(0,len(C)-1,n):
        i=int(min(w,len(C)-1.0001));f=w-i;p=[C[max(0,min(len(C)-1,i+k))] for k in(-1,0,1,2)];Q.append(.5*(2*p[1]+(p[2]-p[0])*f+(2*p[0]-5*p[1]+4*p[2]-p[3])*f*f+(3*p[1]-p[0]-3*p[2]+p[3])*f**3))
    return Q
cel=simple('celik',(.70,.71,.73),.16,1);bas=set(sc.objects)
boru([(0,.00004),(.004,.00035),(.014,.00055),(.040,.00060),(.046,.00072),(.0495,.00055),(.050,.0001)],cel,24)
IX,IY,IR=uc[0]+.020,uc[1]-.024,-14;yerles([o for o in sc.objects if o not in bas],IX,IY,ZK+.0012,IR)
ca,sa=math.cos(math.radians(IR)),math.sin(math.radians(IR));ex,ey=IX+.047*ca,IY+.047*sa
buk(egri([(uc[0],uc[1],ZK+.0004),(uc[0]+.008,uc[1]-.002,ZK+.0022),(uc[0]+.030,uc[1]-.009,ZK+.0007),(uc[0]+.058,uc[1]-.004,ZK+.0007),(ex+.013,ey+.017,ZK+.0007),(ex+.010,ey+.002,ZK+.0010),(ex,ey,ZK+.0016),(ex-.012,ey-.006,ZK+.0007),(ex-.030,ey-.008,ZK+.0007),(ex-.040,ey-.013,ZK+.0007)]),.00040,BY)
# --- armalar
def arma(x,y,ci,rot,r=.0325,z=0):
    c=lin(RA[ci]);km=kumasm('ar%d'%ci,c,2600,.7);ip=ipmat('ai%d'%ci,tuple(min(1,v*1.25+.004) for v in c),.42);T=.0024
    lathe([(0,T),(r*.5,T),(r-.001,T),(r,T-.0006),(r,0)],x,y,.0004+z,km,120);n=190
    for k in range(n):
        a=2*math.pi*k/n;P=[]
        for u in np.linspace(0,1,7):
            f=math.pi*(1.06*u);aa=a+.034*u;rr=r-.0004+.0016-.0026*math.cos(math.pi-f)*-1 if 0 else r-.0008+.0026*-math.cos(f);P.append((x+rr*math.cos(aa),y+rr*math.sin(aa),z+.0016+.0019*math.sin(f)))
        ipt(np.array(P),.00056,ip)
    lathe([(r-.0030,.0004),(r-.0024,.0028),(r-.0008,.0036),(r+.0010,.0028),(r+.0016,.0006)],x,y,z,ip,120)
    saten(x,y,r*1.46,rot,z+T+.0005,.00040,BY,sd=ci+5)
arma(-.226,-.150,0,8);arma(-.142,-.142,1,-6);arma(-.190,-.224,3,14);arma(-.104,-.216,2,-10);arma(-.150,-.292,4,4)
makara(.118,.262,lin((24,33,72)));makara(.176,.276,lin(RN[3]));makara(.234,.258,lin(RN[4]));makara(.140,.206,(.80,.80,.78));makara(.204,.212,lin(RN[2]));makas(.176,.108,-168,z=.0006,L=.095)
area((-.95,.70,.50),(0,0,0),.40,.6,23,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.5,(1,.97,.93),False);isik('photo_studio_loft_hall',.45,1.0)
cek2(e,'k30f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
