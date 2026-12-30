from masa import *
random.seed(303)
duvar('rough_linen',.9,(.2,.2),.70,.80,.3,kab=.10)
gm=simple('nikel',(.80,.79,.77),.22,1);al_=simple('altin',(.83,.60,.27),.24,1);kk=simple('koyu',(.16,.16,.17),.28,1)
def serit(col):
    m,nt,b=mat('serit%f'%(col[0]+col[1]*3+col[2]*7));b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=.85;b.inputs['Specular IOR Level'].default_value=.2;b.inputs['Sheen Weight'].default_value=.3
    t=nt.nodes.new('ShaderNodeTexWave');t.inputs['Scale'].default_value=420;t.bands_direction='DIAGONAL';co=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(co.outputs['Object'],t.inputs['Vector']);bumps(nt,b,[(t.outputs[0],.35,.0003),(noisen(nt,900,2),.2,.0002)]);return m
def kutu(v,f,c,ux,uy,uz,a,b,h):
    k=len(v)
    for z_ in(-1,1):
        for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)):v.append(tuple(c+ux*(sx*a*(1 if z_<0 else .82))+uy*(sy*b*(1 if z_<0 else .72))+uz*(z_*h)))
    f+=[(k,k+3,k+2,k+1),(k+4,k+5,k+6,k+7)]+[(k+i,k+(i+1)%4,k+4+(i+1)%4,k+4+i) for i in range(4)]
def fermuar(P,col,met,z=.0010,acik=.0,ay=.035,uz=True):
    # P: orta çizgi noktaları; acik: üstten ne kadarı açık (0-1); iki şerit, dişler, sürgü
    pts=[Vector((*p,0)) for p in P];C=[]
    n=len(pts)-1
    for i in range(n):
        p0,p1,p2,p3=pts[max(0,i-1)],pts[i],pts[i+1],pts[min(n,i+2)]
        for k in range(60):t=k/60;C.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    C.append(pts[-1]);S=[0]
    for a,b in zip(C,C[1:]):S.append(S[-1]+(b-a).length)
    L=S[-1]
    def at(s):
        s=min(max(s,0),L);i=min(len(S)-2,max(0,__import__('bisect').bisect(S,s)-1));t=(s-S[i])/max(S[i+1]-S[i],1e-9);T=(C[i+1]-C[i]).normalized();return C[i].lerp(C[i+1],t),T
    lim=acik*L;tw=.0125;m=serit(col);up=Vector((0,0,1));v=[];f=[];V=[];F=[]
    for s_ in(-1,1):
        def yer(s):
            c,T=at(s);N=Vector((-T.y,T.x,0));d=0 if s>lim else ay*(1-s/lim)**1.35;return c+N*s_*d,T,N*s_,d
        k0=len(v);ns=int(L/.0016);nw=8
        for i in range(ns+1):
            c,T,N,d=yer(L*i/ns)
            for j in range(nw+1):
                o=.0008+tw*j/nw;q=.0007*noise.noise(Vector((i*.05,j*.2,s_*3+z*999)))+.0006*math.sin(i*.09+s_)*(j/nw);p=c+N*o;v.append((p.x,p.y,z+.0004+max(0,q)))
        for i in range(ns):
            for j in range(nw):a=k0+i*(nw+1)+j;f.append((a,a+1,a+nw+2,a+nw+1))
        # kabarık şerit kenarı ve dişler
        pi=.00235;nt_=int(L/pi)
        for i in range(2,nt_-2):
            s=(i+(.5 if s_>0 else 0))*pi;c,T,N,d=yer(s)
            if abs(s-lim)<.004 and acik>0:continue
            kutu(V,F,c+N*(.0004 if d==0 else .0010)+up*(z+.0012),N,T,up,.0021,.00072,.0009)
    o=obj('serit',v,f,m);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.0005;o2=obj('dis',V,F,met,smooth=False);q=o2.modifiers.new('b','BEVEL');q.width=.00018;q.segments=2
    # sürgü
    c,T=at(max(lim,.012));ang=math.degrees(math.atan2(T.y,T.x));surgu(c.x,c.y,ang,met,z+.0004)
    # alt ve üst durdurucu
    for s in(L-.004,):
        c,T=at(s);V=[];F=[];kutu(V,F,c+up*(z+.0014),Vector((-T.y,T.x,0)),T,up,.0034,.0022,.0011);o=obj('dur',V,F,met,smooth=False);o.modifiers.new('b','BEVEL').width=.0004
def surgu(x,y,rot,met,z):
    n=len(bpy.data.objects);obs=[]
    # gövde: öne doğru genişleyen kalkan
    pr=[(-.0052,.0046),(-.002,.0054),(.0035,.0040),(.0058,.0034)];v=[];f=[]
    for zz,k in((0,1),(.0034,1),(.0040,.86)):
        ring=[(a*k,b*k) for a,b in pr]+[(a*k,-b*k) for a,b in pr[::-1]];v+=[(a,b,zz) for a,b in ring]
    q=8
    for r in range(2):f+=[(r*q+i,r*q+(i+1)%q,(r+1)*q+(i+1)%q,(r+1)*q+i) for i in range(q)]
    f.append(tuple(range(2*q,3*q)));o=obj('sg',v,f,met,smooth=False);o.modifiers.new('b','BEVEL').width=.0004;obs.append(o)
    obs.append(boru([(-.0026,.0010),(.0030,.0010)],met,12))
    obs[-1].matrix_world=Matrix.Translation((0,0,.0046))
    # çekme dili: yassı, delikli halka
    v=[];f=[];N=40;Lp=.021
    for zz in(.0050,.0062):
        for k0,(rw,rl) in enumerate(((.0036,1),(.0018,.62))):
            for i in range(N):
                a=2*math.pi*i/N;cx=math.cos(a);sy=math.sin(a);ex=.0105*rl;v.append((-.0125+math.copysign(abs(cx)**.6,cx)*ex*(1),math.copysign(abs(sy)**.6,sy)*rw,zz-.0018*max(0,(-(-.0125+cx*ex))-.006)/.017*1.9))
    for i in range(N):
        j=(i+1)%N;f+=[(2*N+i,2*N+j,3*N+j,3*N+i),(i,N+i,N+j,j),(i,j,2*N+j,2*N+i),(N+i,3*N+i,3*N+j,N+j)]
    o=obj('dil',v,f,met,smooth=False);o.modifiers.new('b','BEVEL').width=.0003;obs.append(o)
    yerles(obs,x,y,z,rot)
from mathutils import Matrix
PW=.300;PH=PW*3250/2700;e=kagit('k14',-.118,-.062,PW,PH,2.6,.0014,(0,.008,.004,.012),.0009)
bordo=(.115,.006,.022)
fermuar([(.100,.345),(.098,.20),(.104,.05),(.098,-.10),(.104,-.255)],bordo,gm,z=.0008,acik=.40,ay=.022)
for x,c,mt in((.170,(.012,.012,.014),gm),(.212,(.62,.57,.47),al_),(.254,(.16,.16,.17),kk)):
    k=R(-.004,.004);fermuar([(x+k,.330+R(-.012,.012)),(x-k,.15),(x+k,-.02),(x,-.175+R(-.01,.01))],c,mt,z=.0008,acik=.05,ay=.003)
# düğme ve çıtçıt kâsesi, saçılan sürgüler
kase(-.215,.262,.0006,r=.040,h=.013)
dg=[simple('dg%d'%i,c,.28,0,Coat_Weight=.6) for i,c in enumerate(((.012,.012,.013),(.70,.64,.54),(.115,.006,.022),(.17,.08,.035)))]
def dugme(x,y,z,m,r=.0062,rot=None):
    k=8;o=lathe([(0,.0006),(r*.55,.0006),(r*.72,.0016),(r*.90,.0022),(r,.0014),(r*.96,.0002),(0,0)],0,0,0,m,48);obs=[o]
    for i in range(4):
        a=math.pi/4+i*math.pi/2;h=lathe([(0,.00075),(.00075,.00075)],r*.24*math.cos(a),r*.24*math.sin(a),0,simple('delik',(.004,.004,.004),.9),12);obs.append(h)
    a,b=(R(-22,22),R(0,360)) if rot is None else (0,rot);yerles([q for q in obs if q],x,y,z,b,a)
for i in range(38):
    a=R(0,6.283);q=.030*math.sqrt(random.random());dugme(-.215+q*math.cos(a),.262+q*math.sin(a),.0045+R(0,.008)*(1-(q/.034)**2),random.choice(dg))
for x,y,i in((-.150,.238,0),(-.140,.268,1),(-.158,.300,2),(-.118,.252,3)):dugme(x,y,.0008,dg[i],rot=R(0,90))
for x,y,r_,mt in((-.040,.275,30,gm),(-.022,.232,150,al_),(.020,.283,75,kk),(.040,.236,-50,gm)):surgu(x,y,r_,mt,.0010)
makara(.172,-.268,bordo,rot=24,yatik=True,z=.0006);makara(.150,-.320,(.62,.57,.47),z=.0006) if 0 else None
igne(.232,-.222,60,(.65,.02,.03),.0010)
area((-.95,.70,.60),(0,0,0),.35,.55,22,(1,.95,.88),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.42,1.0)
cek2(e,'k14f',(.0,-.23,1.12),(.0,.0,0),34.0,roll=0,exp=float(os.environ.get('EX','.15')),f=10)
