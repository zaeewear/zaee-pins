from masa import *
from ev import *
random.seed(752)
duvar('painted_concrete',1.3,(.25,.45),.45,.60,.6,kab=.12)
PW=.400;PH=PW*3350/2700;e=kagit('k75',.034,.040,PW,PH,-1.6,.0012,(.004,.008,.003,.010),.0007)
KR=(.30,.006,.012);YS=(.010,.13,.030)
def tasl(cx,cy,n,s,z,cols,sd):
    rr=random.Random(sd);ms=[simple('cam%d%d'%(sd,i),c,.06,0,Coat_Weight=1.,Specular_IOR_Level=.9) for i,c in enumerate(cols)]
    V={i:([],[]) for i in range(len(ms))}
    for k in range(n):
        x,y=rr.gauss(cx,s),rr.gauss(cy,s);r=rr.uniform(.0013,.0021);i=rr.randrange(len(ms));v,f=V[i];b=len(v);d=math.hypot(x-cx,y-cy)/s;h=z+max(0,(1.6-d))*.0024*min(1,n/250)*rr.random();a0=rr.random()*6;tx,ty=rr.gauss(0,.18),rr.gauss(0,.18);P=[]
        for R_,hh in((1.,0),(1.,.18),(.62,.75)):
            for q in range(10):
                u=a0+q*math.pi/5;P.append((r*R_*math.cos(u),r*R_*math.sin(u),r*hh))
        P=[(x+p[0],y+p[1],h+p[2]+p[0]*tx+p[1]*ty+r*.25*0+.0002) for p in P];v+=P
        for L in(0,1):f+=[(b+L*10+q,b+L*10+(q+1)%10,b+L*10+10+(q+1)%10,b+L*10+10+q) for q in range(10)]
        f.append(tuple(b+20+q for q in range(10)))
    for i,(v,f) in V.items():
        if v:obj('ts%d'%i,v,f,ms[i],smooth=False)
R3=((.42,.006,.014),(.26,.004,.010),(.60,.10,.14));Y3=((.02,.20,.05),(.008,.10,.022),(.20,.42,.10))
kase(-.232,.150,0,r=.036);kase(-.236,.045,0,r=.036)
tasl(-.232,.150,420,.0125,.0065,R3,1);tasl(-.236,.045,420,.0125,.0065,Y3,2)
tasl(-.215,-.045,60,.014,.0004,R3+Y3,3)
cimbiz(-.232,-.110,78,.0006,.125)
makas(-.225,-.262,52,z=.0008,L=.105);kursun(.255,-.120,97,(.02,.02,.022))
for i,(x,y,r_,c) in enumerate(((.262,.180,75,(.30,.006,.012)),(.262,.125,98,(.010,.13,.030)))):makara(x,y,c,r_,True,z=.0004,H=.046,R0=.0118)
area((.95,.55,.70),(0,0,0),.40,.5,24,(1,.96,.90),False);area((-.3,.3,1.4),(0,0,0),1.0,1.0,4,(1,.98,.95),False);isik('photo_studio_loft_hall',.45,2.4)
cek2(e,'k75f',(.0,-.23,1.18),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.20')),f=10)
