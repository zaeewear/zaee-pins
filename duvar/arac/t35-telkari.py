from masa import *
random.seed(435);R=random.Random(35)
duvar('plastered_wall_04',1.2,(.2,.3),.8,.70,.5,kab=.05)
PW=.288;PH=PW*3250/2700;e=kagit('k35',-.108,.140,PW,PH,1.6,.0010,(.0,.007,.0,.0),.0005)
gum=simple('gumus',(.66,.66,.66),.13,1);alt=simple('altin',(.80,.50,.16),.14,1);bakr=simple('bakir',(.74,.36,.20),.22,1);koy=simple('oksit',(.30,.30,.31),.32,1)
# --- kuyumcu pedi
PX,PY,RO=.066,-.166,-5
kad,nt,b=mat('kadife');b.inputs['Base Color'].default_value=(.012,.013,.020,1);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.35;b.inputs['Sheen Tint'].default_value=(.35,.38,.55,1);bumps(nt,b,[(noisen(nt,900,4),.5,.0003)])
der=simple('deri',(.050,.022,.012),.45,0,Coat_Weight=.2)
bas=set(sc.objects);box(-.176,.176,-.135,.135,0,.0085,der,.0035);box(-.167,.167,-.126,.126,.0060,.0100,kad,.0020)
U=.298e-3;Z0=.0101
F=[((70,470),(228,226),52,-.10),((85,455),(468,192),66,.10),((95,470),(388,318),48,.08),((100,490),(378,383),46,.07),((100,510),(342,450),42,.06),((95,535),(287,522),38,.04),((85,560),(264,606),38,-.03),((80,580),(234,642),34,-.05),((75,590),(215,707),36,-.06),((68,600),(184,767),36,-.06),((60,605),(153,827),34,-.05),((52,610),(116,877),36,-.03),((42,600),(66,817),32,.0)]
def tup(ts,p0,p1,w,k):
    p0,p1=np.array(p0,float),np.array(p1,float);d=p1-p0;L=np.linalg.norm(d);n=np.array([-d[1],d[0]])/L;c=(p0+p1)/2+n*k*L
    C=np.array([(1-t)**2*p0+2*t*(1-t)*c+t*t*p1 for t in ts]);D=np.array([2*(1-t)*(c-p0)+2*t*(p1-c) for t in ts]);D/=np.linalg.norm(D,axis=1)[:,None];N_=np.c_[-D[:,1],D[:,0]]
    e_=w/2/L*1.0;s=np.clip(ts/.62,0,1);hw=w/2*(.16+.84*s*s*(3-2*s));ucu=ts>1-e_;hw[ucu]=w/2*np.sqrt(np.clip(1-((ts[ucu]-(1-e_))/e_)**2,0,1));return C,N_,hw,L
def dunya(P,sx):return [(sx*p[0]*U,-(p[1]-532)*U,0) for p in P]
def esit(P,n):
    P=np.array(P);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];s=np.linspace(0,d[-1],n);return np.c_[[np.interp(s,d,P[:,i]) for i in range(P.shape[1])]].T,d[-1]
def burgu(P,z,m,r=.00042,adim=.0026):
    # iki telin burgusu
    _,L=esit(P,10);n=int(L/adim*9);Q,_=esit(P,n);T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-12;N_=np.c_[-T[:,1],T[:,0]]
    for f in(0,math.pi):
        a=np.arange(n)/9*2*math.pi+f;strand([(q[0]+N_[i,0]*r*math.cos(a[i]),q[1]+N_[i,1]*r*math.cos(a[i]),z+r*1.9+r*math.sin(a[i])) for i,q in enumerate(Q)],r,m)
def tel(P,z,m,r=.00034):strand([(p[0],p[1],z+r) for p in P],r,m)
def sarmal(cx,cy,ro,yon,f0,tur=2.6,n=60):
    P=[]
    for i in range(n):t=i/(n-1);a=f0+yon*t*tur*2*math.pi;r=ro*(1-.90*t);P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return P
for sx in(-1,1):
    for i,(p0,p1,w,k) in enumerate(F):
        ts=np.r_[np.linspace(0,.9,60),np.linspace(.9,1,40)[1:]];C,N_,hw,L=tup(ts,p0,p1,w,k);z=Z0+.00035*(i%2)+.0002*(i%3)
        kon=np.r_[C+N_*hw[:,None],(C-N_*hw[:,None])[::-1]];kon=np.r_[kon,kon[:1]];tam=sx<0 or i<5
        burgu(np.array(dunya(kon,sx))[:,:2],z,gum if i%4 else alt)
        if not tam:continue
        hw2=np.maximum(hw-4.6,1.5);ic=np.r_[C+N_*hw2[:,None],(C-N_*hw2[:,None])[::-1]][8:-8];tel(dunya(ic,sx),z,gum if i%3 else alt,.00030)
        m2=(alt,gum,gum,alt,gum)[i%5];t=.99;yon=1
        while t>.16:
            c,n_,h_,_=tup(np.array([t]),p0,p1,w,k);r=max(1.6,min(np.interp(t,ts,hw2)*.92-1,9.5))
            t-=r/L;c,n_,h_,_=tup(np.array([t]),p0,p1,w,k);r=min(r,max(1.6,np.interp(t,ts,hw2)-1.4));w2=np.interp(t,ts,hw2)
            off=[0] if w2<15 else [-w2*.5,w2*.5]
            for q in off:
                rr=r if len(off)==1 else w2*.48;P=sarmal(c[0,0]+n_[0,0]*q,c[0,1]+n_[0,1]*q,rr,yon*(1 if q<=0 else -1),R.uniform(0,6.28),2.6 if rr>5 else 1.6,54);tel(dunya(P,sx),z,m2)
            t-=(r if len(off)==1 else w2*.48)/L*1.0;yon=-yon
        # uçta güherse
        q=dunya([C[-1]-(C[-1]-C[-8])*.0],sx)[0];bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=14,radius=.0011,location=(q[0],q[1],z+.0010));o=bpy.context.object;o.data.materials.append(gum);bpy.ops.object.shade_smooth()
    G_=[(74,470),(84,505),(76,545),(48,580),(34,625),(36,680)]
    burgu(np.array(dunya(esit(np.array(G_,float),40)[0],sx))[:,:2],Z0+.0011,alt,.00055,.0034)
    for j in range(13):
        q=esit(np.array(G_,float),13)[0][j];q=dunya([q+np.array([7,0])],sx)[0];bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=14,radius=.0013-.00004*j,location=(q[0],q[1],Z0+.0024));o=bpy.context.object;o.data.materials.append(gum);bpy.ops.object.shade_smooth()
# yarım kanadın bekleyen sarmalları
for j in range(9):
    x,y=(.112+R.uniform(-.002,.046),-.072-R.uniform(-.005,.042));tel([(p[0],p[1],0) for p in sarmal(x,y,.0042,R.choice((-1,1)),R.uniform(0,6),2.6)],Z0,R.choice((gum,alt)))
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],PX,PY,.0004,RO)
# --- tel kangalları
def kangal(x,y,ro,m,n,r=.0005):
    P=[]
    for i in range(n*60):
        a=i/60*2*math.pi;q=ro+.0022*math.sin(a*.137+x*90)+.0012*math.sin(a*.41);P.append((x+q*math.cos(a),y+q*math.sin(a)*(1+.02*math.sin(a*.09)),.0012+.0026*(.5+.5*math.sin(a*.21+1))))
    q=P[-1]
    for i in range(30):P.append((q[0]+.0010*i,q[1]+.0009*i-.00002*i*i,max(.0009,q[2]-.0001*i)))
    strand(P,r,m)
kangal(.108,.262,.027,gum,11);kangal(.196,.232,.023,alt,10);kangal(.118,.186,.018,bakr,9)
kase(.196,.150,.0004,r=.024,h=.011)
for i in range(130):
    a,q=R.uniform(0,6.28),.0165*R.random()**.5;bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=R.uniform(.0010,.0016),location=(.196+q*math.cos(a),.150+q*math.sin(a),.0050+R.uniform(0,.0022)));o=bpy.context.object;o.data.materials.append(gum if R.random()<.75 else alt);bpy.ops.object.shade_smooth()
cimbiz(-.192,-.270,97,.0004,L=.135)
area((-.95,.70,.55),(0,0,0),.40,.6,24,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.2,(1,.97,.93),False);isik('photo_studio_loft_hall',.55,1.0)
cek2(e,'k35f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
