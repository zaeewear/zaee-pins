from masa import *
from mathutils import Matrix
random.seed(418)
duvar('plywood',1.3,(.1,.3),.85,1.0,.5,kab=.08)
kesimmati(-.02,.05,.60,.62,-1.5,z=.0008)
e2=kagit('k18s',.168,.165,.222,.222*2300/1700,-4.2,.0044,(.004,.004,.006,.002),.0006)
PW=.330;PH=PW*3200/2500;e=kagit('k18',-.092,.060,PW,PH,2.2,.0068,(0,.008,.005,.012),.0009)
kr=simple('krom',(.80,.80,.82),.16,1)
def kolon(n,c):
    m,nt,b=mat('ko'+n);b.inputs['Base Color'].default_value=(*[(v/255)**2.2 for v in c],1);b.inputs['Roughness'].default_value=.72;b.inputs['Sheen Weight'].default_value=.25
    tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');nt.links.new(tc.outputs['UV'],mp.inputs[0]);w=nt.nodes.new('ShaderNodeTexBrick') if 0 else nt.nodes.new('ShaderNodeTexChecker');w.inputs['Scale'].default_value=1;nt.links.new(mp.outputs[0],w.inputs[0]);mp.inputs['Scale'].default_value=(900,20,1);bumps(nt,b,[(w.outputs[1],.9,.0004),(noisen(nt,1600,2),.3,.0002)]);return m
def serit(P,w,z,m,t=.0014):
    # düz yatan dokuma askı: P (x,y,yükseklik)
    P=np.array(P,'f4');n=220;tt=np.linspace(0,len(P)-1,n)
    def cr(t):
        i=int(min(t,len(P)-1.0001));u=t-i;p=[P[max(0,min(len(P)-1,i+k))] for k in(-1,0,1,2)];return .5*(2*p[1]+(p[2]-p[0])*u+(2*p[0]-5*p[1]+4*p[2]-p[3])*u*u+(3*p[1]-p[0]-3*p[2]+p[3])*u**3)
    Q=np.array([cr(v) for v in tt]);T=np.gradient(Q[:,:2],axis=0);T/=np.linalg.norm(T,axis=1)[:,None];s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q[:,:2],axis=0),axis=1))];v=[];uv=[];K=8
    for i in range(n):
        for j in range(K+1):o=(j/K-.5)*w;v.append((Q[i,0]-T[i,1]*o,Q[i,1]+T[i,0]*o,z+Q[i,2]));uv.append((s[i],j/K))
    e=obj('ser',v,[(i*(K+1)+j,(i+1)*(K+1)+j,(i+1)*(K+1)+j+1,i*(K+1)+j+1) for i in range(n-1) for j in range(K)],m,uv);q=e.modifiers.new('s','SOLIDIFY');q.thickness=t;q.offset=1;return e
def rulo(x,y,m,w=.025,r0=.007,tur=8,t=.0015,a0=0,kuy=.05):
    # kenarı üstte duran sarılı kolon
    v=[];uv=[];N=tur*70;s=0;px=None
    for i in range(N+24):
        if i<=N:a=a0+i/70*2*math.pi;r=r0+t*1.12*i/70;p=(x+r*math.cos(a),y+r*math.sin(a));
        else:d=(-math.sin(a),math.cos(a));p=(px[0]+d[0]*kuy/24+math.cos(a)*.0006,px[1]+d[1]*kuy/24+math.sin(a)*.0006)
        if px:s+=math.dist(p,px)
        px=p
        for j in range(3):v.append((*p,.0010+w*j/2));uv.append((s,j/2))
    e=obj('rulo',v,[(3*i+j,3*i+3+j,3*i+4+j,3*i+1+j) for i in range(N+23) for j in range(2)],m,uv);q=e.modifiers.new('s','SOLIDIFY');q.thickness=t;q.offset=0;q=e.modifiers.new('b','BEVEL');q.width=.0003;q.segments=2;return e
PE=kolon('p',(236,140,172));SI=kolon('s',(30,30,32));GR_=kolon('g',(142,130,139))
rulo(-.205,-.268,PE,tur=9,a0=.6,kuy=.05);rulo(-.105,-.290,SI,tur=8,a0=2.2,kuy=.045)
serit([(.300,-.075,0),(.225,-.105,0),(.140,-.085,0),(.060,-.215,0) if 0 else (.110,-.150,0),(.150,-.215,0),(.235,-.235,0),(.31,-.215,0)],.025,.0012,PE) if 0 else None
serit([(.330,-.120,0),(.250,-.112,0),(.165,-.128,0),(.120,-.150,0)],.025,.0042,PE)
serit([(.330,-.175,0),(.250,-.168,0),(.185,-.178,0),(.135,-.200,0)],.025,.0042,SI)
def halka(x,y,rot,w=.030,h=.020,r=.0017):
    P=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)];Q=[];k=.004
    for i,(a,b) in enumerate(P):
        cx,cy=a-math.copysign(k,a),b-math.copysign(k,b);s0=[180,270,0,90][i]
        for j in range(9):t=math.radians(s0+90*j/8);Q.append((cx+k*math.cos(t),cy+k*math.sin(t)))
    v=[];n=len(Q);S=16
    for i in range(n):
        q0,q1=Q[i-1],Q[(i+1)%n];tx,ty=q1[0]-q0[0],q1[1]-q0[1];l=math.hypot(tx,ty);nx,ny=ty/l,-tx/l
        for j in range(S):a=2*math.pi*j/S;v.append((Q[i][0]+nx*r*math.cos(a),Q[i][1]+ny*r*math.cos(a),r*math.sin(a)))
    o=obj('halka',v,[(i*S+j,((i+1)%n)*S+j,((i+1)%n)*S+(j+1)%S,i*S+(j+1)%S) for i in range(n) for j in range(S)],kr);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));o.matrix_world=Matrix.Translation((x,y,.0006+r))@Matrix.Rotation(math.radians(rot),4,'Z')
halka(.010,-.262,12);halka(.052,-.292,-32);halka(.018,-.318,80,w=.026)
makara(.108,-.262,(.80,.27,.42),38,True,z=.0004);makas(.235,-.292,20,z=.0006,L=.110)
area((-.95,.70,.60),(0,0,0),.40,.6,25,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.45,1.0)
cek2(*((e2,'k18sf') if os.environ.get('IKI') else (e,'k18f')),(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.30')),f=10)
