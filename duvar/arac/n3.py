from ev import *
random.seed(733)
duvar('wood_table_001',1.0,(.2,.1),.85,.85,.6,kab=.05)
o=bpy.context.object
grup(lambda:defter('n3def.png',.186,.264),-.072,-.150,.0004,11)
e=grup(lambda:dizustu('n3ekran.png',(.52,.52,.535),114,1.0),.124,.150,.0004,-15)
lamba(-.215,.270,-.120,.200,.275,(.62,.58,.50),9,(1,.72,.44),(-.03,-.05,0))
kupa(.222,-.085,-14,'n3logo.png',(.055,.006,.010))
burusuk(-.205,.095,.031,3);burusuk(-.262,.040,.027,8);burusuk(.075,.012,.026,5) if 0 else None
kalem_(.150,-.350,38,(.012,.012,.013))
for i,(x,y,r_,c) in enumerate(((.178,-.235,64,(.115,.006,.014)),(.236,-.252,100,(.012,.012,.013)),(.262,-.190,81,(.22,.22,.225)))):makara(x,y,c,r_,True,z=.0004,H=.046,R0=.0118)
kursun(-.060,-.335,-7,(.10,.006,.012),.0004,L=.13)
area((1.2,.5,1.0),(0,0,0),.9,.9,5.5,(.80,.88,1),False);isik('photo_studio_loft_hall',.16,2.0)
cek3([(e,'n3ekran.png')],(.015,-.70,.74),(.005,-.010,.030),45,roll=float(os.environ.get('RO','4')),exp=float(os.environ.get('EX','.55')),f=9)
