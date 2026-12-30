from masa import *
random.seed(423)
duvar('concrete_wall_008',1.1,(.3,.2),.62,1.0,.5,kab=.05)
PW=.350;PH=PW*3000/2700;e=kagit('k23',-.086,.112,PW,PH,2.2,.0012,(.003,.007,.0,.004),.0007)
CW=.326;CH=CW*2150/2800;AC=-2.6;cx,cy=.082,-.205;zc=.0060;kagit('k23y',cx,cy,CW,CH,AC,zc,(0,0,0,0),.0001)
ra=math.radians(AC)
for u,v in np.load('tex/k23t.npy'):
    X,Y=u*CW,v*CH;stone(cx+X*math.cos(ra)-Y*math.sin(ra)+R(-.0001,.0001),cy+X*math.sin(ra)+Y*math.cos(ra)+R(-.0001,.0001),zc+.0005,.00158,random.choice((0,0,0,1)),.08)
tasdok(.128,-.262,16,.009,zc+.0004);tasdok(.150,-.235,9,.014,zc+.0004)
kase(.190,.205,.0004,r=.040,h=.014,col=(.80,.79,.76))
for i in range(1200):
    q=.034*math.sqrt(random.random());a=R(0,6.283);stone(.190+q*math.cos(a),.205+q*math.sin(a),.0036+R(0,.0062)*(1-(q/.038)**2),R(.0013,.0018),random.choice((0,0,0,1)),.6,any=True)
tasdok(.150,.140,20,.013,.0004);tasdok(.215,.128,12,.016,.0004)
cimbiz(.150,.085,-14,.0004)
kursun(-.232,-.170,-68,(.88,.87,.84),.0004,L=.150);kursun(-.205,-.182,-75,(.02,.02,.025),.0004,L=.140)
tebesir(-.150,-.215,72,(.88,.87,.84),.0004,L=.045);tebesir(-.128,-.262,20,(.70,.70,.72),.0004,L=.032)
area((-.95,.70,.60),(0,0,0),.40,.6,24,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,6,(1,.97,.93),True);isik('photo_studio_loft_hall',.45,1.0)
cek2(e,'k23f',(.0,-.23,1.12),(.0,-.004,0),34.6,roll=0,exp=float(os.environ.get('EX','.25')),f=10)
