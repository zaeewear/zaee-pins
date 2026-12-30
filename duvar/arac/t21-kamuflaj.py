from masa import *
random.seed(421)
duvar('wood_table_001',1.2,(.1,.3),.70,1.0,.4,kab=.08)
e2=kagit('k21r',.196,.176,.196,.196*2500/1500,-3.4,.0008,(.002,.004,.001,.001),.0006)
PW=.374;PH=PW*3150/2700;e=kagit('k21',-.093,.110,PW,PH,1.9,.0046,(0,.008,.004,.012),.0009)
RK=[(92,96,76),(214,193,170),(76,42,40),(24,24,26)]
def boyakase(x,y,c,sd,r=.034):
    kase(x,y,.0004,r=r,h=.016,col=(.82,.81,.78));m,nt,b=mat('by%d'%sd);b.inputs['Base Color'].default_value=(*[(v/255)**2.2*.80 for v in c],1);b.inputs['Roughness'].default_value=.30;b.inputs['Coat Weight'].default_value=.35;b.inputs['Coat Roughness'].default_value=.12
    n=80;R_=r*.90;V=[]
    for i in range(n+1):
        for j in range(n+1):
            X,Y=(2*i/n-1),(2*j/n-1);X,Y=X*math.sqrt(1-Y*Y/2)*R_,Y*math.sqrt(1-X*X/2)*R_;q=math.hypot(X-.004,Y+.003);V.append((x+X,y+Y,.0098+.0011*math.sin(q/R_*8+math.atan2(Y+.003,X-.004)+2.5*noise.noise(Vector((X*30,Y*30,sd))))*(1-(math.hypot(X,Y)/R_)**4)+.0014*noise.noise(Vector((X*75,Y*75,sd)))))
    obj('b',V,[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)],m,smooth=True);return m
M=[boyakase(x,y,c,i+1) for i,((x,y),c) in enumerate(zip([(-.222,-.196),(-.140,-.212),(-.058,-.194),(.024,-.210)],RK))]
# yassı uçlu fırçalar, ucu boyalı
from mathutils import Matrix
def firca(x,y,rot,mb,col,W_=.016,L=.150,z=.0062):
    sap=simple('sp%f'%x,col,.28,0,Coat_Weight=.7);al_=simple('halka',(.74,.74,.76),.22,1);kl,nt,b=mat('kl%f'%x);b.inputs['Base Color'].default_value=(.42,.27,.13,1);b.inputs['Roughness'].default_value=.6;t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1;mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(20,2400,2400);co=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(co.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],t.inputs[0]);bumps(nt,b,[(t.outputs[0],.8,.0005)])
    bas=set(sc.objects);boru([(-L,.0010),(-L+.004,.0024),(-L*.55,.0052),(-.03,.0040),(-.018,.0042)],sap,40)
    def yas(P,m):
        S=40;v=[]
        for px,a,bb in P:
            for k in range(S):t=2*math.pi*k/S;c_,s_=math.cos(t),math.sin(t);v.append((px,a*math.copysign(abs(c_)**.45,c_),bb*math.copysign(abs(s_)**.7,s_)))
        n=len(P);return obj('ys',v,[(i*S+k,i*S+(k+1)%S,(i+1)*S+(k+1)%S,(i+1)*S+k) for i in range(n-1) for k in range(S)]+[tuple(range(S))[::-1],tuple((n-1)*S+k for k in range(S))],m,smooth=True)
    yas([(-.024,.0044,.0044),(-.010,W_*.46,.0040),(.004,W_*.5,.0032)],al_);yas([(.003,W_*.48,.0028),(.012,W_*.53,.0028),(.020,W_*.52,.0024)],kl);yas([(.018,W_*.535,.0028),(.026,W_*.52,.0023),(.031,W_*.47,.0014),(.0335,W_*.36,.0006)],mb)
    yerles([o for o in sc.objects if o not in bas],x,y,z,rot,0)
firca(-.130,-.278,174,M[0],(.02,.02,.022));firca(-.112,-.316,-177,M[2],(.30,.12,.04),W_=.012,L=.140,z=.0056)
for x,y,r_,i in((.085,-.268,.0042,1),(.097,-.280,.0022,1),(.075,-.284,.0014,1),(-.170,-.262,.0030,0),(.118,-.236,.0018,3)):lathe([(0,r_*.35),(r_*.5,r_*.32),(r_*.85,r_*.18),(r_,.0001)],x,y,.0004,M[i],40)
# boyanmış kumaş rulosu yerine: su kavanozu
cm,_,bc=mat('camk');bc.inputs['Transmission Weight'].default_value=1;bc.inputs['Roughness'].default_value=.01;bc.inputs['IOR'].default_value=1.12;bc.inputs['Specular IOR Level'].default_value=1
sm,_,bs=mat('su');bs.inputs['Base Color'].default_value=(.36,.36,.26,1);bs.inputs['Transmission Weight'].default_value=.55;bs.inputs['Roughness'].default_value=.02;bs.inputs['Coat Weight'].default_value=1
lathe([(0,.0006),(.033,.0006),(.035,.004),(.035,.060),(.0362,.061),(.0374,.060),(.0372,.003),(.034,0),(0,0)],.205,-.215,.0004,cm,100);lathe([(0,.002),(.0345,.004),(.0345,.0396),(.0343,.0400),(.0338,.0401),(0,.0401)],.205,-.215,.0004,sm,100)
makas(.190,-.318,168,z=.0006,L=.110)
area((-.95,.70,.60),(0,0,0),.40,.6,25,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.45,1.0)
cek2(*((e2,'k21rf') if os.environ.get('IKI') else (e,'k21f')),(.0,-.23,1.12),(.0,-.004,0),34.6,roll=0,exp=float(os.environ.get('EX','.25')),f=10)
