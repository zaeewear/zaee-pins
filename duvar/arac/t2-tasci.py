from masa import *
random.seed(52)
duvar('wood_table_001',1.5,(.1,.3),.70,.90,.35,kab=.05)
AC=-3.2;PW,PH=.470,.5806;e=kagit('k2',0,.004,PW,PH,AC,.0010,(.012,.004,.006,0));zp=.0034
# çizim tarafındaki yıldıza gerçek taşlar
ra=math.radians(AC)
for u,v in np.load('tex/k2tas.npy'):
    X,Y=u*PW,v*PH;stone(X*math.cos(ra)-Y*math.sin(ra)+R(-.0002,.0002),.004+X*math.sin(ra)+Y*math.cos(ra)+R(-.0002,.0002),.0026,.00165,random.choice((0,0,0,1)),.10)
tasdok(-.165,.012,26,.012,.0028);tasdok(-.19,-.01,14,.02,.0028)
cimbiz(-.262,.075,-18,.0030)
kase(.235,-.232,.0040);
for i in range(1100):
    q=R(0,.029)*math.sqrt(random.random())/.8 if 0 else .030*math.sqrt(random.random());a=R(0,6.283);stone(.235+q*math.cos(a),-.232+q*math.sin(a),.0040+.0034+R(0,.0062)*(1-(q/.034)**2),R(.0013,.0018),random.choice((0,0,0,1)),.6,any=True)
tasdok(.19,-.262,16,.016,.0034)
tebesir(.262,.115,72,(.80,.36,.44),.0002);tebesir(.279,.105,95,(.88,.87,.84),.0002);tebesir(.268,.036,20,(.62,.22,.30),.0002,L=.034)
kursun(-.286,-.25,78,(.80,.79,.76),.0002)
makara(-.268,.285,(.80,.38,.46),z=.0002);makara(.283,.292,(.62,.62,.64),z=.0002)
zipbag(-.262,-.302,.10,.13) if 0 else None
area((-.95,.62,.60),(0,0,0),.40,.6,24,(1,.92,.82),True);area((.25,.25,1.5),(0,0,0),1.1,1.1,7,(1,.97,.93),True);isik('photo_studio_loft_hall',.42,1.0)
cek2(e,'k2f',(.0,-.20,1.16),(.0,-.006,0),33.6,roll=.5,exp=float(os.environ.get('EX','0')),f=11)
