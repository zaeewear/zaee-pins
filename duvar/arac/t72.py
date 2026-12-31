from masa import *
random.seed(726)
duvar('oak_veneer_01',1.0,(.15,.35),.85,.80,.6,kab=.08)
PW=.430;PH=PW*3350/3000;e=kagit('k72',.030,.066,PW,PH,-2.2,.0012,(.004,.007,.003,.009),.0007)
S='high-flyer-desenli-oversize-premium-triko-polo-kazak'
S=[k for k in json.load(open('web/J2.json')) if k.endswith('dis-desenli-oversize-triko-kazak')][0]
RP,RF,RS=(.115,.006,.018),(.62,.58,.50),(.008,.008,.009)
def yumak(x,y,r,col,sd):
    rr=random.Random(sd);m,nt,b=mat('ym%d'%sd);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.4;b.inputs['Specular IOR Level'].default_value=.08;f=noisen(nt,1100,3);nt.links.new(mixc(nt,ramp(nt,f,.3,.7,0,1),tuple(c*.55 for c in col),tuple(min(1,c*1.15) for c in col)),b.inputs['Base Color']);bumps(nt,b,[(f,.8,.0008)]);P=[]
    for g in range(26):
        ax=Vector((rr.gauss(0,1),rr.gauss(0,1),rr.gauss(0,1))).normalized();e1=ax.orthogonal().normalized();e2=ax.cross(e1);n=rr.randint(7,13);c0=rr.uniform(-.45,.45);R1=r*(.90+.10*g/25)
        for j in range(n):
            o0=c0+(j-n/2)*.078+rr.uniform(-.012,.012);sk=rr.uniform(-.05,.05)
            for s in range(40):a=2*math.pi*s/40;o=o0+.078*s/40+sk*math.sin(a);P.append((e1*math.cos(a)+e2*math.sin(a))*math.cos(o)*R1+ax*math.sin(o)*R1)
    cu=bpy.data.curves.new('y','CURVE');cu.dimensions='3D';cu.bevel_depth=.00165;cu.bevel_resolution=3;sp=cu.splines.new('POLY');sp.points.add(len(P)-1)
    for p,q in zip(sp.points,P):p.co=(q.x+x,q.y+y,q.z*.95+r*.95+.001,1)
    sp.use_smooth=True;cu.materials.append(m);sc.collection.objects.link(bpy.data.objects.new('y',cu));bpy.ops.mesh.primitive_uv_sphere_add(radius=r*.89,location=(x,y,r*.95+.001));bpy.context.object.data.materials.append(m)
yumak(-.262,.150,.047,RP,3);yumak(-.255,.045,.040,RF,5);yumak(.255,-.265,.043,RS,8);yumak(-.268,-.300,.041,RP,11)
orgu('s1',S,3,(.30,.40,.52,.56),.030,-.268,.105,.084,7,.0016);orgu('s2',S,4,(.50,.56,.72,.72),.128,-.258,.098,.084,-6,.0030)
a=simple('sis',(.52,.32,.15),.35,0,Coat_Weight=.4);u=simple('sisu',(.115,.006,.018),.25,0,Coat_Weight=.6)
for i,(x,y,r_) in enumerate(((-.225,-.262,-6),(-.222,-.236,-15))):yerles([boru([(0,.0028),(.215,.0028),(.226,.0004)],a,30),boru([(-.008,.0030),(-.0075,.0058),(-.001,.0058),(0,.0030)],u,40)],x,y,.0032,r_)
makas(-.232,-.085,64,z=.0008,L=.105)
area((-.95,.70,.60),(0,0,0),.40,.6,23,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.45,1.0)
cek2(e,'k72f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.20')),f=10)
