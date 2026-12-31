import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw
from mathutils import Matrix, noise as mn
R=random.Random(88);SL='blue-nevada-medusa-baskili-oversize-tisort'
def kaydet(M,f):
    once=set(sc.collection.objects);f()
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
def kop(me,M):o=bpy.data.objects.new('i',me);o.matrix_world=M;sc.collection.objects.link(o)
def al_(o):d=o.data;bpy.data.objects.remove(o);return d
def mix(nt,f,a,b,bl='MIX'):
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type=bl
    for i,v in((0,f),(6,a),(7,b)):
        if isinstance(v,(int,float)):x.inputs[i].default_value=v
        elif isinstance(v,tuple):x.inputs[i].default_value=(*v,1)
        else:nt.links.new(v,x.inputs[i])
    return x.outputs[2]
# su yüzeyinden kırılan ışık deseni
if not os.path.exists('tex/su_k.png'):
    N=2400;rg=np.random.default_rng(17);yy,xx=np.mgrid[0:N,0:N].astype(np.float32)/N;gx=np.zeros_like(xx);gy=np.zeros_like(xx)
    for _ in range(34):
        f=int(rg.integers(2,13));a=rg.uniform(0,6.283);kx,ky=round(f*math.cos(a)),round(f*math.sin(a))
        if kx==ky==0:continue
        c=np.cos(2*np.pi*(kx*xx+ky*yy)+rg.uniform(0,6.3))/f**1.2;gx+=c*kx;gy+=c*ky
    s=1/np.sqrt((gx**2).mean());X=(xx+gx*s*.021)%1;Y=(yy+gy*s*.021)%1;H=np.zeros((N,N),np.float32)
    for ox,oy in((0,0),(.5,0),(0,.5),(.5,.5)):h,_,_=np.histogram2d(((Y+oy/N)%1).ravel(),((X+ox/N)%1).ravel(),bins=N//2,range=((0,1),(0,1)));H+=cv2.resize(h.astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)
    H/=H.mean();cv2.imwrite('tex/su_k.png',np.clip(cv2.GaussianBlur(H,(0,0),1.8)*62,0,255).astype(np.uint8))
KI=bpy.data.images.load(K+'tex/su_k.png');KI.colorspace_settings.name='Non-Color'
def isik(m,g=1.):
    """rengi, yukarıdan düşen dalgalı ışıkla çarp"""
    nt=m.node_tree;b=nt.nodes['Principled BSDF'];i=b.inputs['Base Color'];src=i.links[0].from_socket if i.links else tuple(i.default_value)[:3];ge=nt.nodes.new('ShaderNodeNewGeometry');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.42,.42,.42);nt.links.new(ge.outputs['Position'],mp.inputs[0]);t=nt.nodes.new('ShaderNodeTexImage');t.image=KI;nt.links.new(mp.outputs[0],t.inputs[0]);r=ramp(nt,t.outputs[0],.10,.95);v=nt.nodes.new('ShaderNodeMapRange');v.inputs[3].default_value=.62;v.inputs[4].default_value=1+1.3*g;nt.links.new(r,v.inputs[0]);h=nt.nodes.new('ShaderNodeVectorMath');h.operation='SCALE'
    if isinstance(src,tuple):h.inputs[0].default_value=src
    else:nt.links.new(src,h.inputs[0])
    nt.links.new(v.outputs[0],h.inputs[3]);nt.links.new(h.outputs[0],i);return m
def canli(ad,c1,c2,r=.7,sc_=22,bmp=.5,tr=0):
    m,nt,b=mat(ad);n=noise(nt,sc_,6);nt.links.new(mix(nt,ramp(nt,n,.35,.65),c1,c2),b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;b.inputs['Subsurface Weight'].default_value=.15;b.inputs['Subsurface Radius'].default_value=(.02,.01,.01);v=nt.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=sc_*5;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],v.inputs['Vector']);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bmp;bu.inputs['Distance'].default_value=.004;nt.links.new(v.outputs['Distance'],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);return isik(m,.6)
# ---------- kum
def zem(x,y):return .10*mn.noise(Vector((x*.5,y*.5,3)))+.016*math.sin(9*(y+.35*mn.noise(Vector((x*.9,y*.9,0)))+.18*x)*1.7)*(.6+.4*mn.noise(Vector((x,y,8))))+.05*max(0,y-1.2)
nx,ny=420,420;V=[]
for j in range(ny+1):
    y=-3.2+14*(j/ny)**1.6
    for i in range(nx+1):x=(-1+2*i/nx)*(1.8+(y+3.2)*.85);V.append((x,y,zem(x,y)))
m,nt,b=mat('kum');nt.links.new(mix(nt,ramp(nt,noise(nt,240,3),.35,.65),(.50,.42,.29),(.74,.65,.48)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.5;bu.inputs['Distance'].default_value=.003;nt.links.new(noise(nt,190,3),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);gen('kum',V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],isik(m,.55))
# ---------- kayalar
ky=[canli('ky%d'%i,a,b_,.9,9,.5) for i,(a,b_) in enumerate((((.12,.12,.11),(.26,.23,.19)),((.10,.13,.12),(.30,.16,.18))))]
def kaya(x,y,r,sz=1.,sd=0,m=None):
    k,n=44,64;V=[]
    for j in range(k+1):
        for i in range(n):
            t,a=math.pi*j/k,2*math.pi*i/n;d=Vector((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)));q=1+.42*mn.fractal(d*1.3+Vector((sd,0,0)),1.,2.,6)+.10*mn.noise(d*6);V.append((x+d.x*r*q,y+d.y*r*q,zem(x,y)+d.z*r*q*sz))
    gen('ky',V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k) for i in range(n)],m or ky[int(sd)%2])
for a in((-1.45,.25,.42,.8,1),(-1.18,.75,.34,1.2,4),(1.45,.85,.50,1.,7),(1.10,1.35,.36,1.6,3),(-1.9,1.6,.7,1.3,6),(2.2,2.2,.8,1.4,5),(-.6,3.4,.7,1.,9),(.9,4.4,1.,1.2,2),(-2.6,4.2,1.2,1.4,8),(3.4,4.8,1.3,1.6,12),(-1.28,-.72,.17,.7,14),(1.30,-1.02,.12,.7,11)):kaya(*a)
# ---------- mercanlar
def dalli(ad,m,L=.20,dr=6,r0=.020,yel=False,sd=1):
    q=random.Random(sd);T=[]
    def b_(p,d,l,r,k):
        e=p+d*l;c=p.lerp(e,.5)+Vector((q.gauss(0,.08),q.gauss(0,.08) if not yel else 0,0))*l;T.append(([tuple(p),tuple(c),tuple(e)],r))
        if k==0:return
        for _ in range(3 if q.random()<.45 else 2):
            n=Vector((q.gauss(0,.62),q.gauss(0,.62) if not yel else q.gauss(0,.05),q.uniform(.1,.8)));b_(e,(d+n).normalized(),l*q.uniform(.68,.90),r*.80,k-1)
    for _ in range(3 if not yel else 2):b_(Vector((0,0,-.03)),Vector((q.gauss(0,.45),q.gauss(0,.45) if not yel else 0,1)).normalized(),L,r0,dr)
    V=[];F=[]
    for P,r in T:
        P=egri(P,3);n=7;b0=len(V)
        for i,p in enumerate(P):
            d=(Vector(P[min(i+1,len(P)-1)])-Vector(P[max(0,i-1)])).normalized();u=d.orthogonal().normalized();w=d.cross(u)
            for k in range(n):a=6.283*k/n;V.append(Vector(p)+(u*math.cos(a)+w*math.sin(a))*r)
        F+=[(b0+i*n+k,b0+i*n+(k+1)%n,b0+(i+1)*n+(k+1)%n,b0+(i+1)*n+k) for i in range(len(P)-1) for k in range(n)]
        e=len(V);V.append(Vector(P[-1])+(Vector(P[-1])-Vector(P[-2])).normalized()*r*.9);F+=[(e-n+k,e-n+(k+1)%n,e) for k in range(n)]
    return al_(gen(ad,V,F,m))
mk=canli('mk',(.62,.045,.025),(.80,.13,.05),.6,40);mp_=canli('mp',(.70,.12,.24),(.85,.32,.36),.6,40);mt=canli('mt',(.80,.27,.03),(.90,.42,.09),.6,40);mm=canli('mm',(.22,.07,.42),(.40,.18,.58),.6,40);ms=canli('ms',(.75,.52,.10),(.86,.68,.22),.6,40)
A1=dalli('a1',mk,.10,5,.016,False,3);A2=dalli('a2',mp_,.075,5,.013,False,8);A3=dalli('a3',mt,.085,5,.015,False,21);Y1=dalli('y1',mm,.105,7,.0095,True,5);Y2=dalli('y2',mk,.10,7,.0085,True,11)
def koy(me,x,y,s,z=0,rz=None,rx=0):kop(me,Matrix.Translation((x,y,zem(x,y)+z))@Matrix.Rotation(R.uniform(0,6.3) if rz is None else rz,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Scale(s,4))
koy(A1,-1.20,-.25,1.25,.0);koy(A2,-.98,-.52,.85);koy(A3,-1.42,-.62,.95);koy(A2,1.18,.60,1.35,.18);koy(A3,1.52,.35,1.2,.22);koy(Y1,-1.32,.62,1.75,.30,.1);koy(Y2,1.02,1.10,1.55,.36,-.2);koy(A1,-.55,2.7,2.0,.3);koy(Y1,2.1,2.4,2.6,.8,.1);koy(A1,.98,-1.25,.42);koy(Y2,-2.1,1.7,2.4,.7,.2);koy(A3,-1.75,.9,1.6,.4);koy(A2,.55,3.6,2.4,.4)
def beyin(x,y,r,m):
    k,n=60,90;V=[]
    for j in range(k+1):
        for i in range(n):
            t,a=math.pi*.62*j/k,2*math.pi*i/n;d=Vector((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)));w=d*5.5+Vector((mn.noise(d*3),mn.noise(d*3+Vector((5,0,0))),mn.noise(d*3+Vector((0,7,0)))))*1.6;g=abs(math.sin(4.2*mn.noise(w*.9)*2.2));V.append((x+d.x*r*(1+.055*g),y+d.y*r*(1+.055*g),zem(x,y)-.02+d.z*r*.85*(1+.055*g)))
    gen('by',V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k) for i in range(n)],m)
beyin(-1.62,-.18,.20,ms);beyin(1.42,-.42,.17,canli('yb',(.16,.34,.16),(.36,.52,.24),.7,40));beyin(-.98,.10,.13,mp_)
def tup(x,y,s,m):
    for _ in range(6):
        a,q=R.uniform(0,6.28),R.uniform(0,.11)*s;h=R.uniform(.20,.42)*s;r=R.uniform(.028,.042)*s;tx,ty=.25*math.cos(a),.25*math.sin(a);k=26;pr=[(.75,0),(.85,.3),(1.,.7),(1.12,.95),(1.10,1.),(.92,.985),(.80,.9),(.72,.6)];x0,y0=x+q*math.cos(a),y+q*math.sin(a);z0=zem(x,y)-.02;V=[(x0+tx*h*u+r*w*(1+.06*math.sin(5*b_+u*9))*math.cos(b_),y0+ty*h*u+r*w*math.sin(b_),z0+h*u) for w,u in pr for b_ in np.linspace(0,6.283,k,endpoint=False)];gen('tup',V,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(7) for i in range(k)],m)
tup(.98,.42,1.05,ms);tup(-1.62,.28,1.5,mm);tup(1.62,1.0,1.8,mm)
def anemon(x,y,s,m,m2,z=0):
    V=[];F=[]
    for k in range(120):
        q=math.sqrt((k+.5)/120);a=k*2.39996;p=Vector((x+.09*s*q*math.cos(a),y+.09*s*q*math.sin(a),zem(x,y)+z+.05*s*(1-q*q*.5)));d=Vector((q*math.cos(a)*.9,q*math.sin(a)*.9,.75));w=Vector((mn.noise(p*9),mn.noise(p*9+Vector((9,0,0))),0))*.6;b0=len(V);n=6
        for e in range(6):
            t=e/5;c=p+(d*t+w*t*t+Vector((0,0,-.25*t*t*q)))*.13*s;r=.0085*s*(1-.45*t)*(1.35 if e==5 else 1);V+=[c+Vector((r*math.cos(b_),r*math.sin(b_),0)) for b_ in np.linspace(0,6.283,n,endpoint=False)]
        F+=[(b0+e*n+i,b0+e*n+(i+1)%n,b0+(e+1)*n+(i+1)%n,b0+(e+1)*n+i) for e in range(5) for i in range(n)]+[tuple(b0+5*n+i for i in range(n))]
    gen('an',V,F,m)
anemon(-.98,-.98,1.15,canli('an1',(.82,.34,.30),(.92,.58,.48),.5,30,.1),None);anemon(1.42,-.86,.95,canli('an2',(.35,.60,.30),(.60,.80,.45),.5,30,.1),None);anemon(-1.30,.22,1.2,canli('an3',(.70,.45,.75),(.85,.65,.88),.5,30,.1),None,.30)
# yosun
ym,nt,b=mat('ym');b.inputs['Base Color'].default_value=(.06,.20,.045,1);b.inputs['Roughness'].default_value=.45;b.inputs['Subsurface Weight'].default_value=.3;isik(ym,.8)
V=[];F=[]
for cx,cy,n_,H in((-1.70,.55,26,1.5),(1.75,.5,26,1.4),(1.30,1.7,30,1.9),(-1.0,1.9,26,1.7),(-.86,-.30,14,.34),(.80,.16,14,.36),(-2.3,2.6,30,2.2),(2.8,3.2,30,2.4)):
    for _ in range(n_):
        x,y=cx+R.gauss(0,.13),cy+R.gauss(0,.12);h=H*R.uniform(.5,1);w=.012+.012*H*R.uniform(.5,1);ph,a=R.uniform(0,6.3),R.uniform(-.8,.8);b0=len(V);N=16
        for e in range(N+1):
            t=e/N;c=Vector((x+.10*H*t*math.sin(t*5+ph)+.12*H*t*t,y+.05*H*t*math.cos(t*4+ph),zem(x,y)-.03+h*t));ww=w*math.sin(math.pi*min(.985,.15+.84*t))**.6;V+=[c+Vector((-ww*math.cos(a),-ww*math.sin(a),0)),c+Vector((0,.25*ww,0)),c+Vector((ww*math.cos(a),ww*math.sin(a),0))]
        F+=[(b0+e*3+k,b0+e*3+k+1,b0+e*3+k+4,b0+e*3+k+3) for e in range(N) for k in(0,1)]
gen('ysn',V,F,ym)
# ---------- batık altın çerçeve
f=urun(SL,0);f.save('tex/su_af.png');w=.98;h=w*f.height/f.width;zb=.16
al,nt,b=mat('altin');n=noise(nt,16,8);nt.links.new(mix(nt,ramp(nt,n,.57,.70),(.90,.56,.15),(.10,.32,.27)),b.inputs['Base Color']);nt.links.new(ramp(nt,n,.57,.70,1,.15),b.inputs['Metallic']);nt.links.new(ramp(nt,n,.45,.66,.28,.85),b.inputs['Roughness']);isik(al,.5)
MP=Matrix.Translation((-.10,.12,-.02))@Matrix.Rotation(math.radians(5),4,'Z')@Matrix.Rotation(math.radians(-9),4,'X')@Matrix.Rotation(math.radians(-4.5),4,'Y')
E_=.105
def cerceve():
    pr=[(0,.0),(.006,-.018),(.020,-.022),(.030,-.012),(.045,-.030),(.066,-.040),(.084,-.030),(.092,-.010),(E_,-.006),(E_,.05)]
    C=[(-w/2,0),(w/2,0),(w/2,h),(-w/2,h)];S=[(-1,-1),(1,-1),(1,1),(-1,1)]
    for q in range(4):
        a,b_=C[q],C[(q+1)%4];sa,sb=S[q],S[(q+1)%4];N=60;V=[]
        for i in range(N+1):
            t=i/N
            for d,y in pr:
                x=(a[0]+sa[0]*d)*(1-t)+(b_[0]+sb[0]*d)*t;z=(a[1]+sa[1]*d)*(1-t)+(b_[1]+sb[1]*d)*t;V.append((x,y-.004*math.sin(t*N*1.57)*(1 if .04<d<.09 else 0),zb+z))
        k=len(pr);gen('cr',V,[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(N) for j in range(k-1)],al)
    for (cx,cz),(sx,sz) in zip(C,S):   # köşe süsleri
        x0,z0=cx+sx*.052,zb+cz+sz*.052;V=[];n=48
        for r,y in((.0,-.066),(.018,-.060),(.028,-.046),(.036,-.050),(.060,-.044),(.074,-.020)):V+=[(x0+r*(1+(.13*math.cos(8*a) if r>.03 else 0))*math.cos(a),y,z0+r*(1+(.13*math.cos(8*a) if r>.03 else 0))*math.sin(a)) for a in np.linspace(0,6.283,n,endpoint=False)]
        gen('ks',V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(5) for i in range(n)],al)
    kutu(-w/2,w/2,.012,.04,zb,zb+h,simple('ark',(.05,.03,.02),.9),0)
    # üst taç + ZAEE levhası
    P=[(-.30,0),(-.27,.035),(-.20,.030),(-.155,.085),(-.07,.105),(0,.135),(.07,.105),(.155,.085),(.20,.030),(.27,.035),(.30,0)];n=len(P);z0=zb+h+.085;gen('tac',[(x,-.030,z0+z) for x,z in P]+[(x,.03,z0+z) for x,z in P],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],al,None,False);tel([(x,-.032,z0+z) for x,z in P],.010,al)
kaydet(MP,cerceve)
c,a_=logo(SL,1400,(30,22,14));T=Image.new('RGBA',c.size,(34,24,14,0));T.putalpha(a_);T.save('tex/su_l.png')
def lgm(ad,c):
    m,nt,b=mat(ad);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/su_l.png');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=.6;nt.links.new(t.outputs[1],b.inputs['Alpha']);return m
lk=lgm('lk',(.05,.032,.016));lw=.235;lh=lw*c.height/c.width;zl=zb+h+.085+.046;kaydet(MP,lambda:yuzey((-lw/2,-.0325,zl-lh/2),(lw/2,-.0325,zl-lh/2),(lw/2,-.0325,zl+lh/2),(-lw/2,-.0325,zl+lh/2),lk,1,1))
KS=[tuple(MP@Vector(p)) for p in((-w/2,.0,zb+h),(w/2,.0,zb+h),(w/2,.0,zb),(-w/2,.0,zb))];yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/su_af.png',.8),1,1)
# çerçevede midyeler
mdy=canli('mdy',(.55,.50,.42),(.75,.70,.60),.9,60)
for _ in range(46):
    s=R.choice((-1,1));e=R.random()
    if e<.62:p=(s*(w/2+R.uniform(.04,.10)),-.035,zb+h*R.random()**1.6)
    else:p=(R.uniform(-w/2,w/2),-.035,zb-R.uniform(.03,.09))
    r=R.uniform(.007,.016);k=12;V=[(p[0]+q*r*math.cos(a),p[1]-d*r,p[2]+q*r*math.sin(a)) for q,d in((1,0),(.75,.7),(.45,1.0),(.32,.7)) for a in np.linspace(0,6.283,k,endpoint=False)];kaydet(MP,lambda:gen('md',V,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(3) for i in range(k)],mdy))
# ---------- sandık + altınlar
wd,nt,b=mat('wd');n=noise(nt,3,9,(.8,13,13));nt.links.new(mix(nt,ramp(nt,n,.33,.68),(.085,.045,.022),(.24,.14,.075)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.8;isik(wd,.6);dm=canli('dm',(.10,.075,.055),(.26,.15,.07),.7,30,.4)
pr_,nt,b=mat('para');b.inputs['Base Color'].default_value=(.95,.63,.16,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=.24
def para_me():
    k=32;pr=[(0,.0035),(.019,.0035),(.020,.0050),(.0225,.0050),(.0235,.003),(.0235,-.003),(.0225,-.005),(0,-.005)];V=[(r*math.cos(a),r*math.sin(a),z) for r,z in pr for a in np.linspace(0,6.283,k,endpoint=False)];return al_(gen('pr',V,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr)-1) for i in range(k)],pr_))
PM=para_me();inc=simple('inci',(.86,.82,.78),.15);inc.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.8
SW,SD,SH=.56,.36,.25;MS=Matrix.Translation((.84,-.52,zem(.84,-.52)-.035))@Matrix.Rotation(math.radians(-24),4,'Z')@Matrix.Rotation(math.radians(5),4,'Y')
def sandik():
    for j in range(3):
        z=j*SH/3;kutu(-SW/2,SW/2,-SD/2,-SD/2+.022,z+.002,z+SH/3-.002,wd,.004);kutu(-SW/2,SW/2,SD/2-.022,SD/2,z+.002,z+SH/3-.002,wd,.004)
        for s in(-1,1):kutu(*sorted((s*SW/2,s*(SW/2-.022))),-SD/2+.022,SD/2-.022,z+.002,z+SH/3-.002,wd,.004)
    kutu(-SW/2,SW/2,-SD/2,SD/2,0,.02,wd,0)
    for x in(-SW/2+.05,SW/2-.05):kutu(x-.024,x+.024,-SD/2-.008,SD/2+.008,-.004,SH+.002,dm,.003)
    for x in(-SW/2+.05,SW/2-.05):
        for z in(.035,.125,.215):kaydet(Matrix.Translation((x,-SD/2-.008,z)),lambda:gen('cv',[(.008*math.cos(a)*q,-.007*math.sqrt(max(0,1-q*q)),.008*math.sin(a)*q) for q in(1,.7,.35,.01) for a in np.linspace(0,6.283,12,endpoint=False)],[(j*12+i,j*12+(i+1)%12,(j+1)*12+(i+1)%12,(j+1)*12+i) for j in range(3) for i in range(12)],al))
    kutu(-.105,.105,-SD/2-.012,-SD/2,.085,.175,al,.005);l2=.17;h2=l2*c.height/c.width;yuzey((-l2/2,-SD/2-.0128,.13-h2/2),(l2/2,-SD/2-.0128,.13-h2/2),(l2/2,-SD/2-.0128,.13+h2/2),(-l2/2,-SD/2-.0128,.13+h2/2),lk,1,1)
kaydet(MS,sandik)
def kapak():
    n=14;r=SD/2
    for i in range(n):
        a0,a1=math.pi*i/n,math.pi*(i+1)/n;q=[(r*math.cos(a0),r*.72*math.sin(a0)),(r*math.cos(a1),r*.72*math.sin(a1))]
        for s0,s1,m,e in((-SW/2,SW/2,wd,0),(-SW/2+.026,-SW/2+.074,dm,.007),(SW/2-.074,SW/2-.026,dm,.007)):
            o=[(y*(1+e/r),z*(1+e/r)) for y,z in q];u=[(y*(1-.022/r),z*(1-.022/r)) for y,z in q];V=[(s0,*o[0]),(s1,*o[0]),(s1,*o[1]),(s0,*o[1]),(s0,*u[0]),(s1,*u[0]),(s1,*u[1]),(s0,*u[1])];gen('kp',V,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(2,6,7,3),(1,5,6,2),(0,3,7,4)],m,None,False)
    for s in(-1,1):
        x0,x1=sorted((s*SW/2,s*(SW/2-.02)));P=[(r*math.cos(a),r*.72*math.sin(a)) for a in np.linspace(0,math.pi,20)];k=20;gen('ky',[(x0,y,z) for y,z in P]+[(x1,y,z) for y,z in P],[tuple(range(k)),tuple(range(k,2*k))[::-1]],wd,None,False)
kaydet(MS@Matrix.Translation((0,SD/2,SH+.004))@Matrix.Rotation(math.radians(-68),4,'X')@Matrix.Translation((0,-SD/2,0)),kapak)
for _ in range(430):
    x,y=R.uniform(-SW/2+.04,SW/2-.04),R.uniform(-SD/2+.04,SD/2-.04);z=SH-.045+.095*(1-(2*x/SW)**2)*(1-(2*y/SD)**2)-R.random()**2*.05;kop(PM,MS@Matrix.Translation((x,y,z))@Matrix.Rotation(R.uniform(0,6.3),4,'Z')@Matrix.Rotation(R.gauss(0,.5),4,'X'))
for _ in range(64):
    a=R.uniform(-2.6,-.3);q=abs(R.gauss(0,.17))+.18;x,y=.84+q*1.35*math.cos(a)-.06,-.52+q*math.sin(a);kop(PM,Matrix.Translation((x,y,zem(x,y)+.006+R.random()*.006))@Matrix.Rotation(R.uniform(0,6.3),4,'Z')@Matrix.Rotation(R.gauss(0,.28),4,'X'))
def kure(p,r,m,n=20):gen('kr',[(p[0]+r*math.sin(t)*math.cos(a),p[1]+r*math.sin(t)*math.sin(a),p[2]+r*math.cos(t)) for t in np.linspace(.01,3.13,n) for a in np.linspace(0,6.283,2*n,endpoint=False)],[(j*2*n+i,j*2*n+(i+1)%(2*n),(j+1)*2*n+(i+1)%(2*n),(j+1)*2*n+i) for j in range(n-1) for i in range(2*n)],m)
P=egri([(-.12,-.05,SH+.03),(-.05,-.14,SH+.045),(.02,-SD/2-.012,SH+.012),(.05,-SD/2-.022,SH-.07),(.09,-SD/2-.022,SH-.10),(.13,-SD/2-.020,SH-.05),(.15,-SD/2-.010,SH+.012),(.17,-.10,SH+.04)],12);d_=0
for i in range(1,len(P)):
    d_+=math.dist(P[i],P[i-1])
    if d_>.0165:kure(tuple(MS@Vector(P[i])),.0082,inc,10);d_=0
# ---------- deniz yıldızı, kabuklar
def dyildiz(x,y,r,m,a0):
    V=[];n=100
    for q in np.linspace(0,1,9):
        for i in range(n):a=2*math.pi*i/n;rr=r*(.34+.66*abs(math.cos(2.5*a))**2.2);z=.028*r/.1*(1-q**2.2)*(.35+.65*abs(math.cos(2.5*a))**.8);V.append((x+rr*q*math.cos(a+a0),y+rr*q*math.sin(a+a0),zem(x,y)+.004+z))
    gen('dy',V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(8) for i in range(n)],m)
dyildiz(-.42,-1.12,.105,canli('d1',(.80,.22,.04),(.90,.42,.12),.7,60,.9),.4);dyildiz(.30,-1.42,.075,canli('d2',(.55,.06,.10),(.75,.18,.18),.7,60,.9),1.1)
kb=canli('kb',(.78,.62,.50),(.90,.82,.74),.4,30,.2)
def tarak(x,y,r,a0):
    V=[];n=60
    for q in np.linspace(.03,1,14):
        for i in range(n+1):a=-1.15+2.3*i/n;rr=r*q*(1-.10*abs(a)**2);V.append((rr*math.sin(a),rr*math.cos(a)-r*.4,.34*r*math.sin(math.pi*min(1,q*.95))**.8*(1-.45*(a/1.15)**2)+.018*r*math.cos(a*32)*q))
    kaydet(Matrix.Translation((x,y,zem(x,y)+.003))@Matrix.Rotation(a0,4,'Z'),lambda:gen('tr',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(13) for i in range(n)],kb))
for q in((-.05,-1.02,.055,.5),(-.72,-1.40,.048,2.6),(.52,-1.10,.040,-1.),(.02,-1.62,.034,1.9)):tarak(*q)
# ---------- balıklar
def balik(ad,L,yk,renk):
    N,k=40,24;T=Image.new('RGB',(512,256));px=T.load()
    for i in range(512):
        for j in range(256):px[i,j]=tuple(int(255*max(0,min(1,v))) for v in renk(i/511,j/255))
    fn='tex/su_b_%s.png'%ad;T.save(fn);m,nt,b=mat('bl_'+ad);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.3;b.inputs['Coat Weight'].default_value=.3
    V=[];uv=[];F=[]
    pf=lambda u:yk*(math.sin(math.pi*min(1,u*.94+.03)**.62))**.9*(1-.72*max(0,(u-.62)/.38)**1.3)+.004
    for i in range(N+1):
        u=i/N;h_=L*pf(u)
        for j in range(k):a=2*math.pi*j/k;V.append((L*(.5-u),h_*.36*math.cos(a)*(1-.5*u),h_*math.sin(a)));uv.append((u,.5+.5*math.sin(a)))
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(N) for j in range(k)];nb=len(F)
    def yuz(P,c):b0=len(V);V.extend(P);uv.extend(c);F.append(tuple(range(b0,b0+len(P))))
    hk=L*pf(1.);yuz([(-L*.49,0,hk),(-L*.62,.0,L*yk*.75),(-L*.72,0,L*yk*.95),(-L*.64,0,L*yk*.15),(-L*.62,0,0),(-L*.64,0,-L*yk*.15),(-L*.72,0,-L*yk*.95),(-L*.62,0,-L*yk*.75),(-L*.49,0,-hk)],[(.99,.5)]*9)
    yuz([(L*.20,0,L*pf(.3)*.96),(L*.08,0,L*(pf(.42)+yk*.42)),(-L*.16,0,L*(pf(.66)+yk*.50)),(-L*.34,0,L*(pf(.84)+yk*.30)),(-L*.30,0,L*pf(.80)*.9)],[(.97,.9)]*5);yuz([(-L*.02,0,-L*pf(.52)*.96),(-L*.16,0,-L*(pf(.66)+yk*.45)),(-L*.32,0,-L*(pf(.82)+yk*.28)),(-L*.28,0,-L*pf(.78)*.9)],[(.97,.1)]*4)
    for s in(-1,1):yuz([(L*.16,s*L*yk*.30,-L*yk*.15),(L*.02,s*L*yk*.62,-L*yk*.02),(-L*.03,s*L*yk*.66,-L*yk*.32),(L*.10,s*L*yk*.34,-L*yk*.36)],[(.97,.5)]*4)
    o=gen('b'+ad,V,F,m,uv);o.data.materials.append(simple('gz',(.9,.88,.8),.1));o.data.materials.append(sy_);
    d=al_(o)
    # gözler
    V2=[tuple(v.co) for v in d.vertices];g=[]
    for s in(-1,1):
        for r,e,mi in((.050*L*yk/.30,0,1),(.030*L*yk/.30,.020*L*yk/.30,2)):
            c0=Vector((L*.34,s*(L*pf(.16)*.36*.86),L*yk*.16));g.append((c0,r,s,e,mi))
    return d,g
sy_=simple('syh',(.005,.005,.006),.08);bz=simple('bz',(.9,.88,.8),.1)
def by_(d_g,x,y,z,yon,eg=0,s=1):
    d,g=d_g;M=Matrix.Translation((x,y,z))@Matrix.Rotation(yon,4,'Z')@Matrix.Rotation(eg,4,'Y')@Matrix.Scale(s,4);kop(d,M)
    for c0,r,sg,e,mi in g:kaydet(M,lambda:kure((c0.x,c0.y+sg*e*.8,c0.z),r,bz if mi==1 else sy_,8))
def r_mavi(u,v):
    c=(.03,.16,.80);
    if u>.86:c=(.98,.80,.08)
    if .22<u<.80 and .52<v<.80:c=(.01,.015,.06)
    return c
def r_tur(u,v):
    d=min(abs(u-.24),abs(u-.54),abs(u-.83));c=(.98,.36,.02)
    if d<.052:c=(.97,.95,.90)
    elif d<.066:c=(.02,.01,.01)
    return c
def r_sari(u,v):return (.98,.80-.14*(1-v),.06) if not .10<u<.15 else (.05,.04,.03)
def r_mor(u,v):q=max(0,min(1,(u-.36)/.12));return (.42*(1-q)+.98*q,.08*(1-q)+.76*q,.62*(1-q)+.05*q)
BM=balik('mavi',.24,.24,r_mavi);BT=balik('tur',.17,.22,r_tur);BS=balik('sari',.13,.30,r_sari);BR=balik('mor',.12,.24,r_mor)
by_(BM,-.98,-.10,1.62,.25,-.12);by_(BM,-1.25,.35,1.38,.05,.05,.9);by_(BM,-.70,.9,2.02,.4,-.1,.9);by_(BT,-.86,-.92,.42,.5,-.15);by_(BT,-1.12,-.98,.33,2.7,.1,.85);by_(BR,.86,.05,1.10,2.9,.1);by_(BR,1.05,.25,.94,2.7,-.1,.9);by_(BR,-1.05,.0,1.02,.3,.1,.9)
for _ in range(34):q=R.gauss(0,1);r=R.gauss(0,1);by_(BS,1.02+q*.34,1.1+R.uniform(-.5,.7),1.92+r*.17+q*.10,2.95+R.gauss(0,.14),R.gauss(.08,.08),R.uniform(.75,1.05))
for _ in range(26):q=R.gauss(0,1);by_(BM,-1.6+q*.7,4.2+R.uniform(-.8,.8),3.1+R.gauss(0,.22)+q*.12,.15+R.gauss(0,.12),0,1.1)
# ---------- kabarcıklar
kb_,nt,b=mat('kbr');b.inputs['Base Color'].default_value=(1,1,1,1);b.inputs['Roughness'].default_value=0;b.inputs['Alpha'].default_value=.22;b.inputs['Emission Color'].default_value=(.6,.95,1,1);lw_=nt.nodes.new('ShaderNodeLayerWeight');lw_.inputs[0].default_value=.35;nt.links.new(ramp(nt,lw_.outputs[1],.45,.95,.0,1.1),b.inputs['Emission Strength']);nt.links.new(ramp(nt,lw_.outputs[1],.35,.95,.05,.85),b.inputs['Alpha'])
for cx,cy,z0,n in((.62,-.30,.55,22),(-1.22,-.55,.55,18),(1.5,.6,1.0,16),(-.75,.8,1.8,14)):
    for i in range(n):t=(i+R.random())/n;kure((cx+.06*math.sin(t*9)+R.gauss(0,.025),cy+R.gauss(0,.03),z0+t*2.2),R.uniform(.006,.021)*(.6+.7*t),kb_,10)
# ---------- ışık huzmeleri
def huzme(i,x,y,w0,w1,ac,gc):
    N=256;yy,xx=np.mgrid[0:N,0:N]/255.;a=np.exp(-((xx-.5)/.20)**2)*np.clip((1-yy)*1.05,0,1)**1.5*np.clip(yy*18,0,1);a*=.75+.25*np.sin(xx*40+i*3);fn='tex/su_h%d.png'%i;cv2.imwrite(fn,np.clip(a*255,0,255).astype(np.uint8));m=bpy.data.materials.new('hz%d'%i);m.use_nodes=True;nt=m.node_tree;out=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0];t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);t.image.colorspace_settings.name='Non-Color';e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.45,.92,1,1);ml=nt.nodes.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=gc;nt.links.new(t.outputs[0],ml.inputs[0]);nt.links.new(ml.outputs[0],e.inputs[1]);tr=nt.nodes.new('ShaderNodeBsdfTransparent');ad=nt.nodes.new('ShaderNodeAddShader');nt.links.new(e.outputs[0],ad.inputs[0]);nt.links.new(tr.outputs[0],ad.inputs[1]);nt.links.new(ad.outputs[0],out.inputs[0]);o=yuzey((x+ac-w1/2,y,.05),(x+ac+w1/2,y,.05),(x+w0/2,y,4.6),(x-w0/2,y,4.6),m,1,1);o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False
for i,(x,y,a,b_,ac,g) in enumerate(((-1.5,1.4,.35,.9,1.0,.30),(-.9,2.4,.5,1.3,1.1,.34),(-.1,1.9,.3,.8,1.2,.30),(.5,3.0,.6,1.5,1.3,.32),(-2.2,2.9,.6,1.3,1.0,.30),(1.4,2.2,.35,.9,1.3,.26),(-1.9,.55,.25,.6,.9,.20),(.3,.7,.2,.6,1.2,.16))):huzme(i,x,y,a,b_,ac,g)
# ---------- su sisi + dış fon
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,4,2.4));o=bpy.context.object;o.scale=(26,22,9);m=bpy.data.materials.new('sis');m.use_nodes=True;nt=m.node_tree;out=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0];[nt.nodes.remove(q) for q in list(nt.nodes) if q.type=='BSDF_PRINCIPLED'];ab=nt.nodes.new('ShaderNodeVolumeAbsorption');ab.inputs[0].default_value=(.55,.86,.93,1);ab.inputs[1].default_value=.17;em=nt.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(.008,.20,.42,1);em.inputs[1].default_value=.045;ad=nt.nodes.new('ShaderNodeAddShader');nt.links.new(ab.outputs[0],ad.inputs[0]);nt.links.new(em.outputs[0],ad.inputs[1]);nt.links.new(ad.outputs[0],out.inputs['Volume']);o.data.materials.append(m);o.visible_shadow=False
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],s.inputs[0]);cr=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(s.outputs[2],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.0;e[0].color=(.02,.20,.34,1);e[1].position=1;e[1].color=(1.6,2.6,2.6,1)
for p,q in((.18,(.06,.42,.58,1)),(.40,(.45,1.25,1.35,1))):x=e.new(p);x.color=q
nt.links.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.72
l=bpy.data.lights.new('g','SUN');l.energy=5.6;l.color=(1,.96,.84);l.angle=math.radians(3);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-2.2,-2.6,5))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
o=alan((-.4,-3.6,2.2),(0,0,.5),2.2,1.6,95,(1,.84,.66));o.visible_glossy=True
cek((.08,-3.55,.86),(.03,.0,.96),42.5,float(os.environ.get('EX','-.15')),4,3.65);sc.view_settings.look='AgX - Medium High Contrast';sc.cycles.volume_bounces=0;sc.cycles.transparent_max_bounces=40
D=oku();D,_=yapistir(D,KS,f,OUT);yaz(D)
