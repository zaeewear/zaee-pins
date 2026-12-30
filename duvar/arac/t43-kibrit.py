from masa import *
import pickle
random.seed(443);R=random.Random(43)
duvar('concrete_wall_008',1.3,(.2,.3),.6,.60,.6,kab=.06)
PW=.400;PH=PW*1700/3420;e=kagit('k43',-.004,.182,PW,PH,-1.2,.0010,(.0,.006,.0,.0),.0005)
def bas_mat(n,c):
    m,nt,b=mat(n);nn=noisen(nt,900,4);nt.links.new(mixc(nt,nn,tuple(x*.70 for x in c),tuple(min(1,x*1.18) for x in c)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.62;bumps(nt,b,[(nn,.5,.0004)]);return m
RN=dict(sy=(.022,.021,.023),la=(.022,.032,.110),bo=(.150,.010,.020),gr=(.30,.30,.30),pe=(.80,.28,.42),kr=(.80,.74,.62))
BM={k:bas_mat('b'+k,c) for k,c in RN.items()}
cop,nt,b=mat('cop');cn=noisen(nt,700,4,1,14);nt.links.new(mixc(nt,cn,(.60,.42,.22),(.82,.64,.40)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.7;bumps(nt,b,[(cn,.4,.0002)])
LC=.044;W2=.00105
def kibrit_mesh(k,L=LC):
    # x boyunca: kare çöp + damla baş
    w=W2;v=[(0,-w,-w),(0,w,-w),(0,w,w),(0,-w,w),(L,-w,-w),(L,w,-w),(L,w,w),(L,-w,w)];f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    n=22;pr=[(L-.0048,.00125),(L-.0036,.00155),(L-.0020,.00178),(L-.0004,.00188),(L+.0008,.00176),(L+.0016,.00140),(L+.0021,.00075),(L+.00225,.0001)];s0=len(v);nf=len(f)
    for x,r in pr:
        for i in range(n):a=6.2832*i/n;v.append((x,r*math.cos(a),r*math.sin(a)))
    for j in range(len(pr)-1):
        for i in range(n):f.append((s0+j*n+i,s0+j*n+(i+1)%n,s0+(j+1)*n+(i+1)%n,s0+(j+1)*n+i))
    me=bpy.data.meshes.new('kib'+k);me.from_pydata(v,[],f);me.materials.append(cop);me.materials.append(BM[k]);me.polygons.foreach_set('material_index',[0]*nf+[1]*(len(f)-nf));me.polygons.foreach_set('use_smooth',[False]*nf+[True]*(len(f)-nf));me.update();return me
KM={k:kibrit_mesh(k) for k in RN}
from mathutils import Matrix
def yatik(x,y,rot,k,z=0,egim=0):
    o=bpy.data.objects.new('ky',KM[k]);o.matrix_world=Matrix.Translation((x,y,.0004+W2+.0008+z))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Rotation(math.radians(egim),4,'Y');sc.collection.objects.link(o)
# --- alev: ahşap altlığa dik saplanmış kibritler, renkler kenardan içe
AX,AY,RO=-.094,-.130,2.0;D=pickle.load(open('tex/k43.pkl','rb'));M0=Matrix.Translation((AX,AY,0))@Matrix.Rotation(math.radians(RO),4,'Z')
bas=set(sc.objects);ta,nt,b=mat('altlik');cr=noisen(nt,14,7,1.2,16);nt.links.new(mixc(nt,cr,(.075,.040,.022),(.17,.095,.052)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.5;bumps(nt,b,[(cr,.3,.0004)]);box(-.100,.100,-.155,.155,0,.012,ta,.0025)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],AX,AY,.0004,RO)
dm=D['d'].max()
for (x,y),d,h in zip(D['p'],D['d'],D['h']):
    t=d/dm+R.gauss(0,.045)+.10*(1-h);k='la' if d<.0026 else 'bo' if t<.47 else 'pe' if t<.74 else 'kr'
    if k=='la' and R.random()<.0:k='sy'
    zt=.0195+.0055*min(1,d/dm)+R.gauss(0,.00035)
    o=bpy.data.objects.new('kd',KM[k]);o.matrix_world=M0@Matrix.Translation((x,y,zt))@Matrix.Rotation(math.radians(-90)+R.gauss(0,.018),4,'Y')@Matrix.Rotation(R.gauss(0,.018),4,'Z')@Matrix.Rotation(R.uniform(0,6.28),4,'X')@Matrix.Translation((-LC,0,0));sc.collection.objects.link(o)
# --- kibrit kutusu: kapak ve yarım çekilmiş çekmece
KX,KY,KR=.128,-.040,-7;bas=set(sc.objects);w,h,t=.106,.072,.021
yan=bas_mat('sur',(.075,.030,.026));kt=simple('karton',(.70,.62,.48),.8);box(-w/2,w/2,-h/2,h/2,0,t-.0004,kt,.0006);box(-w/2+.0015,w/2-.0015,-h/2-.0004,-h/2+.0002,.0025,t-.0025,yan,.0001);im=Image.fromarray(np.uint8((np.array(Image.open('tex/k43q.png'))/255.)**1.35*255))
baski('k43kq',im,0,0,w,0,z=t,dalga=.0)
# çekmece
x0,x1=w/2-.012,w/2+.046;ic=simple('ic',(.78,.72,.60),.85);box(x0,x1,-h/2+.0012,h/2-.0012,.0010,.0020,ic,.0003);box(x1-.0010,x1,-h/2+.0012,h/2-.0012,.0010,t-.0022,ic,.0003)
for s in(-1,1):box(x0,x1,s*(h/2-.0017)-.0005,s*(h/2-.0017)+.0005,.0010,t-.0022,ic,.0003)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],KX,KY,.0004,KR)
ks=list(RN)[:5];c_,s_=math.cos(math.radians(KR)),math.sin(math.radians(KR))
for kat in range(4):
    for i in range(16):
        yy=-h/2+.0062+i*.0040+R.uniform(-.0004,.0004);xx=x1-.0045-LC-R.uniform(0,.003);yatik(KX+xx*c_-yy*s_,KY+xx*s_+yy*c_,KR+R.uniform(-1.6,1.6),ks[(i//3)%5] if R.random()<.8 else R.choice(ks),.0022+kat*.0034)
# --- dağılmış kibritler
for x,y,r,k in((.052,-.150,28,'la'),(.082,-.172,-14,'bo'),(.120,-.150,52,'pe'),(.140,-.196,8,'gr'),(.060,-.215,-38,'sy'),(.108,-.236,16,'bo'),(.158,-.252,-62,'la'),(.050,-.262,6,'pe'),(.186,-.170,100,'sy'),(.196,-.215,-24,'gr'),(.120,-.282,-8,'kr')):yatik(x,y,r,k)
yatik(.092,-.200,-52,'pe',.0032);yatik(.150,-.262,24,'bo',.0032)
area((-.95,.70,.55),(0,0,0),.40,.6,26,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.6,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k43f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
