from ev import *
random.seed(744)
duvar('plywood',1.0,(.15,.25),.55,.34,.4,kab=.04)
# arka duvar ve ışık şeridi
YD=.470;dm,nt,b=mat('dv');b.inputs['Base Color'].default_value=(.62,.62,.64,1);b.inputs['Roughness'].default_value=.9;bumps(nt,b,[(noisen(nt,220,5),.25,.0010),(noisen(nt,18,4),.2,.002)])
obj('dv',[(-1.5,YD,-.02),(1.5,YD,-.02),(1.5,YD,1.6),(-1.5,YD,1.6)],[(0,1,2,3)],dm,smooth=False)
def alan_(loc,to,sx,sy,e,c):area(loc,to,sx,sy,e,c,False)
alan_((-.10,YD-.055,.030),(-.10,YD+.02,.12),1.3,.012,1.7,(.10,.16,1.));alan_((-.75,YD-.055,.03),(-.75,YD,.10),.5,.012,.8,(.42,.10,1.))
def A4(fn,x,y,rot,z,yatay=True,kiv=(0,.004,.003,0),d=.0007):
    w,h=(.297,.210) if yatay else (.210,.297);return kagit(fn,x,y,w,h,rot,z,kiv,d)
A4('n4d',-.035,-.290,14,.0012,False,(.003,.0,.004,.002));A4('n4b',.225,.085,-24,.0014,True,(0,.005,.006,0))
A4('n4c',-.012,-.022,-9,.0050,False,(.004,.0,.0,.004));A4('n4e',.205,-.200,-21,.0066,False,(.002,.006,.004,.0));A4('n4a',.050,.165,11,.0095,True,(.004,.005,.0,.006))
e=grup(lambda:tablet('n4t.png',.250,.180),-.212,.090,.0004,24)
# tablet kalemi
def pk():
    by=simple('pb',(.86,.86,.87),.28,0,Coat_Weight=.5);boru([(0,.0022),(.001,.0036),(.003,.0043),(.135,.0043)],by,48);boru([(.135,.0043),(.146,.0026),(.150,.0017)],by,48);boru([(.150,.0016),(.1545,.0009),(.1555,.0003)],simple('pu',(.55,.55,.57),.45),30)
grup(pk,-.300,-.055,.0047,14)
# mezura: kutusu ve şeridi
sy=simple('mzk',(.012,.012,.014),.35,0,Coat_Weight=.4);lathe([(0,.0005),(.026,.0005),(.0275,.002),(.0275,.013),(.0262,.0152),(.012,.0158),(.0105,.0150),(0,.0150)],-.262,-.135,.0002,sy,120)
mezura([(-.240,-.150,.003),(-.215,-.170,.0),(-.200,-.205,0),(-.215,-.245,.0),(-.255,-.262,.0),(-.290,-.240,0),(-.298,-.205,.0)],(232,232,228),.0125,.0012)
kalem_(.030,-.415,24,(.012,.012,.013))
# monitör
def mon():
    p=simple('mp',(.010,.010,.011),.45);w,h=.615,.355;yuv(w,h,.004,-.018,0,p,.002,0,h/2);return dort(w-.014,h-.014,.0003,resim('mekr','tex/n4m.png',.32,1.0,sp=.3),0,h/2)
em=grup(mon,.215,.375,.105,-9,84)
kr=simple('may',(.012,.012,.013),.4,.3);yuv(.20,.15,.008,.0003,.007,kr,.001,.225,.415);b_=boru([(0,.017),(.16,.017)],kr,40);b_.matrix_world=Matrix.Translation((.225,.440,0))@Matrix.Rotation(-math.pi/2,4,'Y')
kupa(-.330,.265,-25,'imza-k.png')
area((-.9,-.35,1.15),(0,0,0),.55,.55,24,(1,.90,.78),False);isik('photo_studio_loft_hall',.16,1.2)
for q_ in sc.objects:
    if q_.type=='MESH' and any(m_ and m_.use_nodes and any(getattr(n_,'image',None) and 'n4' in n_.image.filepath and n_.image.filepath.split('/')[-1] in('n4a.png','n4b.png','n4c.png','n4d.png','n4e.png') for n_ in m_.node_tree.nodes) for m_ in q_.data.materials):
        for m_ in q_.data.materials:
            for n_ in m_.node_tree.nodes:
                if n_.type=='BSDF_PRINCIPLED':n_.inputs['Specular IOR Level'].default_value=.05
cek3([(e,'n4t.png'),(em,'n4m.png')],(-.045,-.73,.88),(-.008,-.030,.02),46,roll=float(os.environ.get('RO','-9')),exp=float(os.environ.get('EX','.12')),f=9)
