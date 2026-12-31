import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw
from mathutils import Matrix, noise as mn
R=random.Random(77);SL='cherie-coffee-club-oversize-tisort';pi=math.pi
def kaydet(M,f):
    once=set(sc.collection.objects);f()
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
TR=lambda *a:Matrix.Translation(a);RO=lambda d,e:Matrix.Rotation(math.radians(d),4,e)
def grup(f):
    once=set(sc.collection.objects);f();n=set(sc.collection.objects)-once;L=[(o.data,o.matrix_world.copy()) for o in n];[bpy.data.objects.remove(o) for o in n];return L
def koy(L,M):
    for d,q in L:o=bpy.data.objects.new('i',d);o.matrix_world=M@q;sc.collection.objects.link(o)
def krem(ad,c,r=.42,ss=.35):m,nt,b=mat(ad);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Subsurface Weight'].default_value=ss;b.inputs['Subsurface Radius'].default_value=(.012,.007,.005);return m
def sir(ad,c):m=krem(ad,c,.10,.15);m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1;return m
def kek(ad,c,r=.9):
    m,nt,b=mat(ad);n=noise(nt,60,6);nt.links.new(ramp(nt,n,.3,.7,tuple(v*.62 for v in c),c) if 0 else n,b.inputs['Roughness']);b.inputs['Base Color'].default_value=(*c,1);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.7;bu.inputs['Distance'].default_value=.004;nt.links.new(n,bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);return m
pemb=krem('pemb',(.86,.33,.42));acp=krem('acp',(.93,.62,.64));beyz=krem('beyz',(.93,.87,.78));cik=krem('cik',(.13,.045,.022),.35,.1);nane=krem('nane',(.44,.78,.62));lil=krem('lil',(.62,.48,.80));sar=krem('sar',(.93,.74,.34));may=krem('may',(.40,.68,.86))
scik=sir('scik',(.055,.016,.007));spem=sir('spem',(.88,.22,.34));sbey=sir('sbey',(.94,.89,.82));skir=sir('skir',(.62,.015,.02));skar=sir('skar',(.62,.26,.05));smav=sir('smav',(.30,.60,.85))
kv=kek('kv',(.12,.045,.018));kb=kek('kb',(.72,.48,.23));kr=kek('kr',(.62,.33,.11));kd=kek('kd',(.50,.05,.045));alt,nt,b=mat('alt');b.inputs['Base Color'].default_value=(.95,.62,.28,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=.22
yes=simple('yes',(.06,.24,.03),.5)
def torna(pr,M_,k=36,dal=0,nd=0):
    t=np.linspace(0,2*pi,k,endpoint=False);return gen('tn',[(r*(1+dal*math.cos(nd*a))*math.cos(a),r*(1+dal*math.cos(nd*a))*math.sin(a),h) for r,h in pr for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr)-1) for i in range(k)],M_)
def sikma(r0,h,m,tur=2.6,kal=.42,N=90,uc=6):
    """sıkma torbasından çıkan krema burgusu"""
    V=[];k=uc*4
    for i in range(N+1):
        t=i/N;a=t*tur*2*pi;q=1-t;rm=r0*kal*(.55+.45*q)*(1 if t<.94 else max(.05,(1-t)/.06));R_=r0*(1-kal)*q**.8;c=Vector((R_*math.cos(a),R_*math.sin(a),rm*.7+h*t**1.1));u=Vector((math.cos(a),math.sin(a),0));w=Vector((0,0,1))
        for j in range(k):b_=2*pi*j/k;g=rm*(1+.20*math.cos(uc*b_+t*22));V.append(c+u*g*math.cos(b_)+w*g*math.sin(b_))
    return gen('sk',V,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(N) for j in range(k)]+[tuple(N*k+j for j in range(k))],m)
def kure(p,r,m,sz=1,n=14):gen('ku',[(p[0]+r*math.sin(t)*math.cos(a),p[1]+r*math.sin(t)*math.sin(a),p[2]+r*sz*math.cos(t)) for t in np.linspace(.01,3.13,n) for a in np.linspace(0,2*pi,2*n,endpoint=False)],[(j*2*n+i,j*2*n+(i+1)%(2*n),(j+1)*2*n+(i+1)%(2*n),(j+1)*2*n+i) for j in range(n-1) for i in range(2*n)],m)
def kiraz(z,r=.012):kure((0,0,z+r*.8),r,skir);tel(egri([(0,0,z+r*1.6),(.004,.002,z+r*2.6),(.014,.004,z+r*4)],5),.0011,yes)
def cilek(M,s=.016):
    def f():
        torna([(0,0),(s*.35,s*.05),(s*.8,s*.55),(s*.95,s*1.05),(s*.8,s*1.5),(s*.35,s*1.7),(0,s*1.68)],skir,20)
        for i in range(5):a=i*2*pi/5;gen('yp',[(0,0,s*1.75),(s*.45*math.cos(a-.4),s*.45*math.sin(a-.4),s*1.8),(s*1.05*math.cos(a),s*1.05*math.sin(a),s*1.6),(s*.45*math.cos(a+.4),s*.45*math.sin(a+.4),s*1.8)],[(0,1,2,3)],yes,None,False)
    kaydet(M,f)
def seker(n,f,L=.006):
    for _ in range(n):
        p,_n=f();a,b_=R.uniform(0,6.3),R.uniform(-.4,.4);tel([p,(p[0]+L*math.cos(a),p[1]+L*math.sin(a),p[2]+L*b_)],.0011,R.choice((spem,sbey,smav,sar,nane)))
def cupcake(k,kr_,ust):
    def f():
        t=np.linspace(0,1,10);torna([(0,0)]+[(.026+.010*q,.038*q) for q in t],k,96,.035,24);torna([(.0355,.037),(.038,.043),(.034,.049),(0,.05)],kv,36);kaydet(TR(0,0,.047),lambda:sikma(.036,.040,kr_))
        if ust==0:kiraz(.098)
        elif ust==1:seker(26,lambda:((lambda a,q:((.030*(1-q)*math.cos(a),.030*(1-q)*math.sin(a),.064+.032*q),0))(R.uniform(0,6.3),R.random())))
        else:cilek(TR(0,0,.092),.011)
    return f
def makaron(m,ic,r=.022):
    def f():
        for s in(1,-1):
            V=[(0,s*.0165),(r*.6,s*.0155),(r*.88,s*.0125),(r,s*.0085),(r*.985,s*.0068),(r*1.05,s*.0055),(r*1.03,s*.0032),(r*.9,s*.0028)];torna(V,m,40)
        torna([(r*.9,-.003),(r*.95,0),(r*.9,.003)],ic,40)
    return f
def donut(m,ch):
    def f():
        def halka(R_,r,mm,a0,a1,k=20,dz=0,w_=0):
            N=64;V=[]
            for i in range(N):
                a=2*pi*i/N;q0=a0-w_*(.5+.5*mn.noise(Vector((math.cos(a)*3,math.sin(a)*3,dz*99))));q1=a1+w_*(.5+.5*mn.noise(Vector((math.cos(a)*3+5,math.sin(a)*3,dz*99))))
                for j in range(k+1):b_=q0+(q1-q0)*j/k;V.append(((R_+r*math.cos(b_))*math.cos(a),(R_+r*math.cos(b_))*math.sin(a),r+dz+r*.85*math.sin(b_)))
            gen('dn',V,[(i*(k+1)+j,((i+1)%N)*(k+1)+j,((i+1)%N)*(k+1)+j+1,i*(k+1)+j+1) for i in range(N) for j in range(k)],mm)
        halka(.027,.0165,kr,0,2*pi);halka(.027,.0182,m,.25,pi-.25,20,0,.55)
        if ch:seker(34,lambda:(lambda a,b_:(((.027+.0185*math.cos(b_))*math.cos(a),(.027+.0185*math.cos(b_))*math.sin(a),.0165+.0160*math.sin(b_)),0))(R.uniform(0,6.3),R.uniform(.6,2.5)))
    return f
def tart():
    torna([(0,.004),(.040,.004),(.046,.026),(.049,.026),(.044,0),(0,0)],kr,96,.03,28);torna([(.045,.021),(.03,.026),(0,.027)],sar,36)
    for r,n in((.030,8),(.013,4)):
        for i in range(n):a=2*pi*i/n;cilek(TR(r*math.cos(a),r*math.sin(a),.024)@RO(R.uniform(-15,15),'X'),.0095)
    kure((0,0,.034),.008,simple('bb',(.03,.035,.13),.35))
def dilim(kk,kre,ust):
    def f():
        A=.30;L=.105;H=[(0,.020,kk),(.020,.026,kre),(.026,.046,kk),(.046,.052,kre),(.052,.072,kk),(.072,.080,ust)]
        for z0,z1,m in H:
            n=8;P=[(0,0)]+[(L*math.cos(-A+2*A*i/n),L*math.sin(-A+2*A*i/n)) for i in range(n+1)];k=len(P);gen('dl',[(x,y,z0) for x,y in P]+[(x,y,z1) for x,y in P],[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],m,None,False)
        n=8;P=[(L*math.cos(-A+2*A*i/n),L*math.sin(-A+2*A*i/n)) for i in range(n+1)];gen('ds',[(x,y,0) for x,y in P]+[(x*1.05,y*1.05,0) for x,y in P]+[(x,y,.082) for x,y in P]+[(x*1.05,y*1.05,.082) for x,y in P],[(9+i,10+i,28+i,27+i) for i in range(8)]+[(18+i,27+i,28+i,19+i) for i in range(8)],ust,None,False);kaydet(TR(.078,0,.080),lambda:sikma(.016,.016,kre));cilek(TR(.078,0,.099),.0085)
    return f
def ekler(m):
    def f():
        def g(r,z0,mm,a0,a1,L):
            N=40;k=18;V=[]
            for i in range(N+1):
                x=-L+2*L*i/N;q=math.sqrt(max(0,1-max(0,(abs(x)-(L-r))/r)**2))
                for j in range(k+1):b_=a0+(a1-a0)*j/k;V.append((x,r*q*math.cos(b_)*(1+.05*mn.noise(Vector((x*60,b_,0)))),z0+r*q*.8*math.sin(b_)))
            gen('ek',V,[(i*(k+1)+j,(i+1)*(k+1)+j,(i+1)*(k+1)+j+1,i*(k+1)+j+1) for i in range(N) for j in range(k)],mm)
        g(.0185,.016,kr,0,2*pi,.062);g(.0196,.0165,m,.55,pi-.55,.058)
        for i in range(-3,4):tel([(i*.014-.006,-.010,.0298),(i*.014,.0,.0332),(i*.014+.006,.010,.0298)],.0011,sbey if m!=sbey else scik)
    return f
def mus(m,ic):
    def f():torna([(0,0),(.034,0),(.036,.004),(.036,.030),(.030,.043),(.015,.049),(0,.050)],m,48);torna([(0,-.004),(.038,-.004),(.038,0),(0,0)],kr,48);kaydet(TR(0,0,.048),lambda:sikma(.012,.012,ic));kure((.0,0,.066),.006,skir)
    return f
G=dict(c1=cupcake(pemb,beyz,0),c2=cupcake(cik,pemb,1),c3=cupcake(nane,acp,2),d1=donut(spem,1),d2=donut(scik,1),d3=donut(sbey,1),d4=donut(smav,1),t=tart,s1=dilim(kv,pemb,scik),s2=dilim(kd,beyz,sbey),s3=dilim(kb,acp,spem),e1=ekler(scik),e2=ekler(spem),e3=ekler(skar),m1=mus(scik,beyz),m2=mus(spem,beyz),m3=mus(sbey,pemb))
G={k:grup(f) for k,f in G.items()};MK=[grup(makaron(m,i)) for m,i in((pemb,beyz),(nane,beyz),(lil,acp),(sar,beyz),(may,beyz),(cik,acp),(acp,pemb))]
# ---------- duvar: pembe lambri + üst krem
dp=krem('dp',(.80,.40,.42),.5,0);dk=kaplama('dk','plastered_wall',2.2,(.2,.2),.25,1.35,.35);dkc=krem('dkc',(.90,.80,.70),.5,0);YW=.62
yuzey((-4,YW,0),(4,YW,0),(4,YW,4.6),(-4,YW,4.6),dp,8,4.6)
def lambri(x0,x1,z0,z1,m,g=.028):
    for a,b_,t in((0,.0,.030),(.045,.0,.012)):
        X0,X1,Z0,Z1=x0+a,x1-a,z0+a,z1-a
        for q in((X0,X1,Z0,Z0+t),(X0,X1,Z1-t,Z1),(X0,X0+t,Z0+t,Z1-t),(X1-t,X1,Z0+t,Z1-t)):kutu(q[0],q[1],YW-g*(1 if a==0 else .6),YW+.01,q[2],q[3],m,.006)
for x0,x1 in((-3.2,-2.02),(-1.90,-.86),(.86,1.90),(2.02,3.2)):lambri(x0,x1,1.12,2.95,dp)
lambri(-.80,.80,1.12,2.95,dp)
kutu(-4,4,YW-.05,YW+.01,3.02,3.07,dkc,.012);kutu(-4,4,YW-.03,YW+.01,3.07,3.60,dp,0);kutu(-4,4,YW-.09,YW+.01,3.60,3.66,dkc,.015);kutu(-4,4,YW-.14,YW+.01,3.66,3.70,dkc,.012);yuzey((-4,YW-.005,3.70),(4,YW-.005,3.70),(4,YW-.005,4.6),(-4,YW-.005,4.6),dkc,8,1)
P,hr=logo_cizgi(SL)
def harf(LW,d,m,bev=.004):
    for p in P:
        c=bpy.data.curves.new('hf','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=d/2;c.bevel_depth=bev;c.bevel_resolution=3;c.materials.append(m);s=c.splines.new('POLY');s.points.add(len(p)-1);s.use_cyclic_u=True
        for i,(x,y) in enumerate(p):s.points[i].co=((x-.5)*LW,(hr-y)*LW,0,1)
        o=bpy.data.objects.new('hf',c);sc.collection.objects.link(o);o.matrix_world=RO(90,'X')
kaydet(TR(0,YW-.075,3.335-hr*1.28/2),lambda:harf(1.28,.03,alt))
# ---------- ürün çerçevesi
f=urun(SL,5);w=1.16;h=w*f.height/f.width
if h>w*1.34:f=f.crop((0,0,f.width,int(f.width*1.34)));h=w*1.34
f.save('tex/ps_af.png');zb=1.27;yf=YW-.055
for t0,t1,y0,m in((0,.022,yf-.012,alt),(.022,.080,yf-.030,dkc),(.080,.098,yf-.016,alt)):
    for q in((-w/2-t1,w/2+t1,zb-t1,zb-t0),(-w/2-t1,w/2+t1,zb+h+t0,zb+h+t1),(-w/2-t1,-w/2-t0,zb-t0,zb+h+t0),(w/2+t0,w/2+t1,zb-t0,zb+h+t0)):kutu(q[0],q[1],y0,YW,q[2],q[3],m,.005)
KS=[(-w/2,yf,zb+h),(w/2,yf,zb+h),(w/2,yf,zb),(-w/2,yf,zb)];yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/ps_af.png',.85),1,1)
# ---------- yan raflar
mer,nt,b=mat('mermer');n=noise(nt,3.2,11);n2=nt.nodes.new('ShaderNodeMath');n2.operation='SUBTRACT';nt.links.new(n,n2.inputs[0]);n2.inputs[1].default_value=.5;ab=nt.nodes.new('ShaderNodeMath');ab.operation='ABSOLUTE';nt.links.new(n2.outputs[0],ab.inputs[0]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.52,.46,.45,1);mx.inputs[7].default_value=(.90,.87,.84,1);nt.links.new(ramp(nt,ab.outputs[0],.0,.035),mx.inputs[0]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.12
cam=simple('cam',(1,1,1),.02);cam.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.13
T,al=logo(SL,700,(255,255,255));KU=Image.new('RGB',(900,560),(236,120,140));KU.paste((255,246,236),((900-al.width)//2,(560-al.height)//2),al);KU.save('tex/ps_k1.png');KU=Image.new('RGB',(900,560),(250,238,222));KU.paste((92,44,30),((900-al.width)//2,(560-al.height)//2),al);KU.save('tex/ps_k2.png')
def kutucuk(x,z,s,i):
    m=krem('kt%d'%i,((.84,.19,.26),(.95,.86,.73))[i%2],.55,0);y0=YW-.27;H=s*.62;kutu(x-s/2,x+s/2,y0,y0+.2,z,z+H,m,.003);mt,nt,b=mat('kl%d'%R.randint(0,10**6));t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/ps_k%d.png'%(1+i%2),check_existing=True);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55;yuzey((x-s/2+.004,y0-.0012,z+.004),(x+s/2-.004,y0-.0012,z+.004),(x+s/2-.004,y0-.0012,z+H-.004),(x-s/2+.004,y0-.0012,z+H-.004),mt,1,1)
    return z+H
def kavanoz(x,z,s,renk):
    def g():
        torna([(0,0),(.055,0),(.062,.012),(.066,.08),(.060,.15),(.045,.165),(.045,.175)],cam,40);torna([(.050,.172),(.052,.178),(.046,.196),(.02,.21),(.006,.215),(.012,.228),(0,.238)],alt,36)
        for _ in range(95):
            a,q=R.uniform(0,6.3),math.sqrt(R.random())*.050;kure((q*math.cos(a),q*math.sin(a),R.uniform(.010,.125)),.0095,R.choice(renk),1,7)
    kaydet(TR(x,YW-.16,z)@Matrix.Scale(s,4),g)
for sx in(-1,1):
    for z in(1.86,2.38):
        kutu(sx*1.38-.46,sx*1.38+.46,YW-.31,YW-.02,z,z+.028,mer,.006);[tel(egri([(x,YW-.03,z-.17),(x,YW-.10,z-.06),(x,YW-.26,z-.008)],8),.009,alt) for x in(sx*1.38-.34,sx*1.38+.34)]
z=kutucuk(-1.60,1.888,.30,0);kutucuk(-1.58,z,.24,1);kavanoz(-1.27,1.888,1.12,(spem,sbey));kavanoz(-1.08,1.888,.92,(smav,sar,nane))
kavanoz(-1.66,2.408,1.15,(skir,sbey));z=kutucuk(-1.20,2.408,.33,1);kutucuk(-1.21,z,.25,0)
kavanoz(1.10,1.888,1.12,(sar,skar));kavanoz(1.30,1.888,.92,(spem,lil));z=kutucuk(1.60,1.888,.31,1);kutucuk(1.61,z,.24,0)
z=kutucuk(1.18,2.408,.33,0);kutucuk(1.18,z,.25,1);kavanoz(1.64,2.408,1.15,(cik,skar))
# ---------- vitrin tezgâh
y0,y1=-1.12,-.38;ZU=1.02;kutu(-2.4,2.4,y0-.05,y1+.05,ZU,ZU+.045,mer,.008);kutu(-2.4,2.4,y0,y1,.0,.30,dp,.004);kutu(-2.4,2.4,y0-.02,y0+.01,.285,.315,alt,.004);kutu(-2.4,2.4,y0-.02,y0+.01,ZU-.03,ZU,alt,.004);kutu(-2.4,2.4,y1-.02,y1,.30,ZU,acp,0)
for x in(-1.65,-.55,.55,1.65):kutu(x-.010,x+.010,y0-.006,y0+.012,.31,ZU-.02,alt,.002)
sy=simple('raf',(.95,.93,.90),.25);ZR=(.335,.665);kutu(-2.4,2.4,y0+.02,y1-.02,.30,ZR[0],mer,.002);kutu(-2.4,2.4,y0+.10,y1-.02,ZR[1]-.012,ZR[1],mer,.002)
for y,z in((y0+.055,ZU-.035),(y0+.115,ZR[1]-.030)):kutu(-2.35,2.35,y,y+.012,z,z+.010,isikli('led',(1,.86,.68),13),0)
g=yuzey((-2.4,y0,.31),(2.4,y0,.31),(2.4,y0,ZU-.02),(-2.4,y0,ZU-.02),cam,1,1);cam.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.07
def tepsi(x,z,W,mm=alt):kutu(x-W/2,x+W/2,y0+.13,y1-.06,z,z+.008,mm,.003)
SIR=[[('c1',.095),('s1',.125),('d1',.105),('m2',.092),('e1',.150),('c3',.095)],[('t',.112),('d2',.105),('c2',.095),('s2',.125),('m1',.092),('d4',.105)]]
for r,(z,L) in enumerate(zip(ZR[::-1],SIR)):
    W=4.4/12*1.42
    for i in range(9):
        k,a=L[(i+r)%len(L)];x0=-2.08+i*.52;tepsi(x0,z,.47,(alt,sy)[(i+r)%2])
        dy=.112 if k[0]!='e' else .062;nx=max(1,int(.45/a));ny=int(.50/dy)
        for q in range(ny):
            for p in range(nx):
                M=TR(x0+(p-(nx-1)/2)*a,y0+.19+q*dy,z+.0085)
                if k[0]=='s':M=M@TR(0,-.055,0)@RO(90,'Z')
                elif k[0]!='e':M=M@RO(R.uniform(0,360),'Z')
                kk_=k
                if k=='e1':kk_=('e1','e2','e3')[p%3]
                if k=='d1' and q%2:kk_='d3'
                if k[0]=='s' and q>1:continue
                koy(G[kk_],M@Matrix.Scale(1.12 if k[0]!='s' else 1.12,4))
# ---------- üç katlı ZAEE pastası
def pasta():
    torna([(0,0),(.05,0),(.052,.01),(.022,.03),(.018,.10),(.03,.115),(.265,.12),(.272,.128),(.265,.134),(0,.134)],alt,64)
    z=.134;KT=((.225,.205,acp,scik),(.165,.175,beyz,spem),(.108,.145,pemb,sbey))
    for r,H,m,s in KT:
        torna([(0,0),(r,0),(r,H-.012),(r-.012,H),(0,H)],m,96).matrix_world=TR(0,0,z)
        # akan sır
        n=180;V=[];dr=[.030+.055*max(0,mn.noise(Vector((math.cos(a)*r*30,math.sin(a)*r*30,r*50)))+.25)+.02*max(0,math.sin(a*round(r*95)))**3*1.6 for a in np.linspace(0,2*pi,n,endpoint=False)]
        for q in range(9):
            for i in range(n):
                a=2*pi*i/n;t=q/8;d=dr[i]*t
                V.append((((r+.0055*math.sin(min(1,1.15-t)*pi*.5+.2)*(1 if t<1 else .1)))*math.cos(a),((r+.0055*math.sin(min(1,1.15-t)*pi*.5+.2)*(1 if t<1 else .1)))*math.sin(a),z+H-.004-d))
        k0=len(V);V+=[((r-.010)*math.cos(2*pi*i/n),(r-.010)*math.sin(2*pi*i/n),z+H+.0045) for i in range(n)]+[(0,0,z+H+.005)]
        gen('sr',V,[(q*n+i,q*n+(i+1)%n,(q+1)*n+(i+1)%n,(q+1)*n+i) for q in range(8) for i in range(n)]+[(i,k0+i,k0+(i+1)%n,(i+1)%n) for i in range(n)]+[(k0+i,k0+n,k0+(i+1)%n) for i in range(n)],s)
        nb=int(2*pi*r/.030)
        for i in range(nb):a=2*pi*i/nb;kure((r*math.cos(a)*1.02,r*math.sin(a)*1.02,z+.010),.0135,beyz if m!=beyz else pemb,.9,8)
        z+=H
        if r>.12:
            r2=(.165 if r>.2 else .108);rm=(r+r2)/2;nk=int(2*pi*rm/.062);sk=grup(lambda:sikma(.021,.022,pemb if m==beyz else beyz))
            for i in range(nk):
                a=2*pi*i/nk+.1;koy(sk,TR(rm*math.cos(a),rm*math.sin(a),z+.003))
                if i%2==0:koy(CL,TR(rm*math.cos(a),rm*math.sin(a),z+.027))
    for i in range(7):a=2*pi*i/7;koy(SK3,TR(.078*math.cos(a),.078*math.sin(a),z+.003));koy(MKS,TR(.078*math.cos(a),.078*math.sin(a),z+.022)) if 0 else None
    kaydet(TR(0,-.012,z+.028),lambda:(harf(.245,.008,alt,.0015),[tel([(x,0,-.03),(x,0,.012)],.0022,alt) for x in(-.09,.09)]))
CL=grup(lambda:cilek(TR(0,0,0),.0125));SK3=grup(lambda:sikma(.021,.022,beyz));MKS=[]
kaydet(TR(.90,-.66,ZU+.045)@RO(4,'Z'),pasta)
# ---------- makaron kulesi
def kule():
    torna([(0,0),(.12,0),(.123,.006),(.12,.014),(.02,.018),(.016,.06),(.115,.068),(.118,.074),(0,.076)],sbey,48);z=.076
    for q in range(9):
        r=.100-.0095*q;n=max(3,int(2*pi*r/.047))
        for i in range(n):a=2*pi*(i+.5*(q%2))/n;koy(MK[(q+i*0)%7 if q%2 else (q//2+0)%7],TR(r*math.cos(a),r*math.sin(a),z+.022)@RO(math.degrees(a),'Z')@RO(74,'Y'))
        torna([(r-.012,z),(r-.021,z+.043)],acp,30);z+=.0425
    koy(CL,TR(0,0,z-.004)@Matrix.Scale(1.7,4))
kaydet(TR(-.98,-.72,ZU+.045)@Matrix.Scale(1.18,4),kule)
# küçük ikramlar
for x,y,k in((-.66,-.93,'d1'),(-.58,-.86,'d2'),(.60,-.98,'c1')):koy(G[k],TR(x,y,ZU+.053)@RO(20,'Z')@Matrix.Scale(1.05,4));
kaydet(TR(-.62,-.90,ZU+.045),lambda:torna([(0,0),(.05,0),(.115,.005),(.118,.009),(0,.0075)],sbey,48))
# kahve fincanı
def fincan():
    torna([(0,0),(.05,.0),(.080,.010),(.082,.014),(.05,.006),(0,.006)],sbey,48);torna([(0,.007),(.024,.007),(.030,.016),(.041,.045),(.045,.068),(.043,.068),(.039,.045),(.028,.016),(0,.014)],spem,48);torna([(0,.060),(.0428,.060)],simple('khv',(.16,.065,.025),.15),40);torna([(0,.0605),(.020,.0605)],beyz,5);tel(egri([(.043,0,.056),(.066,0,.056),(.068,0,.036),(.050,0,.026),(.037,0,.030)],10),.0045,spem)
kaydet(TR(.33,-.97,ZU+.045)@RO(-35,'Z')@Matrix.Scale(1.05,4),fincan)
# ---------- sarkıt lambalar + ışık
for x in(-1.30,1.30):
    tel([(x,-.15,3.15),(x,-.15,4.8)],.004,alt);kaydet(TR(x,-.15,2.98),lambda:(torna([(0,.17),(.022,.165),(.03,.13),(.05,.115)],alt,40),torna([(.05,.118),(.12,.085),(.155,.02),(.15,-.05),(.11,-.10),(.10,-.10),(.142,-.048),(.147,.018),(.112,.078),(.05,.110)],spem,56),kure((0,0,-.01),.048,isikli('amp',(1,.80,.55),14))))
dunya((1,.90,.84),.55)
alan((-2.4,-3.2,3.4),(0,0,1.3),2.2,1.8,105,(1,.92,.84)).visible_glossy=False
alan((2.6,-2.2,2.9),(.3,.2,1.3),1.2,1.2,22,(1,.84,.78)).visible_glossy=False
yuzey((-4,-6,0),(4,-6,0),(4,YW,0),(-4,YW,0),mer,4,3)
cek((-.12,-3.92,1.76),(.0,.0,1.84),41,float(os.environ.get('EX','-.05')),4.5,4.2)
D=oku();D,_=yapistir(D,KS,f,OUT);yaz(D)
