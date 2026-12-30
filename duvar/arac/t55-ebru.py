from masa import *
random.seed(455);R=random.Random(55);rng=np.random.default_rng(55)
duvar('concrete_floor_worn_001',1.4,(.2,.6),.45,1.05,.5,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k55',.002,.197,PW,PH,-1.1,.0010,(.0,.006,.0,.0),.0005)
def resim(n,ro=.35,ka=0.,kr=.03,ior=1.33):
    m,nt,b=mat(n);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{os.getcwd()}/tex/{n}.png');t.interpolation='Cubic';t.extension='EXTEND';uv=nt.nodes.new('ShaderNodeUVMap');nt.links.new(uv.outputs[0],t.inputs[0]);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=ro;b.inputs['Coat Weight'].default_value=ka;b.inputs['Coat Roughness'].default_value=kr;b.inputs['Coat IOR'].default_value=ior;return m,nt,b
def yuzey(m,w,h,zf,nx=160,ny=130):
    X,Y=np.meshgrid(np.linspace(-w/2,w/2,nx),np.linspace(-h/2,h/2,ny));Z=zf(X,Y);V=np.c_[X.ravel(),Y.ravel(),Z.ravel()];I=np.arange(nx*ny).reshape(ny,nx);F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4);me=bpy.data.meshes.new('yuzey');me.from_pydata(V.tolist(),[],F.tolist());uv=me.uv_layers.new(name='UVMap');vi=F.ravel();uv.data.foreach_set('uv',np.c_[V[vi,0]/w+.5,V[vi,1]/h+.5].astype('f4').ravel());me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(F));me.update();o=bpy.data.objects.new('yuzey',me);sc.collection.objects.link(o);return o
# --- galvaniz ebru teknesi
bas=set(sc.objects);TW,TH=.262,.214;ZS=.0200
ga,nt,b=mat('galvaniz');nn=noisen(nt,55,7);nt.links.new(mixc(nt,nn,(.36,.37,.38),(.58,.59,.60)),b.inputs['Base Color']);b.inputs['Metallic'].default_value=1;nt.links.new(ramp(nt,nn,.3,.7,.24,.42),b.inputs['Roughness']);bumps(nt,b,[(noisen(nt,300,3),.12,.0002)])
def cerceve(w,h,z0,z1,t,m):
    for s in(-1,1):box(-w/2-t,w/2+t,s*(h/2+t/2)-t/2,s*(h/2+t/2)+t/2,z0,z1,m,.0005);box(s*(w/2+t/2)-t/2,s*(w/2+t/2)+t/2,-h/2,h/2,z0,z1,m,.0005)
cerceve(TW,TH,0,.0295,.0016,ga)
# kıvrık ağız
def yuvar(w,h,r):
    P=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(13):a=math.radians(a0+i*7.5);P.append((cx+r*math.cos(a),cy+r*math.sin(a),.0295))
    return P+P[:2]
strand(yuvar(TW+.0042,TH+.0042,.004),.0024,ga)
box(-TW/2,TW/2,-TH/2,TH/2,0,.002,ga,.0001)
SU,nt,b=resim('k55e',.55,1.0,.015,1.27);bumps(nt,b,[(noisen(nt,26,2),.05,.0015)])
def men(X,Y):
    d=np.minimum(TW/2-abs(X),TH/2-abs(Y));return ZS+.0011*np.exp(-np.maximum(d,0)/.0016)+.00006*np.sin(X*70+1)*np.sin(Y*60)
yuzey(SU,TW,TH,men,420,340)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],-.066,-.064,.0006,1.4)
# --- kurumaya bırakılmış ebru kâğıdı
KA,nt,b=resim('k55d',.62);bumps(nt,b,[(noisen(nt,900,4),.25,.0003)])
def kvr(X,Y):
    u,v=X/.150+.5,Y/.115+.5;return .0012+.0009*(1+np.sin(u*5.1+v*2.2)*np.sin(v*4.4+.8))+.013*np.maximum(0,u+v-1.55)**2/.2+.006*np.maximum(0,.45-u-v)**2/.2
o=yuzey(KA,.150,.115,kvr);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.00028;q.offset=-1;yerles([o],.158,-.158,.0006,-5)
# --- boya kavanozları
REN=[(.0085,.0085,.011),(.010,.018,.055),(.150,.010,.024),(.020,.095,.115),(.40,.23,.045),(.135,.180,.290),(.300,.205,.140)]
def boya(n,c):
    m,nt,b=mat(n);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=.38;b.inputs['Coat Weight'].default_value=.55;b.inputs['Coat Roughness'].default_value=.04;bumps(nt,b,[(noisen(nt,38,2),.10,.0012)]);return m
BO=[boya('b%d'%i,c) for i,c in enumerate(REN)]
por=simple('porselen',(.78,.77,.74),.14,0,Coat_Weight=.5)
def kap(x,y,r,k):
    lathe([(.0002,0),(r*.80,0),(r*.86,.0012),(r*.97,.012),(r,.0170),(r*.985,.0176),(r*.945,.0170),(r*.92,.012),(r*.90,.009)],x,y,.0006,por,96)
    P=[(r*.935,.0132),(r*.915,.0124),(r*.87,.0121)]+[(r*q,.0121) for q in np.linspace(.8,.02,14)]+[(.0001,.0121)];lathe(P,x,y,.0006,BO[k],96)
    for _ in range(R.randint(1,3)):
        a=R.uniform(0,6.28);n=30;V=[(0,0,.0004)]+[(R.uniform(.0008,.0011)*math.cos(t)*1.3,.0010*math.sin(t),.0) for t in np.linspace(0,6.283,n)[:-1]];o=obj('dam',V,[(0,1+i,1+(i+1)%(n-1)) for i in range(n-1)],BO[k]);yerles([o],x+(r+R.uniform(.003,.009))*math.cos(a),y+(r+R.uniform(.003,.009))*math.sin(a),.0012,R.uniform(0,360))
for x,y,r,k in((.118,.056,.0195,1),(.164,.060,.0195,2),(.210,.054,.0195,3),(.114,.008,.0195,0),(.160,.012,.0195,4),(.206,.006,.0195,5),(.134,-.040,.0195,6)):kap(x,y,r,k)
# --- gül dalı saplı at kılı fırçalar
dal,nt,b=mat('dal');cr=noisen(nt,90,7,.35,5);nt.links.new(mixc(nt,cr,(.085,.038,.018),(.25,.135,.065)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;bumps(nt,b,[(cr,.6,.0009)])
ip=simple('ip',(.60,.55,.46),.9);kil=simple('kil',(.018,.012,.010),.45)
def firca(x,y,rot,k,L=.135,r=.0029):
    bas=set(sc.objects);n=60;P=[];f=R.uniform(0,9)
    for i in range(n+1):
        t=i/n;P.append((t*L,.0022*math.sin(t*4+f)+.0010*math.sin(t*11+f),r+.0012+.0006*math.sin(t*7+f)))
    cu=bpy.data.curves.new('dal','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=6;cu.use_fill_caps=True;sp=cu.splines.new('POLY');sp.points.add(n)
    for q,p in zip(sp.points,P):q.co=(*p,1)
    bg=[R.uniform(.15,.9) for _ in range(4)]
    for i,q in enumerate(sp.points):q.radius=.88+.20*sum(math.exp(-((i/n-g)/.018)**2) for g in bg)+.05*math.sin(i*.6+f)
    cu.materials.append(dal);sc.collection.objects.link(bpy.data.objects.new('dal',cu))
    y0,z0=P[0][1],P[0][2]
    strand([(.001+.0085*t,y0+(r+.0003)*math.cos(t*2*math.pi*11),z0+(r+.0003)*math.sin(t*2*math.pi*11)) for t in np.linspace(0,1,260)],.00036,ip)
    for m,c,l0,l1 in((kil,520,.020,.026),):
        for u in range(2):
            cu=bpy.data.curves.new('kil','CURVE');cu.dimensions='3D';cu.bevel_depth=.00016;cu.bevel_resolution=1
            for _ in range(c//2 if u else c):
                a=R.uniform(0,6.28);q=math.sqrt(R.random());yy,zz=q*math.cos(a),q*math.sin(a);l=R.uniform(l0,l1)*(1-.18*q);sp=cu.splines.new('POLY');sp.points.add(5)
                s0=0 if not u else .58
                for j,pt in enumerate(sp.points):
                    t=s0+(1-s0)*j/5;w=r*(.9+1.15*math.sin(math.pi*min(1,t*.95))**1.1*(1-.35*t));pt.co=(.002-l*t*1.05,y0+yy*w+R.gauss(0,.00012)*t,max(.0004,z0+zz*w*.85-.0008*t),1)
            cu.materials.append(kil if not u else BO[k]);sc.collection.objects.link(bpy.data.objects.new('kil',cu))
    bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],x,y,.0006,rot)
firca(-.150,-.214,3,1);firca(-.128,-.236,-4,2,.142,.0026)
# --- biz
ce=simple('celik',(.66,.66,.68),.2,1);ah,nt,b=mat('sap');nt.links.new(mixc(nt,noisen(nt,70,7,.3,6),(.30,.16,.07),(.52,.32,.16)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.4
o=boru([(0,.0002),(.0006,.0036),(.006,.0052),(.024,.0046),(.044,.0034),(.048,.0030),(.0482,.0002)],ah,40);p=boru([(.047,.0010),(.080,.0008),(.104,.0002)],ce,16);yerles([o,p],.030,-.236,.0056,14)
# --- masaya sıçrayan boya
for _ in range(80):
    x,y=(R.uniform(-.24,.24),R.uniform(-.26,.09));r=abs(R.gauss(0,.0007))+.0003
    if abs(x+.066)<.138 and abs(y+.064)<.114 or abs(x-.158)<.082 and abs(y+.158)<.066 or R.random()<.35:continue
    o=lathe([(.0001,.0003),(r*.6,.00026),(r,.0)],x,y,.0009,BO[R.randrange(7)],16)
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k55f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.04')),f=10)
