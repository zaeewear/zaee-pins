from masa import *
src=open('t21-kamuflaj.py').read();i=src.index('# yassı uçlu');j=src.index('firca(-.130')
exec(src[i:j])
random.seed(425)
duvar('wood_table_001',1.3,(.2,.3),.75,1.0,.4,kab=.08)
# açık defter
CX,CY,RO=-.002,.092,-1.5;DW,DH=.518,.3885;K0=.0105
def prof(u):return K0*(1-math.exp(-abs(u)/.020))*(1-.18*(abs(u)/(DW/2))**2)+.0024
e=kagit('k25',CX,CY,DW,DH,0,.0005,(0,0,0,0),.00025)
import bmesh
me=e.data;ME=e.matrix_world.copy();MI=ME.inverted()
for v in me.vertices:
    p=ME@v.co;p.z+=prof(p.x-CX);v.co=MI@p
me.update()
kap=simple('kapak',(.055,.012,.018),.55,0);yan,nt,b=mat('yan');b.inputs['Base Color'].default_value=(.80,.77,.70,1);b.inputs['Roughness'].default_value=.8;w=nt.nodes.new('ShaderNodeTexWave');w.bands_direction='Z';w.inputs['Scale'].default_value=900;w.inputs['Distortion'].default_value=1.2;co=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(co.outputs['Object'],w.inputs[0]);bumps(nt,b,[(w.outputs[0],.7,.0003)])
bas=set(sc.objects);box(-DW/2-.006,DW/2+.006,-DH/2-.006,DH/2+.006,0,.0018,kap,.0008);yerles([o for o in sc.objects if o not in bas],CX,CY,.0002,0)
# yaprak bloğu
n=120;V=[];F=[];o_=.0010
for i in range(n+1):
    u=-DW/2-o_+(DW+2*o_)*i/n;z=.0004+prof(u)
    for yy in(-DH/2-o_,DH/2+o_):V+= [(u,yy,.0018),(u,yy,z)]
for i in range(n):
    q=i*4;F+=[(q,q+4,q+5,q+1),(q+2,q+3,q+7,q+6)]
F+=[(0,1,3,2),(n*4,n*4+2,n*4+3,n*4+1),]
blk=obj('blok',V,F,yan)
yerles([blk],CX,CY,.0002,0)
for ob in(e,):pass
piv=[o for o in sc.objects if o.name.startswith(('blok',)) or o is e or o not in bas]
from mathutils import Matrix
bpy.context.view_layer.update();T=Matrix.Translation((CX,CY,0))@Matrix.Rotation(math.radians(RO),4,'Z')@Matrix.Translation((-CX,-CY,0))
for o in set([x for x in sc.objects if x not in bas]+[e]):o.matrix_world=T@o.matrix_world
# sulu boya kutusu
RK=[(244,150,180),(236,92,140),(236,232,226),(110,62,44),(92,98,58),(196,186,160),(46,58,40),(28,26,28)]
def lin(c,k=.85):return tuple((v/255)**2.2*k for v in c)
def suluboya(x,y,rot):
    tn=simple('teneke',(.03,.03,.034),.32,.2,Coat_Weight=.6);ic=simple('emaye',(.86,.86,.84),.2,0,Coat_Weight=.8);bas=set(sc.objects);W_,H_=.158,.076
    box(-W_/2,W_/2,-H_/2,H_/2,0,.0030,tn,.0012)
    for a in((-W_/2,W_/2,-H_/2,-H_/2+.003),(-W_/2,W_/2,H_/2-.003,H_/2),(-W_/2,-W_/2+.003,-H_/2,H_/2),(W_/2-.003,W_/2,-H_/2,H_/2)):box(*a,0,.0125,tn,.0008)
    for i,c in enumerate(RK):
        px=-.054+(i%4)*.036;py=.0165-(i//4)*.033;box(px-.0160,px+.0160,py-.0145,py+.0145,.0025,.0095,ic,.0012);m,nt,b=mat('pan%d'%i);b.inputs['Base Color'].default_value=(*lin(c),1);b.inputs['Roughness'].default_value=.42;b.inputs['Coat Weight'].default_value=.25
        N=40;V=[];
        for a in range(N+1):
            for d in range(N+1):
                X,Y=2*a/N-1,2*d/N-1;r=math.hypot(X-.1,Y+.1);V.append((px+X*.0143,py+Y*.0128,.0122-.0016*math.exp(-r*r*3)*(1.3 if i<5 else .4)+.0005*noise.noise(Vector((X*3+i,Y*3,i)))+.0006*(max(abs(X),abs(Y))**10)))
        obj('p',V,[(a*(N+1)+d,(a+1)*(N+1)+d,(a+1)*(N+1)+d+1,a*(N+1)+d+1) for a in range(N) for d in range(N)],m,smooth=True)
    yerles([o for o in sc.objects if o not in bas],x,y,.0004,rot)
suluboya(-.150,-.218,4)
bm=[simple('fb%d'%i,lin(RK[i]),.45,0) for i in range(8)]
firca(-.160,-.296,176,bm[1],(.02,.02,.022),W_=.011,L=.145,z=.0056);firca(-.130,-.322,-177,bm[4],(.30,.12,.04),W_=.013,L=.150,z=.0060)
# sakura çiçekleri ve yaprakları
ym=[]
for i,c in enumerate([(250,196,212),(246,170,194),(252,228,234)]):
    m,nt,b=mat('ypr%d'%i);b.inputs['Base Color'].default_value=(*lin(c,.92),1);b.inputs['Roughness'].default_value=.6;b.inputs['Subsurface Weight'].default_value=.25;b.inputs['Subsurface Radius'].default_value=(.002,.001,.001);ym.append(m)
sm=simple('erk',lin((214,120,60)),.6,0);dm=simple('dip',lin((190,40,84)),.6,0)
def yaprak(m,L=.0090,W_=.0078,kup=.0016,tilt=.18,ofs=.0008):
    A,B=22,14;V=[]
    for a in range(A+1):
        u=a/A;ge=W_*.5*(math.sin(min(1,u*1.02)*math.pi*.86)**.75)*(1 if u<.86 else math.sqrt(max(0,1-((u-.86)/.14)**2)))
        for b in range(B+1):
            t=2*b/B-1;ln=u*L-(.0013*math.exp(-(t*3.2)**2)*max(0,u-.72)/.28);V.append((ofs+ln,t*ge,kup*(t*t)*(ge/W_*2)+tilt*ln*(1-u*.35)+.0003*math.sin(u*9+t*3)))
    return obj('yp',V,[(a*(B+1)+b,(a+1)*(B+1)+b,(a+1)*(B+1)+b+1,a*(B+1)+b+1) for a in range(A) for b in range(B)],m,smooth=True)
def cicek(x,y,z,rot,s=1.,mi=0):
    bas=set(sc.objects)
    for k in range(5):
        o=yaprak(ym[mi],tilt=R(.16,.30));o.matrix_world=Matrix.Rotation(math.radians(72*k+R(-4,4)),4,'Z')@o.matrix_world
    lathe([(0,.0012),(.0009,.0010),(.0013,.0004),(.0013,0)],0,0,0,dm,20)
    for k in range(11):
        a=R(0,6.283);r=R(.0018,.0032);h=R(.0026,.0040);boru([(0,.00010),(r,.00009)],dm,6);q=sc.objects[-1];q=[o for o in sc.objects if o not in bas][-1];q.matrix_world=Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,0,.0008))@Matrix.Rotation(-math.atan2(h,r),4,'Y')@q.matrix_world;lathe([(0,.0007),(.0004,.0005),(.0005,.0002),(.0003,0)],r*math.cos(a),r*math.sin(a),h*1.0,sm,10)
    bpy.context.view_layer.update();ob=[o for o in sc.objects if o not in bas]
    for o in ob:o.matrix_world=Matrix.Scale(s,4)@o.matrix_world
    yerles(ob,x,y,z,rot,R(-6,6))
for x,y,rt,s_,mi in((.080,-.180,10,1.55,0),(.118,-.212,50,1.4,2),(.062,-.236,80,1.25,1),(.205,-.185,30,1.5,0),(.180,-.300,65,1.6,2),(.100,-.300,5,1.3,0),(.232,-.262,40,1.2,1)):cicek(x,y,.0006,rt,s_,mi)
cicek(CX+.205,CY-.150,.0145,20,1.3,0)
for i in range(16):
    x,y=(R(.03,.25),R(-.335,-.150));o=yaprak(random.choice(ym),kup=R(.0015,.0035),tilt=R(0,.10),ofs=-.0045);o.matrix_world=Matrix.Scale(R(1.1,1.5),4)@o.matrix_world;yerles([o],x,y,.0009,R(0,360),R(-8,8))
for x,y in((CX-.205,CY-.160),(CX+.03,CY-.165)):
    o=yaprak(ym[0],kup=.003,tilt=.05,ofs=-.0045);o.matrix_world=Matrix.Scale(1.3,4)@o.matrix_world;yerles([o],x,y,.0150,R(0,360),4)
area((-.95,.70,.60),(0,0,0),.40,.6,25,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.45,1.0)
cek2(e,'k25f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.22')),f=10)
