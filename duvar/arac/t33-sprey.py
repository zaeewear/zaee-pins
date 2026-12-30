from masa import *
from mathutils import Matrix
random.seed(433)
duvar('concrete_wall_004',1.3,(.2,.3),.62,1.0,.5,kab=.07)
AR=2565/2955
PW=.300;PH=PW*2900/2700;e=kagit('k33',-.104,.150,PW,PH,1.7,.0010,(.0,.007,.0,.0),.0005)
def tasima(fn,alfa=False):
    m,nt,b=mat(fn);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('tex/'+fn+'.png'));return m,nt,b,t
def duz(m,w,h,zf,n=90):
    nx=n;ny=int(n*h/w);V=[];uv=[]
    for i in range(ny+1):
        for j in range(nx+1):x,y=(j/nx-.5)*w,(i/ny-.5)*h;V.append((x,y,zf(x,y)));uv.append((j/nx,i/ny))
    F=[(i*(nx+1)+j,i*(nx+1)+j+1,(i+1)*(nx+1)+j+1,(i+1)*(nx+1)+j) for i in range(ny) for j in range(nx)];me=bpy.data.meshes.new('d');me.from_pydata(V,[],F);ul=me.uv_layers.new()
    for l in me.loops:ul.data[l.index].uv=uv[l.vertex_index]
    me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.materials.append(m);o=bpy.data.objects.new('d',me);sc.collection.objects.link(o);return o
# --- siyah kumaş, üstünde sprey baskı
import json
WK=.262;HK=WK*W_H if False else .262*float(open('tex/k33ar.txt').read())
m,nt,b,t=tasima('k33p');t.image.colorspace_settings.name='Non-Color';N=nt.nodes;co=N.new('ShaderNodeTexCoord');wv=[]
for d_ in('X','Y'):w=N.new('ShaderNodeTexWave');w.bands_direction=d_;w.inputs['Scale'].default_value=330;w.inputs['Distortion'].default_value=.5;nt.links.new(co.outputs['Object'],w.inputs['Vector']);wv.append(w.outputs['Fac'])
nt.links.new(mixc(nt,t.outputs[0],(.010,.010,.011),(.78,.77,.74)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;b.inputs['Sheen Weight'].default_value=.08;b.inputs['Specular IOR Level'].default_value=.2;bumps(nt,b,[(wv[0],.35,.00022),(wv[1],.35,.00022),(noisen(nt,1400,3),.3,.0002)])
g=random.Random(4);al=[(g.uniform(8,26),g.uniform(-14,14),g.uniform(0,6)) for _ in range(6)]
def kz(x,y):
    d=min(WK/2-abs(x),HK/2-abs(y));return .0028+.0011*sum(math.sin(a*x+b_*y+c) for a,b_,c in al)/2+(.0016*math.exp(-d/.012)*(.5+.5*math.sin(x*42+y*37+1)))
ku=duz(m,WK,HK,kz,140)
for v in ku.data.vertices:
    x,y=v.co.x,v.co.y;v.co.x+=(.0022*math.sin(y*38+1)+.0012*math.sin(y*91+2))*abs(x/(WK/2))**3+.004*(x/(WK/2))*(y/(HK/2))**2;v.co.y+=(.0024*math.sin(x*33+.6)+.0012*math.sin(x*83))*abs(y/(HK/2))**3
g2=random.Random(9);sp_=simple('sacak',(.012,.012,.013),.9)
for kn in range(4):
    for i in range(170):
        u=g2.uniform(-1,1);L_=g2.uniform(.0015,.0065);
        if kn<2:x,y=u*WK/2,(HK/2)*(1 if kn else -1);y+=(.0024*math.sin(x*33+.6)+.0012*math.sin(x*83));dx,dy=g2.uniform(-.0015,.0015),L_*(1 if kn else -1)
        else:y,x=u*HK/2,(WK/2)*(1 if kn==3 else -1);x+=(.0022*math.sin(y*38+1)+.0012*math.sin(y*91+2))+.004*(x/(WK/2))*(y/(HK/2))**2;dy,dx=g2.uniform(-.0015,.0015),L_*(1 if kn==3 else -1)
        cu=bpy.data.curves.new('s','CURVE');cu.dimensions='3D';cu.bevel_depth=.00013;cu.bevel_resolution=0;q=cu.splines.new('POLY');q.points.add(2);c_,s_=math.cos(math.radians(-5)),math.sin(math.radians(-5))
        for p_,(X_,Y_,Z_) in zip(q.points,((x-dx*.3,y-dy*.3,.0022),(x+dx*.5+g2.uniform(-.0006,.0006),y+dy*.5,.0018),(x+dx,y+dy,.0008))):p_.co=(.120+X_*c_-Y_*s_,-.118+X_*s_+Y_*c_,Z_,1)
        cu.materials.append(sp_);sc.collection.objects.link(bpy.data.objects.new('s',cu))
ku.modifiers.new('s','SOLIDIFY').thickness=.0007;yerles([ku],.120,-.118,.0008,-5)
# --- şablon kartı
WS=.252;HS=WS*HK/WK
m,nt,b,t=tasima('k33s');nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs['Alpha'],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.75;bumps(nt,b,[(noisen(nt,900,4),.3,.0002)])
kv=lambda x,y:.0010+.012*max(0,(x+y)/.23-.35)**2+.0022*math.sin(x*9+1)*math.sin(y*8)
SB=[];
for k in range(6):o=duz(m,WS,HS,lambda x,y,k=k:kv(x,y)+k*.00013,60);SB.append(o)
yerles(SB,-.126,-.203,.0062,7)
# --- sprey kutuları
met=simple('kutu',(.62,.63,.65),.28,1);siy=simple('siyahk',(.014,.014,.016),.35,0,Coat_Weight=.4);bey=simple('beyazk',(.80,.79,.76),.40,0,Coat_Weight=.3);pl=simple('uc',(.80,.79,.76),.45)
def kutu(renk,yatik,x,y,rot):
    bas=set(sc.objects);R_=.0262
    boru([(0,.018),(.0008,.0245),(.002,.0262),(.0035,.0268),(.0050,.0262)],met,96);boru([(.0050,.0258),(.0055,.0261),(.1290,.0261),(.1295,.0258)],renk,96);boru([(.1295,.0262),(.1315,.0268),(.1335,.0262),(.1390,.0225),(.1430,.0165),(.1445,.0128),(.1452,.0128),(.1468,.0132),(.1478,.0126),(.1476,.0040)],met,96);boru([(.1470,.0024),(.1500,.0024),(.1502,.0052),(.1512,.0056),(.1590,.0054),(.1600,.0044),(.1601,.0005)],pl,48)
    o=boru([(0,.0002),(.0001,.0010),(.0010,.0010),(.0011,.0004)],simple('dl%f'%x,(.02,.02,.02),.5),16);O=[q for q in sc.objects if q not in bas][-1];O.matrix_world=Matrix.Translation((.1558,0,.0053))@Matrix.Rotation(math.radians(-90),4,'Y')@O.matrix_world
    obs=[o for o in sc.objects if o not in bas];bpy.context.view_layer.update()
    if yatik:yerles(obs,x,y,.0272,rot)
    else:
        for o in obs:o.matrix_world=Matrix.Translation((x,y,.0004))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Rotation(math.radians(-90),4,'Y')@o.matrix_world
kutu(bey,True,.128,.300,-14);kutu(siy,True,.140,.222,-20)
# maskeleme bandı
bn,nt,b=mat('band');b.inputs['Base Color'].default_value=(.70,.55,.30,1);b.inputs['Roughness'].default_value=.7;bumps(nt,b,[(noisen(nt,800,4),.4,.0002)])
kr=simple('karton',(.45,.33,.20),.85);lathe([(.0270,.0002),(.0400,.0002),(.0405,.0010),(.0405,.0215),(.0400,.0222),(.0275,.0222),(.0270,.0215),(.0270,.0002)],.226,.098,.0004,bn,120).modifiers.new('e','EDGE_SPLIT').split_angle=.6;lathe([(.0245,.0002),(.0270,.0002),(.0270,.0224),(.0245,.0224),(.0245,.0002)],.226,.098,.0004,kr,120).modifiers.new('e','EDGE_SPLIT').split_angle=.6
for x,y in((.108,.112),(.132,.086),(.150,.112)):
    lathe([(0,.0096),(.0040,.0096),(.0052,.0088),(.0056,.0010),(.0052,0)],x,y,.0004,random.choice([pl,siy]),40)
area((-.95,.70,.55),(0,0,0),.40,.6,23,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.5,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k33f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
