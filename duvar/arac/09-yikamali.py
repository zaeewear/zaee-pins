from atolye import *
random.seed(95)
for o in [o for o in sc.objects if o.name.split('.')[0]=='box']:bpy.data.objects.remove(o)  # kütüphanenin karanlık odası pencere yansımasını kesiyor
ZN='acid-wash-nmtnakisli-oversize-zipp-hoodie';AN_='acid-wash-andy-nakisli-oversize-premium';SW='acid-wash-oversize-sweatshirt';TR='acid-wash-premium-triko-kazak';EN='esntil-baskli-yikamali-oversize-sweatshirt';HM='her-mevsim-giyilebilen-oversize-yikamali-hoodie';BR='brklyn-acid-wash-baskili-oversize-premium-tisort';VS='vintage-star-oversize-yikamali-tisort';SO='silent-order-oversize-yikamali-tisort';JN='vintage-wash-nakisli-oversize-baggy-jean-pantolon';PL='plz-yikamali-aplikeli-oversize-sweatshirt';VT='vintage-washed-tasli-oversize-t-shirt'
BL=(52,84,132);RD=(150,52,60);GR=(60,108,92);SI=(96,100,112);OR=(196,116,62);MO=(118,72,140)
L=[('a0',ZN,0,'Acid Wash NMT',RD),('a1',SW,0,'Acid Wash Sweat',BL),('a2',AN_,7,'Andy Nakışlı',GR),('a3',SW,7,'Acid Wash Sweat',OR),('a4',TR,2,'Premium Triko',BL),('a5',HM,0,'Yıkamalı Hoodie',SI),('a6',SO,7,'Silent Order',MO),('a7',EN,5,'ESNTİL Sweat',SI),('a8',BR,8,'BRKLYN',GR)]
for k,(n,s,i,t,c) in enumerate(L):aqua(n,s,i,900,1150,t,c,(.04,.04,.96,.98),seed=k+3)
swatch('b0',HM,2,(.02,.25,.62,.72));swatch('b1',ZN,5,(.55,.30,1,.70));swatch('b2',AN_,2,(.25,.60,.95,1));swatch('b3',EN,2,(.35,.55,.95,.95));swatch('b4',VT,2,(.05,.35,.7,.85));swatch('b5',PL,2,(.10,.25,.80,.75))
p=Image.new('L',(2600,900),0);d=ImageDraw.Draw(p);f=F('SairaStencilOne.ttf',760);bb=d.textbbox((0,0),'YIKAMA',font=f);l=Image.new('L',(bb[2]-bb[0],bb[3]-bb[1]),0);ImageDraw.Draw(l).text((-bb[0],-bb[1]),'YIKAMA',font=f,fill=255);p.paste(l.resize((2560,860)),(20,20));p.filter(ImageFilter.GaussianBlur(1.5)).save('tex/boya.png')
FL=wetfloor('boya',-.71,.67,.44,.90,.53,a=(.17,.168,.16),b_=(.09,.088,.085),pcol=(.66,.64,.58));box(-6,6,-4,8,-.2,0,FL,0)
def pr(n,x,y,w,rot,cu,z=.0012,wv=.0035):sheet3(n,x,y,w,w*1150/900,rot,z,cu,wv,.62,True,sp=.3,thick=.0009)
pr('a0',-.345,-.115,.27,7,(.02,.01,.0,.03));pr('a1',-.02,-.16,.27,-5,(.0,.035,.012,.0));pr('a2',.325,-.12,.27,9,(.015,.0,.0,.025))
pr('a3',-.50,.265,.255,-9,(.03,.0,.01,.0));pr('a4',-.150,.255,.245,4,(.0,.02,.0,.012));pr('a6',.185,.235,.25,-6,(.012,.0,.02,.0));pr('a7',.53,.285,.255,8,(.0,.03,.0,.01))
pr('a5',-.20,-.52,.26,-8,(.012,.02,.0,.0));pr('a8',.165,-.525,.26,5,(.02,.0,.0,.0))
def sw(n,x,y,w,rot,z=.0016):sheet3(n,x,y,w,w,rot,z,(R(0,.006),R(0,.01),R(0,.006),R(0,.01)),.0045,.95,True,sp=.15,thick=.0016)
sw('b1',-.50,-.305,.115,18);sw('b2',.075,.025,.105,-14,.007);sw('b3',.40,-.345,.12,12);sw('b0',-.315,.385,.11,-20);sw('b4',.375,.115,.105,25,.007);sw('b5',-.018,-.392,.085,9,.0008)
# kova
zn=simple('kova',(.52,.54,.55),.32,1);nt=zn.node_tree;b=nt.nodes['Principled BSDF'];nt.links.new(ramp(nt,noisen(nt,14,6),.35,.65,.22,.5),b.inputs['Roughness'])
kx,ky=.86,.80;lathe([(0,.004),(.115,.004),(.118,.0),(.121,.004),(.150,.115),(.153,.118),(.150,.121),(.163,.262),(.169,.266),(.169,.272),(.163,.273),(.159,.266),(.117,.010),(0,.010)],kx,ky,0,zn);lathe([(0,.215),(.1535,.215)],kx,ky,0,simple('boyasu',(.012,.028,.085),.04))
for s in(-1,1):
    e=[(kx+s*.163*math.cos(.5),ky+s*.163*math.sin(.5),.262)]
strand([(kx+.166*math.cos(a+.5),ky+.166*math.sin(a+.5)-.12*math.sin(a),.262-.05*math.sin(a)) for a in np.linspace(0,math.pi,30)],.003,zn)
# damlalar
wt=glassmat(0,.0)
for _ in range(150):
    x,y=R(-.75,.75),R(-.75,.95);r_=R(.0015,.0048);o=lathe([(0,r_*.55),(r_*.5,r_*.48),(r_*.85,r_*.25),(r_,0)],x,y,.0002,wt,16)
# yan pencere ışığı + yansıma
D=(.62,-.36,-.66);sun(D,5.5,(1,.93,.82),.7);_o=set(sc.collection.objects)
gobo(D,-.80,1.15,-.72,1.25,3,2,.06,1.9)
for o in set(sc.collection.objects)-_o:o.visible_camera=False;o.visible_glossy=False;o.visible_diffuse=False
wm,nt,b=mat('pencere');b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Emission Color'].default_value=(.80,.90,1,1);b.inputs['Emission Strength'].default_value=4.5
for ix in range(6):
    for iz in range(4):
        x=-1.9+ix*.64;z=.75+iz*.52;obj('cam',[(x,3.4,z),(x+.58,3.4,z),(x+.58,3.4,z+.46),(x,3.4,z+.46)],[(0,3,2,1)],wm,smooth=False)
world('warehouse.exr',.38,1.2)
shoot((.02,-1.20,1.22),(.015,.075,0),50,roll=-1,exp=.0,fstop=3.5,focus=1.68)
