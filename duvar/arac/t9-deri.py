from masa import *
random.seed(129)
duvar('wood_table_001',1.5,(.35,.15),.7,.9,.5,kab=.10)
# --- deri malzemesi: ince damar + iri kırışık
def deri(n,c1,c2,rough=.36):
    m,nt,b=mat(n);N=nt.nodes;tc=N.new('ShaderNodeTexCoord')
    def vo(s):
        v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=s;mp=N.new('ShaderNodeVectorMath');nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=s*.35;nt.links.new(tc.outputs['Object'],nz.inputs['Vector']);mp.operation='MULTIPLY_ADD';mp.inputs[1].default_value=(.010*260/s,)*3;nt.links.new(nz.outputs['Color'],mp.inputs[0]);nt.links.new(tc.outputs['Object'],mp.inputs[2]);nt.links.new(mp.outputs[0],v.inputs['Vector']);r=ramp(nt,v.outputs['Distance'],0,.16,0,1);return r
    nt.links.new(mixc(nt,ramp(nt,noisen(nt,9,4),.3,.7,0,1),c1,c2),b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.45;b.inputs['Specular Tint'].default_value=(1,.80,.62,1)
    bumps(nt,b,[(vo(760),.30,.00016),(vo(170),.13,.00022),(noisen(nt,34,4),.30,.0016),(noisen(nt,90,5,1,2.4),.12,.0005)]);return m
sd=deri('siyahderi',(.011,.0098,.0090),(.017,.0152,.0142),.33);kd=deri('kahvederi',(.105,.045,.020),(.165,.075,.034),.42);sr=simple('sirt',(.20,.15,.11),.95)
def parca(pol,z,mt,th=.0013,kir=0,seed=1,n=150,yuv=.0):
    # düz veya hafif dalgalı deri parçası: çokgeni ızgarayla doldur
    from mathutils.geometry import tessellate_polygon
    P=[Vector((x,y,0)) for x,y in pol];xs=[p.x for p in P];ys=[p.y for p in P];import bmesh;bm=bmesh.new();vs=[bm.verts.new(p) for p in P];f=bm.faces.new(vs);bmesh.ops.triangulate(bm,faces=[f])
    st=max(max(xs)-min(xs),max(ys)-min(ys))/n
    for ax in(0,1):
        lo,hi=(min(xs),max(xs)) if ax==0 else (min(ys),max(ys));c=lo+st
        while c<hi:
            co=[0,0,0];no=[0,0,0];co[ax]=c;no[ax]=1;bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co,plane_no=no);c+=st
    for v in bm.verts:x,y=v.co.x,v.co.y;v.co.z=z+kir*(.7*max(0,noise.noise(Vector((x*7,y*7,seed))))+.5*max(0,noise.noise(Vector((x*15+3,y*13,seed+4)))))
    me=bpy.data.meshes.new('deri');bm.normal_update();bm.to_mesh(me);bm.free();o=bpy.data.objects.new('deri',me);sc.collection.objects.link(o);me.materials.append(mt);me.materials.append(sr)
    if sum(p.normal.z for p in me.polygons)<0:me.flip_normals()
    s=o.modifiers.new('s','SOLIDIFY');s.thickness=th;s.offset=1;s.material_offset_rim=1;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));q=o.modifiers.new('k','EDGE_SPLIT');q.split_angle=math.radians(45);return o
# büyük deri: sağ üstten masaya yayılmış, kenarı doğal
r=[];K_=70;SX=-.03
ank=[(-.20,.46),(-.17,.33),(-.05,.285),(.02,.25),(.055,.16),(.045,.05),(.075,-.03),(.15,-.075),(.24,-.06),(.33,-.10),(.48,-.09),(.55,.46)]
def cr(p0,p1,p2,p3,t):return tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3) for a,b,c,d in zip(p0,p1,p2,p3))
for i in range(len(ank)-1):
    q=[ank[max(0,i-1)],ank[i],ank[i+1],ank[min(len(ank)-1,i+2)]]
    for k in range(18):
        x,y=cr(*q,k/18);r.append((x+SX+.0035*noise.noise(Vector((x*45,y*45,1))),y+.0035*noise.noise(Vector((x*45,y*45,7)))))
r.append(ank[-1]);parca(r[::-1],.0012,sd,.0014,.014,2,190)
PW=.335;PH=PW*3300/2800;e=kagit('k9',-.112,-.050,PW,PH,3.0,.0200,(.004,0,.012,.006),.0010)
# sayfanın altındaki deri yüksekliği için kâğıt hafif havada; kesilmiş yaka parçası ve kahve numune
def don(P,cx,cy,a):c,s=math.cos(math.radians(a)),math.sin(math.radians(a));return [(cx+x*c-y*s,cy+x*s+y*c) for x,y in P]
yk=[(-.085,-.012),(-.078,.020)]+[(-.078+.156*t,.020+.010*math.sin(math.pi*t)) for t in np.linspace(.05,.95,16)]+[(.078,.020),(.085,-.012)]+[(.085-.170*t,-.012+.016*math.sin(math.pi*t)) for t in np.linspace(.05,.95,16)]
yx,yy,ya=.150,-.215,-14;parca(don(yk,yx,yy,ya)[::-1],.0008,sd,.0016,.0010,5,60)
# yaka kenarında tebeşir beyazı mumlu iplik dikişi
wx=simple('mumlu',(.80,.77,.68),.45,0);ic=[(x*.93,(y-.006)*.80+.006) for x,y in yk];L=[];
pts=[Vector((*p,0)) for p in don(ic,yx,yy,ya)]+[Vector((*don(ic,yx,yy,ya)[0],0))]
hat=[];
for p,q in zip(pts,pts[1:]):
    n=max(1,int((q-p).length/.0005));hat+=[p.lerp(q,k/n) for k in range(n)]
son=int(len(hat)*.72)
for i in range(0,son-9,11):
    a,b_=hat[i],hat[i+8];strand([Vector((a.x,a.y,.0022)),Vector(((a.x+b_.x)/2,(a.y+b_.y)/2,.0034)),Vector((b_.x,b_.y,.0022))],.00042,wx)
for i in range(son,len(hat)-4,11):o=disc if 0 else None;c=hat[i];cyl(c.x,c.y,.0022,.00055,.0010,simple('del',(.002,.002,.002),.9),12)
u=hat[son-3];NX,NY=.170,-.322
strand([Vector((u.x,u.y,.0024)),Vector((u.x+.012,u.y-.030,.004)),Vector((.085,-.290,.0008)),Vector((.122,-.338,.0008)),Vector((NX-.02,NY+.012,.0010)),Vector((NX,NY,.0012))],.00045,wx)
cl=simple('igne',(.80,.80,.82),.16,1);yerles([boru([(0,.0004),(.001,.00095),(.004,.00095),(.007,.00070),(.046,.00068),(.058,.00005)],cl,20)],NX,NY,.0011,38)
# numune kahve deri + küçük siyah parça
parca(don([(-.036,-.030),(.036,-.030),(.036,.030),(-.036,.030)],.262,.040,11)[::1],.0130,kd,.0018,.0012,3,40) if 0 else None
# mumlu iplik bobini
makara(.150,.075,(.62,.57,.45),24,True,z=.017,H=.060,R0=.0165)
# biz: ahşap sap, pirinç bilezik, çelik uç
ah,na,ba=mat('sap');na.links.new(mixc(na,ramp(na,noisen(na,60,6,.25,3),.3,.72,0,1),(.20,.065,.022),(.36,.14,.05)),ba.inputs['Base Color']);ba.inputs['Roughness'].default_value=.32;ba.inputs['Coat Weight'].default_value=.4
pr=simple('pirinc',(.72,.53,.24),.25,1)
yerles([boru([(0,.002),(.002,.008),(.010,.0128),(.024,.0142),(.040,.0125),(.056,.0088),(.066,.0080),(.072,.0082)],ah,48),boru([(.071,.0086),(.072,.0090),(.083,.0084),(.084,.0078)],pr,40),boru([(.083,.0024),(.090,.0022),(.128,.0014),(.146,.0001)],cl,20)],-.175,-.335,.0143,9)
# deri kırpıntıları
parca(don([(-.040,-.006),(.045,-.009),(.043,.004),(-.038,.008)],.005,-.312,-14),.0008,sd,.0016,.001,8,40);parca(don([(-.022,-.010),(.020,-.007),(.004,.017)],.062,-.352,20),.0008,sd,.0016,.001,9,30)
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.42,1.0)
cek2(e,'k9f',(-.030,-.27,1.10),(-.030,-.050,0),34.6,roll=0,exp=float(os.environ.get('EX','0')),f=10)
