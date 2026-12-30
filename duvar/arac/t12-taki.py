from masa import *
random.seed(212)
duvar('dark_wood',.8,(.35,.1),.60,.8,.5,kab=.05)
kagit('k12s',-.012,.112,.205,.1577,3.5,.0006,(.006,.010,0,0),.0004)
# siyah kadife kuyumcu altlığı
kd,nk,bk=mat('kadife');bk.inputs['Base Color'].default_value=(.006,.006,.007,1);bk.inputs['Roughness'].default_value=.95;bk.inputs['Specular IOR Level'].default_value=.1;bk.inputs['Sheen Weight'].default_value=.35;bk.inputs['Sheen Roughness'].default_value=.35;bk.inputs['Sheen Tint'].default_value=(.5,.5,.55,1);bumps(nk,bk,[(noisen(nk,2600,3),.35,.0004),(noisen(nk,60,3),.10,.0008)])
PX,PY,PW,PH,PR=.012,-.062,.236,.222,math.radians(-2.5);r_=.007
def pz(u,t,px,py):
    e=min(u*PW,(1-u)*PW,t*PH,(1-t)*PH);q=max(0,1-e/r_);return .0135-.0125*(1-math.sqrt(max(0,1-q*q)))+.0004*noise.noise(Vector((px*40,py*40,1)))
o=grid('kad',PX,PY,PW,PH,PR,pz,kd,200,190);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
# kolyenin kendisi
KW=.176;im=Image.open('tex/k12.png');KH=KW*im.height/im.width
e=grid('k12',PX-.006,PY,KW,KH,PR+math.radians(3),lambda u,t,px,py:.0163,pmat('k12',.35,True,.4)[0],4,4);SH=grid('k12g',PX-.006,PY,KW*.996,KH*.996,PR+math.radians(3),lambda u,t,px,py:.0150,pmat('k12',.6,True,.2)[0],4,4)
# taş kâsesi, saçılan taşlar, cımbız
kase(.112,.098,.0004,r=.0235,h=.009,col=(.80,.79,.76))
for i in range(420):
    q=.0195*math.sqrt(random.random());a=R(0,6.283);stone(.112+q*math.cos(a),.098+q*math.sin(a),.0004+.0030+R(0,.0045)*(1-(q/.023)**2),R(.0009,.0014),random.choice((0,0,1,2)),.6,any=True)
tasdok(-.008,-.004,16,.009,.0138,r=(.0009,.0014));tasdok(.112,.066,9,.010,.0006,r=(.0009,.0013))
cimbiz(.034,-.092,112,.0142,L=.092)
kursun(-.118,.060,82,(.02,.02,.022),.0012,L=.150) if 0 else kursun(-.138,-.045,86,(.02,.02,.022),.0002,L=.150)
# büyüteç (kuyumcu lupu)
kr=simple('krom',(.72,.72,.74),.16,1);sy=simple('lup',(.012,.012,.013),.35,0,Coat_Weight=.6)
lathe([(.0088,0),(.0118,0),(.0122,.0006),(.0122,.0135),(.0118,.0142),(.0098,.0142),(.0092,.0128),(.0088,.0100)],.1125,.024,.0137,sy,90)
lathe([(.0122,.004),(.0127,.0044),(.0127,.0096),(.0122,.010)],.1125,.024,.0137,kr,90)
cm,ncc,bc=mat('cam');bc.inputs['Transmission Weight'].default_value=1;bc.inputs['Roughness'].default_value=.0;bc.inputs['IOR'].default_value=1.5
lathe([(0,.0125),(.004,.0123),(.0088,.0112),(.0091,.0100),(.0088,.0088),(.004,.0078),(0,.0076)],.1125,.024,.0137,cm,90)
area((-.55,.38,.42),(0,0,0),.26,.38,10.5,(1,.95,.88),True);area((.2,.15,.9),(0,0,0),.6,.6,2.2,(1,.97,.93),False);isik('photo_studio_loft_hall',.42,1.0)
cek2(e,'k12f',(.0,-.135,.735),(.0,-.0,.004),29.0,roll=.4,exp=float(os.environ.get('EX','0')),f=11)
