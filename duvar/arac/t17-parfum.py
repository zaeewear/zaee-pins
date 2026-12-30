from masa import *
random.seed(417)
duvar('concrete_wall_006',1.1,(.2,.3),.75,1.35,.5,kab=.05)
e2=kagit('k17r',.062,.232,.420,.420*1500/2600,-3.0,.0008,(.003,.006,0,0),.0006)
PW=.318;PH=PW*3200/2500;e=kagit('k17',-.098,-.115,PW,PH,2.4,.0028,(0,.008,.004,.010),.0009)
cam,nc,bc=mat('cam');bc.inputs['Base Color'].default_value=(.96,.98,.98,1);bc.inputs['Transmission Weight'].default_value=1;bc.inputs['Roughness'].default_value=.02;bc.inputs['IOR'].default_value=1.12;bc.inputs['Specular IOR Level'].default_value=1
kap=simple('kapak',(.012,.012,.013),.32,0,Coat_Weight=.3);kr=simple('krom',(.82,.82,.83),.10,1);alt=simple('altin',(.85,.62,.25),.18,1)
def sivi(n,c):
    m,nt,b=mat('sv'+n);b.inputs['Base Color'].default_value=(*[(v/255)**2.2 for v in c],1);b.inputs['Transmission Weight'].default_value=.55;b.inputs['Roughness'].default_value=.03;b.inputs['IOR'].default_value=1.33;b.inputs['Coat Weight'].default_value=1;return m
# yatan numune tüpleri: şişelerin renkleri
RK=[('teal',(4,150,138)),('altin',(252,205,80)),('kizil',(205,62,24)),('mor',(128,48,150)),('kirmizi',(211,4,22)),('kehribar',(205,110,14))]
for i,(n,c) in enumerate(RK):
    r=.0085;x=.108+[0,.003,-.002,.002,-.001,.003][i];y=.040-i*.0335;ro=[2,-3,1.5,-1,3,-2][i]
    yerles([boru([(0,.001),(.0008,r*.86),(.003,r),(.086,r),(.090,r*.72),(.096,r*.70)],cam,64),boru([(.0015,.0005),(.0022,r*.80),(.004,r*.90),(.066,r*.90),(.0664,.0005)],sivi(n,c),64),boru([(.093,r*.60),(.0935,r*1.02),(.112,r*1.02),(.1135,r*.90),(.1137,.0002)],kap,64),boru([(.0905,r*1.04),(.0935,r*1.06),(.0940,r*1.04)],alt,64)],x,y,r+.0006,ro,0)
# damlalık
yerles([boru([(0,.0004),(.001,.0010),(.018,.0014),(.026,.0034),(.082,.0034)],cam,40),boru([(.020,.0008),(.027,.0026),(.050,.0026),(.0502,.0002)],sivi('d',(4,150,138)),40),boru([(.078,.0058),(.080,.0064),(.092,.0064),(.094,.0058)],alt,50),boru([(.093,.0054),(.100,.0060),(.118,.0062),(.126,.0050),(.1295,.0030),(.1305,.0002)],kap,50)],.120,-.205,.0066,-8,0)
# damlalar
for x,y,r_ in((.108,-.196,.0034),(.099,-.206,.0020),(.112,-.214,.0013)):lathe([(0,r_*.55),(r_*.5,r_*.48),(r_*.85,r_*.26),(r_,.0001)],x,y,.0004,sivi('p%f'%x,(4,150,138)),48)
# koku çubukları
m,nt,b=mat('blot');b.inputs['Base Color'].default_value=(.82,.80,.75,1);b.inputs['Roughness'].default_value=.95;bumps(nt,b,[(noisen(nt,1500,2),.2,.0002)])
for x,y,ro in((.165,-.262,-24),(.172,-.282,-13),(.176,-.303,-3)):
    a=math.radians(ro);box(-.068,.068,-.0052,.0052,0,.0006,m,.0002).matrix_world=__import__('mathutils').Matrix.Translation((x,y,.0006+.0007*((ro+24)/10)))@__import__('mathutils').Matrix.Rotation(a,4,'Z')
area((-.95,.70,.60),(0,0,0),.40,.6,25,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.45,1.0)
cek2(*((e2,'k17rf') if os.environ.get('IKI') else (e,'k17f')),(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.30')),f=10)
