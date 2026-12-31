from masa import *
from ev import *
random.seed(852)
duvar('grey_plaster',1.4,(.15,.35),.45,.60,.6,kab=.12)
PW=.400;PH=PW*3350/2700;e=kagit('k85',.000,.040,PW,PH,2.0,.0012,(.004,.008,.003,.010),.0007)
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
R3=((.55,.03,.19),(.38,.012,.11),(.72,.16,.36));Y3=((.42,.006,.014),(.26,.004,.010),(.60,.10,.14));Z3=((.02,.20,.05),(.008,.10,.022))
kase(.252,.165,0,r=.036);kase(.256,.062,0,r=.030);kase(.250,-.028,0,r=.026)
tasl(.252,.165,420,.0125,.0065,R3,1);tasl(.256,.062,320,.0105,.0065,Y3,2);tasl(.250,-.028,200,.0088,.0065,Z3,3)
tasl(.248,-.105,55,.013,.0004,R3+Y3,4);cimbiz(.250,-.165,96,.0006,.125)
makas(-.236,.175,-68,z=.0008,L=.105);kursun(-.238,-.090,84,(.02,.02,.022))
for i,(x,y,r_,c) in enumerate(((-.232,-.215,75,(.42,.02,.14)),(-.226,-.268,98,(.30,.006,.012)))):makara(x,y,c,r_,True,z=.0004,H=.046,R0=.0118)
area((-.95,.50,.75),(0,0,0),.40,.5,24,(1,.96,.90),False);area((-.3,.3,1.4),(0,0,0),1.0,1.0,4,(1,.98,.95),False);isik('photo_studio_loft_hall',.45,2.4)
cek2(e,'k85f',(.0,-.23,1.18),(.0,-.004,0),34.4,roll=1,exp=float(os.environ.get('EX','.20')),f=10)
