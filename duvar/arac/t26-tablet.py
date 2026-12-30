from masa import *
random.seed(426)
duvar('rough_linen',1.0,(.3,.1),.80,1.05,.3,kab=.10)
PW=.350;PH=PW*2900/2700;e=kagit('k26',-.080,.120,PW,PH,2.0,.0010,(.003,.007,.0,.006),.0007)
# çizim tableti
TX,TY,TR=.040,-.200,-3.0;TW,TH=.352,.2387+.014;g=.0085
gov=simple('govde',(.030,.031,.034),.32,.75);cam=simple('cerceve',(.006,.006,.007),.06,0,Coat_Weight=.6)
def yuv(w,h,r,z0,z1,m,bev):
    P=[]
    for cx_,cy_,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(17):a=math.radians(a0+90*k/16);P.append((cx_+r*math.cos(a),cy_+r*math.sin(a)))
    n=len(P);V=[(x,y,z0) for x,y in P]+[(x,y,z1) for x,y in P];o=obj('yv',V,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,smooth=False);q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=4;q.limit_method='ANGLE';return o
bas=set(sc.objects);yuv(TW,TH,.016,0,.0066,gov,.0016);yuv(TW-.0024,TH-.0024,.015,.0060,.0069,cam,.0004)
em=bpy.data.materials.new('ekran');em.use_nodes=True;nt=em.node_tree;b=nt.nodes['Principled BSDF'];t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.getcwd()+'/tex/k26e.png');b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Roughness'].default_value=.07;b.inputs['Specular IOR Level'].default_value=.35;nt.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=float(os.environ.get('ES','1.0'))
sw=TW-.022;sh=sw*1900/2800;obj('ekr',[(-sw/2,-sh/2,.00700),(sw/2,-sh/2,.00700),(sw/2,sh/2,.00700),(-sw/2,sh/2,.00700)],[(0,1,2,3)],em,uv=[(0,0),(1,0),(1,1),(0,1)],smooth=False)
yerles([o for o in sc.objects if o not in bas],TX,TY,.0004,TR)
# tablet kalemi
by=simple('kalemb',(.86,.86,.87),.28,0,Coat_Weight=.5);uc=simple('kalemu',(.55,.55,.57),.45,0);bas=set(sc.objects)
boru([(0,.0022),(.001,.0036),(.003,.0043),(.135,.0043)],by,48);boru([(.135,.0043),(.146,.0026),(.150,.0017)],by,48);boru([(.150,.0016),(.1545,.0009),(.1555,.0003)],uc,30)
yerles([o for o in sc.objects if o not in bas],-.232,-.300,.0047,81)
# üç renk taş
def renkli(col):
    m=GM[0].copy();mm=simple('kt%f'%col[0],col,.06,.75,Coat_Weight=1.0);
    for i in range(len(m.materials)):m.materials[i]=mm
    GM.append(m);return len(GM)-1
K_=[renkli((.62,.012,.018)),0,renkli((.012,.05,.62))]
for i,(x,y) in enumerate(((.176,.215),(.196,.120),(.172,.025))):
    kase(x,y,.0004,r=.036,h=.013,col=(.80,.79,.76))
    for q_ in range(1000):
        q=.0305*math.sqrt(random.random());a=R(0,6.283);stone(x+q*math.cos(a),y+q*math.sin(a),.0036+R(0,.0060)*(1-(q/.034)**2),R(.0014,.0018),K_[i],.6,any=True)
    tasdok(x+[-.048,.046,-.040][i],y+[-.022,-.030,-.030][i],9,.007,.0006,k=(K_[i],))
area((-.95,.70,.60),(0,0,0),.40,.6,23,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.45,1.0)
cek2(e,'k26f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.20')),f=10)
