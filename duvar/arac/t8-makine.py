from masa import *
from mathutils import Matrix
random.seed(118)
duvar('plywood',1.4,(.2,.3),.75,.95,.5,kab=.10)
# --- gerçek işlemeli kumaş: iğne kilimin üst kenarında
FW=.62;FH=FW*4742/4286;CX,CY=-.067,-.211
m,nt,b=pmat('k8',.9,False,.12);b.inputs['Sheen Weight'].default_value=.10;b.inputs['Sheen Roughness'].default_value=.5
t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.getcwd()+'/tex/k8h.png');t.image.colorspace_settings.name='Non-Color';bumps(nt,b,[(t.outputs[0],.8,.0008)])
def kf(u,v,px,py):
    X,Y=CX+px,CY+py;d=math.hypot(X,Y*.9);k=min(1,max(0,d-.055)/.10);q=.0045
    q+=k*(.010*max(0,noise.noise(Vector((X*5+1,Y*3.2,3))))+.006*max(0,noise.noise(Vector((X*9,Y*7,6)))))
    # sağda ve arkada kendi ağırlığıyla kırışan boş kumaş
    e=max(0,X-.10)/.12;q+=k*min(1,e)*.012*(.5+.5*math.sin(Y*38+3*noise.noise(Vector((X*6,Y*5,1)))))**1.7
    e2=max(0,Y-.035)/.05;q+=min(1,e2)*k*.009*(.5+.5*math.sin(X*60+4*noise.noise(Vector((X*4,Y*8,5)))))**1.6
    return q
e=grid('k8',CX,CY,FW,FH,0,kf,m,420,440);e.data.polygons.foreach_set('use_smooth',[True]*len(e.data.polygons))
# --- sanayi dikiş makinesi
bo,nb,bb=mat('boya');bb.inputs['Base Color'].default_value=(.72,.71,.66,1);bb.inputs['Roughness'].default_value=.28;bb.inputs['Coat Weight'].default_value=.4;bb.inputs['Coat Roughness'].default_value=.12;bumps(nb,bb,[(noisen(nb,900,3),.05,.0002)])
cl=simple('celik',(.70,.70,.71),.18,1);kr=simple('krom',(.82,.82,.83),.08,1);sy=simple('siyah',(.015,.015,.017),.35)
def kut(*a,mt=bo,bev=.012):
    o=box(*a,mt,bev);o.modifiers[-1].segments=8;o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));q=o.modifiers.new('n','WEIGHTED_NORMAL');return o
kut(-.046,.050,-.040,.052,.088,.252,bev=.016)             # kafa
kut(.030,.62,-.030,.052,.140,.246,bev=.016)               # kol
box(-.0485,-.0455,-.030,.042,.100,.238,cl,.001)            # yan kapak
for y,z in((-.022,.108),(.034,.108),(-.022,.230),(.034,.230)):yerles([boru([(0,.0036),(.0012,.0036),(.0018,.0030)],cl,20)],-.0485,y,z,180)
def silY(P,x,z,mt,y=-.040,seg=60):  # öne bakan (−y) dönel parça
    o=lathe(P,0,0,0,mt,seg);o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.pi/2,4,'X');return o
# gerginlik diskleri, yay ve somun
silY([(0,.0),(.016,0),(.016,.003),(.0,.003)],.012,.172,cl);silY([(.004,.003),(.0135,.0042),(.0140,.0052),(.004,.0062)],.012,.172,kr);silY([(.004,.0062),(.0140,.0070),(.0135,.0082),(.004,.0090)],.012,.172,kr)
silY([(.0035,.009),(.0035,.024)],.012,.172,cl)
strand([Vector((.012+.0062*math.cos(a*.6),-.0495-a*.00020,.172+.0062*math.sin(a*.6))) for a in range(0,56)],.0006,kr)
silY([(0,.031),(.0075,.031),(.0085,.030),(.0085,.022),(.0075,.021),(.003,.021)],.012,.172,kr)
silY([(0,.0),(.0040,0),(.0040,.004),(.0,.005)],-.024,.145,cl);silY([(0,.0),(.0055,0),(.0055,.003),(.0,.004)],-.020,.205,cl)
# verici kol yuvası ve horoz
box(-.0035,.0035,-.0412,-.0398,.190,.238,sy,.0004);yv=[Vector((0,-.0400,.216)),Vector((0,-.050,.220)),Vector((-.003,-.056,.224))];strand(yv,.0022,cl)
# iğne mili, baskı mili, iğne
def dik(x,y,z0,z1,r,mt):o=boru([(0,r),(z1-z0,r)],mt,32);o.matrix_world=Matrix.Translation((x,y,z0))@Matrix.Rotation(-math.pi/2,4,'Y');return o
dik(0,0,.052,.092,.0042,kr);dik(0,0,.044,.060,.0056,cl);dik(0,.018,.022,.092,.0048,kr);dik(0,.018,.026,.044,.0070,cl)
o=boru([(0,.0002),(.004,.0008),(.036,.0009),(.040,.0010)],kr,16);o.matrix_world=Matrix.Translation((0,0,.0055))@Matrix.Rotation(-math.pi/2,4,'Y')
yerles([boru([(0,.0030),(.006,.0030)],cl,20),boru([(.006,.0036),(.009,.0036),(.0095,.0030)],kr,20)],.004,0,.052,0)
# baskı ayağı: iki parmak, öne kalkık uç
for s in(-1,1):
    xa,xb=sorted((s*.0022,s*.0085));v=[];n=14
    for i in range(n+1):
        y=.022-.046*i/n;z=.0066+max(0,-(y+.010))**1.6*3.2;w_=1 if i<n-2 else (.86 if i==n-2 else .62 if i==n-1 else .30);xm=(xa+xb)/2;hw=(xb-xa)/2*w_
        for x,zz in((xm-hw,z),(xm+hw,z),(xm+hw,z+.0020),(xm-hw,z+.0020)):v.append((x,y,zz))
    f=[(4*i+k,4*i+(k+1)%4,4*i+4+(k+1)%4,4*i+4+k) for i in range(n) for k in range(4)]+[(0,3,2,1),(4*n,4*n+1,4*n+2,4*n+3)]
    o=obj('ayak',v,f,kr,smooth=False);q=o.modifiers.new('b','BEVEL');q.width=.0005;q.segments=3
box(-.0085,.0085,.009,.023,.0070,.0100,kr,.0006);box(-.0050,.0050,.012,.022,.0095,.030,kr,.0010)
# iplik: gerginlik → horoz → iğne; dikilen kenarda düzgün dikişler
ip_=simple('ip',(.80,.77,.68),.5,0,Sheen_Weight=.4)
def ip(P,r=.00045):strand([Vector(p) for p in P],r,ip_)
ip([(.060,-.031,.243),(.040,-.0445,.222),(.027,-.0465,.190),(.020,-.0465,.160),(.004,-.0465,.160),(-.002,-.046,.180),(-.003,-.0562,.2245)]);ip([(-.003,-.0562,.2245),(-.012,-.050,.190),(-.024,-.0445,.146),(-.008,-.030,.100),(-.002,-.008,.058),(-.0008,-.0012,.040),(0,-.0011,.012)])
# --- kol üstünde logo
lg=logob(1200);im_=Image.new('RGBA',lg.size,(20,20,22,0));im_.putalpha(lg);im_.save('tex/k8l.png')
ml,nl,bl=pmat('k8l',.35,True,.4);w_=.086;h_=w_*lg.height/lg.width;x0,z0=.066,.196-h_/2
obj('logo',[(x0,-.0304,z0),(x0+w_,-.0304,z0),(x0+w_,-.0304,z0+h_),(x0,-.0304,z0+h_)],[(0,1,2,3)],ml,[(0,0),(1,0),(1,1),(0,1)],smooth=False)
# --- arkada kilimin renklerinde bobinler
for x,y,c in((-.150,.205,(.62,.36,.02)),(-.232,.180,(.62,.14,.02)),(-.205,.275,(.012,.045,.17)),(-.110,.290,(.085,.105,.06)),(-.290,.262,(.30,.055,.025))):
    pl=simple('kn%f'%x,(.80,.78,.72),.5);mi,ni,bi=mat('bb%f'%x);bi.inputs['Base Color'].default_value=(*c,1);bi.inputs['Roughness'].default_value=.6;bi.inputs['Sheen Weight'].default_value=.4;n=170
    lathe([(.034-.016*i/n+.00035*math.sin(i*1.9),.012+.105*i/n) for i in range(n+1)]+[(.010,.1175)],x,y,0,mi,90);lathe([(0,0),(.026,0),(.026,.012)],x,y,0,pl,60);lathe([(.011,.117),(.0095,.128),(.0075,.128),(.0075,.11)],x,y,0,pl,50)
area((-.85,-.15,.75),(0,-.05,0),.45,.6,17,(1,.94,.86),True);area((.2,-.5,1.5),(0,-.1,0),1.1,1.1,6,(1,.97,.93),False);isik('photo_studio_loft_hall',.42,1.0)
cek2(e,'k8f',(-.134,-.86,.72),(-.012,-.080,.030),32.0,roll=0,exp=float(os.environ.get('EX','0')),f=9)
