from ev import *
random.seed(1429)
duvar('painted_concrete',1.5,(.60,.20),.45,.85,.7,kab=.10)
w,h=.215,.295
def dz(x):
    a=abs(x)/w;T=.0088 if x<0 else .0050;return .0006+T*(1-math.exp(-a/.035))+.0062*math.sin(min(1,a*1.02)*math.pi)**.9*math.exp(-a*1.0)*(1.5 if x>0 else 1.2)-.0015*a**3*(1 if x<0 else 1.3)
def dergi():
    xs=np.r_[-np.linspace(1,0,90)**1.5,np.linspace(0,1,90)[1:]**1.5]*w;ys=np.linspace(-h/2,h/2,50);V=[];U=[]
    for x in xs:
        for y in ys:V.append((x,y,dz(x)+(.0006+.0004*math.sin(y*17+x*12))*(abs(x)/w)**2));U.append(((x+w)/(2*w),(y+h/2)/h))
    n=len(ys);F_=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(len(xs)-1) for j in range(n-1)]
    m=resim('drg','tex/d93.png',.42,sp=.16);obj('drg',V,F_,m,uv=U)
    C=[(.75,.75,.76),(.10,.10,.11),(.62,.62,.64),(.30,.31,.34),(.82,.82,.82),(.16,.15,.16),(.55,.56,.58)];pm=[simple('yy%d'%i,c,.6) for i,c in enumerate(C)]
    for sg,N in((-1,15),(1,8)):
        for i in range(N):
            s=(i+.3)/N;ex=(.0050 if sg<0 else .0022)*(1-s)**1.2+random.uniform(0,.0007);V=[]
            for x in np.linspace(.0,1,24)**1.4*w:
                z=.0004+(dz(sg*max(x,1e-6))-.0004)*s-.00012;xx=sg*(x+ex*(x/w)**3)
                V+=[(xx,-h/2-random.uniform(0,.0001)-.0003*(1-s),z),(xx,h/2+.0003*(1-s),z)]
            obj('yp',V,[(2*q,2*q+2,2*q+3,2*q+1)[::sg] for q in range(23)],pm[random.randrange(7) if i else 1])
grup(dergi,0,0,.0004,float(os.environ.get('RT','-9')))
kupa(-.205,.225,30,'imza-k.png',(.030,.030,.032));kursun(.165,-.225,-8,(.02,.02,.022),.0004,L=.16)
# şerit ışıklar: sayfada parlak bantlar
area((-1.0,.7,1.0),(0,0,0),.35,.35,17,(1,.99,.97),False);isik('photo_studio_loft_hall',.36,.6)
shoot((-.02,-.24,1.20),(.004,.002,0),28.5,roll=-1,exp=float(os.environ.get('EX','.30')),fstop=11)
