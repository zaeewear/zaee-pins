from masa import *
random.seed(452);R=random.Random(52);rng=np.random.default_rng(52)
duvar('beige_wall_001',1.4,(.1,.2),.6,.92,.5,kab=.06)
PW=.440;PH=PW*1650/3800;e=kagit('k52',-.004,.197,PW,PH,1.2,.0010,(.0,.0,.0,.006),.0005)
BX,BY,BR=-.066,-.068,-1.8
def tuymat(n,a,b_,sap=False):
    m,nt,b=mat(n);nn=noisen(nt,70,5);vc=nt.nodes.new('ShaderNodeAttribute');vc.attribute_name='tel';mm=nt.nodes.new('ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=0 if sap else 1;nt.links.new(mixc(nt,nn,a,b_),mm.inputs[6]);nt.links.new(vc.outputs['Color'],mm.inputs[7]);nt.links.new(mm.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42 if not sap else .3
    b.inputs['Sheen Weight'].default_value=.12 if not sap else 0;b.inputs['Sheen Roughness'].default_value=.35
    if not sap:b.inputs['Transmission Weight'].default_value=0;b.inputs['Subsurface Weight'].default_value=.0
    return m
PM=[tuymat('t0',(.56,.150,.185),(.72,.27,.29)),tuymat('t1',(.50,.120,.180),(.66,.22,.28)),tuymat('t2',(.62,.22,.22),(.78,.36,.33)),tuymat('t3',(.50,.170,.27),(.66,.30,.40))]
SP=tuymat('sap',(.80,.62,.58),(.88,.74,.68),True)
def egri(b,m,t,n):
    b,m,t=map(np.array,(b,m,t));c=2*m-.5*(b+t);u=np.linspace(0,1,n)[:,None];return (1-u)**2*b+2*u*(1-u)*c+u*u*t
def tuy(b,m,t,w,z,mt,kub=.0010,hav=.16,kalk=.0012,yuv=False,sik=1.0,cik=0):
    # b: sap ucu, m: orta, t: uç (metre); w: en
    n=60;P=egri(b,m,t,n);d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-12;L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum();N=np.c_[-d[:,1],d[:,0]];U=np.linspace(0,1,n)
    zz=lambda u:z+kalk*(u**3)+.0004
    V=[];F=[];CL=[]
    for s in(-1,1):
        k=int(L/.00054*sik);bo=np.linspace(hav*.25,.985,k)+rng.normal(0,.0008,k);kay=0;acik=0
        yar=[(R.uniform(.35,.9),R.uniform(.012,.03)) for _ in range(R.choice((0,1,1,2)))]
        asi=R.uniform(.85,1.12)
        for j in range(k):
            u0=float(np.clip(bo[j],0,.992));tb=u0<hav
            prof=(min(1,(u0-.02)/.16)**.6 if u0>.02 else .1)*((1-((u0-.45)/.55)**(3.2 if yuv else 2.3)) if u0>.45 else 1);prof=max(prof,.06)
            hw=w/2*prof*asi*(1+rng.normal(0,.025));an=.62 if not tb else rng.uniform(.5,1.35)
            if tb:hw*=rng.uniform(.6,1.15)
            for yu,yg in yar:
                if abs(u0-yu)<yg:an+=.55*(1 if u0<yu else -1)*(1-abs(u0-yu)/yg)
            ub=hw/math.tan(max(.25,an)) if an<1.5 else 0;ub=min(ub,(1-u0)*L*.72);ns=7;ww=L/k*(.54 if not tb else .28);ku=rng.normal(0,.25) if tb else 0;pr=[]
            for q in range(ns+1):
                v=q/ns;u=min(1.0,u0+(ub/L)*(v**1.35));xk=np.interp(u,U,P[:,0]);yk=np.interp(u,U,P[:,1]);nx=np.interp(u,U,N[:,0]);ny=np.interp(u,U,N[:,1]);yv=s*hw*v+(ku*hw*v*v if tb else 0)
                pr.append((xk+nx*yv,yk+ny*yv,zz(u)+kub*(1-v*v)*prof+(rng.uniform(0,.0007)*v if tb else 0)))
            pr=np.array(pr);t_=np.gradient(pr[:,:2],axis=0);t_/=np.linalg.norm(t_,axis=1)[:,None]+1e-12;nn=np.c_[-t_[:,1],t_[:,0]];i0=len(V)
            for q in range(ns+1):
                wq=ww*(1 if q<ns else .25)
                V.append((pr[q,0]-nn[q,0]*wq,pr[q,1]-nn[q,1]*wq,pr[q,2]));V.append((pr[q,0]+nn[q,0]*wq,pr[q,1]+nn[q,1]*wq,pr[q,2]+.00020))
            CL+=[float(rng.uniform(.62,1.12)*(1.25 if tb else 1))]*(2*ns+2)
            F+=[(i0+2*q,i0+2*q+2,i0+2*q+3,i0+2*q+1) for q in range(ns)]
    o=[obj('tuy',V,F,mt,smooth=False)];at=o[0].data.color_attributes.new('tel','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.repeat(np.array(CL),4).reshape(-1,4).astype('f4').ravel())
    r0=.00016+w*.016;V=[];F=[];sg=7;b2=P[0]-(P[1]-P[0])/np.linalg.norm(P[1]-P[0])*max(cik,.0004);Q=np.r_[b2[None],P];uu=np.r_[0,U]
    for i in range(len(Q)):
        r=r0*(1-.9*uu[i]);nx=N[max(0,i-1)]
        for k in range(sg):a=2*math.pi*k/sg;V.append((Q[i,0]+nx[0]*r*math.cos(a),Q[i,1]+nx[1]*r*math.cos(a),zz(uu[i])+kub+r*.4+r*math.sin(a)))
    F=[(i*sg+k,i*sg+(k+1)%sg,(i+1)*sg+(k+1)%sg,(i+1)*sg+k) for i in range(len(Q)-1) for k in range(sg)];o.append(obj('sap',V,F,SP));return o
# --- siyah pano (tişörtün siyahı)
bas=set(sc.objects)
bk,nt,b=mat('pano');b.inputs['Base Color'].default_value=(.0085,.0085,.009,1);b.inputs['Roughness'].default_value=.75;bumps(nt,b,[(noisen(nt,900,4),.35,.0004)])
box(-.127,.127,-.131,.131,0,.0035,bk,.0006)
# --- baskıdaki tüylerin yeri (sol kanat), uçtan omza doğru üst üste
K=[((165,545),(160,690),(126,800),40,0),((192,545),(196,690),(172,806),40,0),((118,505),(123,610),(101,694),34,0),
 ((150,415),(182,590),(252,686),46,1),((172,385),(192,530),(257,612),46,1),((136,390),(142,520),(178,640),36,1),((106,380),(110,500),(121,590),34,1),
 ((112,70),(63,200),(43,316),36,2),((126,72),(78,240),(60,392),40,2),((136,70),(90,300),(84,514),46,2),((150,46),(116,270),(134,470),52,3),((166,46),(142,280),(182,486),54,3),((184,100),(187,320),(226,486),50,3),((204,120),(218,300),(249,443),44,3),
 ((160,22),(98,110),(66,204),38,4),((222,175),(245,290),(285,390),38,4),((250,190),(275,290),(317,368),36,4),((280,200),(295,270),(312,344),32,4),((308,208),(322,270),(343,328),32,4),((338,210),(350,265),(360,324),30,4),
 ((332,205),(330,155),(346,108),26,3),((350,205),(358,160),(380,105),27,3),((372,205),(376,180),(390,146),25,3)]
sc_=.000292;X0,Y0=410,404
def pt(p,ay):return ((p[0]-X0)*sc_*ay,(Y0-p[1])*sc_)
for ay in(1,-1):
    for i,(b_,m_,t_,w_,kt) in enumerate(K):
        j=lambda p,g:(p[0]+R.gauss(0,g),p[1]+R.gauss(0,g))
        tuy(pt(j(b_,2),ay),pt(j(m_,3),ay),pt(j(t_,3),ay),w_*sc_*1.18,.0036+kt*.0011+(i%4)*.00028,R.choice(PM),kub=.0012)
    # omuz örtü tüyleri
    A=np.array([(178,120),(196,150),(216,176),(238,192),(262,206),(288,214),(314,218),(340,220),(366,220)],float)
    for i,p in enumerate(A):
        q=(p[0]+R.gauss(4,3),p[1]+62+R.gauss(0,4));tuy(pt(p,ay),pt(((p[0]+q[0])/2+R.gauss(0,2),(p[1]+q[1])/2),ay),pt(q,ay),42*sc_,.0092+(i%3)*.00035,R.choice(PM),kub=.0012,yuv=True)
    # kol bandı: küçük, tüylü sıra
    C=np.array([(172,96),(176,50),(198,14),(222,36),(244,84),(272,130),(306,164),(346,184),(396,190)],float);tt=np.linspace(0,1,len(C));n=34
    for kat in range(5):
        for i in range(n):
            u=(i+.5*(kat%2)+R.uniform(-.2,.2))/n;u=min(1,max(0,u));x,y=np.interp(u,tt,C[:,0]),np.interp(u,tt,C[:,1]);ucy=np.interp(u,[0,.25,.5,1],[1.62,1.57,1.40,1.35]);al_=np.interp(u,[0,.12,.25,.45,1],[0,.1,1,1,.7]);bo=R.uniform(40,54);yy=y+(4-kat)*13*al_-6;x=x-(4-kat)*3*(1-u)*(u>.3)+R.gauss(0,2)
            q=(x-math.cos(ucy)*bo*.55-3+R.gauss(0,4),yy+math.sin(ucy)*bo);tuy(pt((x,yy),ay),pt(((x+q[0])/2+R.gauss(0,3),(yy+q[1])/2),ay),pt(q,ay),R.uniform(24,30)*sc_,.0106+kat*.0007+(i%3)*.00025,R.choice(PM),kub=.0010,hav=.22,yuv=True)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],BX,BY,.0006,BR)
# --- sağda: tek tek tüyler, simli tabak, makara, cımbız
for (x,y,a,L,w,k) in((.118,.050,62,.090,.017,0),(.146,.034,84,.098,.019,2),(.176,.046,100,.084,.016,3),(.204,.036,118,.094,.018,1),(.124,-.072,20,.052,.013,2),(.158,-.090,-34,.044,.012,3),(.094,-.226,8,.060,.013,0),(-.150,-.232,172,.050,.012,2)):
    a=math.radians(a);dx,dy=math.cos(a)*L/2,math.sin(a)*L/2;kv=R.choice((-1,1))*L*.07;tuy((x+dx,y+dy),(x-math.sin(a)*kv,y+math.cos(a)*kv),(x-dx,y-dy),w,.0012,PM[k],kub=.0016,hav=.24,kalk=.003,cik=L*.11)
kase(.200,-.056,.0006,.030,.012)
sm=[simple('sim%d'%i,c,.18,.85) for i,c in enumerate(((.85,.45,.48),(.80,.52,.62),(.92,.66,.58)))]
def sim(n,f,m):
    V=[];F=[]
    for i in range(n):
        x,y,z=f();a=rng.uniform(0,6.28);r=rng.uniform(.00035,.0006);t1,t2=rng.normal(0,.35,2);i0=len(V)
        for k in range(6):dx,dy=r*math.cos(a+k*1.0472),r*math.sin(a+k*1.0472);V.append((x+dx,y+dy,z+dx*t1+dy*t2))
        F.append(tuple(range(i0,i0+6)))
    obj('sim',V,F,m,smooth=False)
def tab():
    r=.0255*math.sqrt(rng.uniform());a=rng.uniform(0,6.28);return .200+r*math.cos(a),-.056+r*math.sin(a),.0062+.0032*(1-(r/.0255)**2)+rng.uniform(0,.0006)
def sac():return .168+rng.normal(0,.020),-.080+rng.normal(0,.012),.0011
for m in sm:sim(3600,tab,m);sim(90,sac,m)
makara(.200,-.150,(.52,.15,.18),20)
cimbiz(.105,-.168,-38,.0008,.115)
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k52f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
