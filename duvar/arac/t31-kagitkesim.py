from masa import *
from mathutils import Matrix
import cv2
random.seed(431)
duvar('dark_wood',1.2,(.1,.4),.75,1.0,.45,kab=.08)
PW=.282;PH=PW*3400/2500;e=kagit('k31',-.114,.122,PW,PH,1.7,.0010,(.0,.007,.0,.0),.0005)
PAL=[((16,16,18),0),((66,122,186),2),((38,76,130),1),((232,232,230),4),((170,172,170),3),((196,150,110),3),((140,92,54),2),((92,46,22),4),((222,184,140),5),((132,134,44),3),((92,98,34),2),((34,92,46),5),((22,58,32),4),((226,170,42),6),((172,30,34),6),((176,170,70),4)]
T=np.load('tex/k31t.npy');H1,W1=T.shape
import PIL.Image as I
I.fromarray(np.array([p[0] for p in PAL],'u1')[T]).save('tex/k31r.png')
BW=.172;BH=BW*H1/W1;CX,CY,RO=.136,-.128,-2.6;NX=860;NY=int(NX*H1/W1);print(BH)
# her renk bir kâğıt katı: kat yüksekliği + kesik kenar
K=np.array([p[1] for p in PAL],'f4')[T];yy=np.linspace(0,1,H1)[:,None];K=K+np.where(T>0,np.clip((yy-.30)*3.0,0,2.2),0)*np.ones_like(K);n_,l_,s_,_c=cv2.connectedComponentsWithStats(np.uint8(T>0))
for q in range(1,n_):
    if s_[q,1]+s_[q,3]<.50*H1:K[l_==q]+=3.0 if s_[q,4]>200000 else .6
h=cv2.resize(cv2.GaussianBlur(K.astype('f4'),(0,0),.9),(NX,NY),interpolation=cv2.INTER_AREA)*.00105
r=np.random.default_rng(2);h+=cv2.GaussianBlur(r.normal(0,1,(NY,NX)).astype('f4'),(0,0),30)*.004
yy,xx=np.mgrid[:NY,:NX].astype('f4');Z0=.0035;V=np.stack([(xx/(NX-1)-.5)*BW,(.5-yy/(NY-1))*BH,Z0+h],2).reshape(-1,3);i=(np.arange(NY-1)[:,None]*NX+np.arange(NX-1)[None]).ravel();F=np.stack([i,i+NX,i+NX+1,i+1],1)
bas=set(sc.objects)
me=bpy.data.meshes.new('kes');me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype('f4').ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.astype('i4').ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4'));me.update(calc_edges=True)
uv=np.stack([xx/(NX-1),1-yy/(NY-1)],2).reshape(-1,2);ul=me.uv_layers.new();ul.data.foreach_set('uv',uv[F.ravel()].astype('f4').ravel())
m,nt,b=mat('kagitk');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('tex/k31r.png'));nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.82;b.inputs['Specular IOR Level'].default_value=.22;bumps(nt,b,[(noisen(nt,1700,5),.35,.00012),(noisen(nt,300,3),.15,.0002)]);me.materials.append(m);sc.collection.objects.link(bpy.data.objects.new('kes',me))
# ahşap çerçeve
ah,nt,b=mat('cer');co=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(9,170,170);t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1;t.inputs['Detail'].default_value=6;nt.links.new(co.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],t.inputs[0]);nt.links.new(mixc(nt,ramp(nt,t.outputs[0],.32,.70,0,1),(.42,.23,.10),(.64,.40,.21)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.40;b.inputs['Coat Weight'].default_value=.15;bumps(nt,b,[(t.outputs[0],.3,.0003)])
FT=.0115;HT=.0215
def kenar(L,x,y,rot):
    # 45° gönye
    q=[(-L/2-FT,FT),(L/2+FT,FT),(L/2,0),(-L/2,0)];V=[(a,b_,z) for z in(0,HT) for a,b_ in q];o=obj('ken',V,[(3,2,1,0),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)],ah,smooth=False);w=o.modifiers.new('b','BEVEL');w.width=.0007;w.segments=2;o.matrix_world=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(rot),4,'Z')
kenar(BW,0,BH/2,0);kenar(BW,0,-BH/2,180);kenar(BH,-BW/2,0,90);kenar(BH,BW/2,0,-90)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],CX,CY,.0004,RO)
# renkli karton parçaları
def lin(c,k=.80):return tuple((v/255)**2.45*k for v in c)
def karton(n,c):
    m,nt,b=mat(n);b.inputs['Base Color'].default_value=(*lin(c),1);b.inputs['Roughness'].default_value=.82;b.inputs['Specular IOR Level'].default_value=.22;bumps(nt,b,[(noisen(nt,1700,5),.35,.00012)]);return m
KM={n:karton('kr'+n,c) for n,c in dict(m=(66,122,186),l=(38,76,130),y=(34,92,46),z=(132,134,44),k=(140,92,54),t=(222,184,140),b=(232,232,230),s=(226,170,42)).items()}
def parca(P,m,x,y,rot,z,kal=.0005,egim=0):
    n=len(P);V=[(a,b_,z_) for z_ in(0,kal) for a,b_ in P];o=obj('par',V,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)],m,smooth=False);yerles([o],x,y,z,rot,egim);return o
# sol altta yelpaze gibi dizilmiş kartonlar
for k,(q,rr) in enumerate(zip('lmbyzkts',[-34,-25,-16,-7,2,11,20,29])):
    w,h_=.044,.115;a=math.radians(rr+6);px,py=-.160,-.345;parca([(-w/2,0),(w/2,0),(w/2,h_),(-w/2,h_)],KM[q],px-math.sin(a)*.045,py+math.cos(a)*.045,rr+6,.0006+.00075*k)
# kesilmiş çam, dağ ve kırpıntılar
def cam(s=1):
    P=[(0,1)];L=5
    for k in range(L):u=(k+1)/L;P+=[(.10+.32*u,1-.86*u),(.05+.15*u,1-.86*u+.035)]
    P=P[:-1]+[(.05,.14),(.05,0)];return [(x*.030*s,y*.052*s) for x,y in P[::-1]]+[(-x*.030*s,y*.052*s) for x,y in P[1:]]
parca(cam(1.05),KM['y'],-.232,-.170,14,.0006,egim=0);parca(cam(.8),KM['y'],-.196,-.164,-9,.0006)
parca([(-.034,0),(.034,0),(.022,.014),(.013,.020),(.004,.038),(-.006,.026),(-.014,.024),(-.023,.009)],KM['m'],-.128,-.156,-6,.0006);parca([(-.0115,.0),(-.004,-.006),(.002,.001),(.008,-.005),(.0105,.002),(.003,.0185),(-.006,.008)],KM['b'],-.1255,-.1380,-6,.0013)
g=np.random.default_rng(7)
for k in range(26):
    x,y=g.uniform(-.265,-.02),g.uniform(-.205,-.115)
    if -.26<x<-.075 and -.20<y<-.10 and not(-.18<x<-.165):continue
    n=g.integers(3,6);a=np.sort(g.uniform(0,6.28,n));s=g.uniform(.002,.0065);parca([(math.cos(q)*s,math.sin(q)*s*.6) for q in a],KM[g.choice(list('lmbyzkts'))],x,y,g.uniform(0,360),.0006)
for k in range(12):
    x,y=g.uniform(.075,.26),g.uniform(.060,.125);n=g.integers(3,6);a=np.sort(g.uniform(0,6.28,n));s=g.uniform(.002,.006);parca([(math.cos(q)*s,math.sin(q)*s*.6) for q in a],KM[g.choice(list('lmbyzkts'))],x,y,g.uniform(0,360),.0006)
# maket bıçağı
cel=simple('celik',(.70,.71,.73),.20,1);alu=simple('alu',(.60,.61,.63),.34,1);koy=simple('koyu',(.02,.02,.022),.5)
def bicak(x,y,rot):
    bas=set(sc.objects);boru([(0,.0016),(.0008,.0026),(.012,.0034),(.013,.0040),(.034,.0040),(.0345,.0036),(.036,.0036),(.0365,.0040),(.116,.0040),(.118,.0036),(.1185,.0005)],alu,48);boru([(.0365,.00405),(.037,.00425),(.062,.00425),(.0625,.00405)],koy,48)
    P=[(.004,-.0022),(-.012,-.0026),(-.0245,.0024),(-.012,.0026),(.004,.0022)];n=5;V=[(a,b_,z) for z in(-.00025,.00025) for a,b_ in P];obj('ucu',V,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)],cel,smooth=False);yerles([o for o in sc.objects if o not in bas],x,y,.0046,rot)
bicak(.105,.235,12)
cetvel(.150,.190,8,L_=.20) if 0 else None
makas(.160,.135,-165,z=.0006,L=.090)
top_=None
area((-.95,.70,.48),(0,0,0),.36,.55,26,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5.5,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k31f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.20')),f=10)
