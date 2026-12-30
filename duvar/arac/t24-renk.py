from masa import *
random.seed(424)
duvar('plywood',1.2,(.35,.05),.92,1.0,.5,kab=.08)
PW=.436;PH=PW*3350/3000;e=kagit('k24',-.006,.084,PW,PH,-1.6,.0010,(.003,.008,.002,.010),.0007)
RK=[(20,20,22),(198,198,200),(14,24,66),(112,16,30),(244,150,176)]
def lin(c,k=.9):return tuple((v/255)**2.2*k for v in c)
for i,c in enumerate(RK):kursun(-.226+[0,.014,-.004,.010,.003][i],-.205-.0215*i,[2,-3,3,-2,4][i],lin(c),.0004,L=[.165,.146,.160,.138,.158][i],uc=lin(c))
# kalem talaşları: kenarı boyalı, kıvrık yelpaze
def talas(x,y,rot,c,sd,tur=1.5,r0=.0035,w_=.0068):
    random.seed(sd);m1=simple('tl%d'%sd,(.70,.50,.30),.75,0);m2=simple('tk%d'%sd,lin(c),.35,0);bas=set(sc.objects);n=int(150*tur);S=10;V=[];ph=random.random()*6
    for i in range(n+1):
        u=i/n;t=u*tur*2*math.pi;ew=min(1,u*7,(1-u)*7)**.6*w_;kr=.0009*math.sin(t*9+ph)
        for k in range(S+1):
            q=k/S;r=r0*(1+.10*u)+q*ew;V.append((r*math.cos(t),r*math.sin(t),.0010+.0032*u*tur*.5+q*(.0034+kr)+(.0006*math.sin(t*2+ph))))
    F1=[(i*(S+1)+k,(i+1)*(S+1)+k,(i+1)*(S+1)+k+1,i*(S+1)+k+1) for i in range(n) for k in range(S-2)];F2=[(i*(S+1)+k,(i+1)*(S+1)+k,(i+1)*(S+1)+k+1,i*(S+1)+k+1) for i in range(n) for k in(S-2,S-1)]
    for F,m in((F1,m1),(F2,m2)):
        o=obj('tal',V,F,m,smooth=True);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.00022
    
    yeni=[o for o in sc.objects if o not in bas]
    for o in yeni:o.scale=(1.35,)*3
    bpy.context.view_layer.update();yerles(yeni,x,y,.0004,rot)
for i,(x,y,rot,c,t,r_) in enumerate([(.012,-.214,20,4,1.35,.0036),(.050,-.240,140,2,1.2,.0030),(.022,-.262,250,3,1.45,.0034),(.064,-.204,310,0,.8,.0040),(.060,-.282,60,4,.7,.0038),(.004,-.302,10,1,1.1,.0030)]):talas(x,y,rot,RK[c],50+i,t,r_)
for i in range(130):
    c=lin(random.choice(RK));x=random.gauss(.035,.030);y=random.gauss(-.252,.030);lathe([(0,.0004),(R(.0002,.0006),.0002),(R(.0003,.0007),0)],x,y,.0004,simple('toz%d'%(i%10),c if i%2 else (.62,.44,.27),.8,0),7)
for i,c in enumerate(RK):makara(.104+.036*i,-.222+[0,.004,-.003,.003,0][i],lin(c,.85),90+[4,-3,5,-4,2][i],True,z=.0004,H=.046,R0=.0118)
makas(.190,-.300,168,z=.0006,L=.110)
area((-.95,.70,.60),(0,0,0),.40,.6,25,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.45,1.0)
cek2(e,'k24f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.20')),f=10)
