from ev import *
random.seed(752)
duvar('concrete_floor_worn_001',1.0,(.15,.25),.25,.85,.6,kab=.12)
def A4(fn,x,y,rot,z,yatay=True,kiv=(0,.004,.003,0),d=.0007):
    w,h=(.297,.210) if yatay else (.210,.297);return kagit(fn,x,y,w,h,rot,z,kiv,d)
A4('a4d',.150,-.205,12,.0012,False,(.003,.0,.004,.002));A4('a4b',-.225,.215,17,.0014,True,(0,.005,.006,0))
A4('a4c',-.110,-.165,-13,.0046,False,(.004,.0,.0,.004));A4('a4a',.010,.125,-8,.0085,True,(.004,.005,.0,.006))
e=grup(lambda:tablet('a4t.png',.250,.180),.262,.140,.0004,-27)
# tablet kalemi
def pk():
    by=simple('pb',(.86,.86,.87),.28,0,Coat_Weight=.5);boru([(0,.0022),(.001,.0036),(.003,.0043),(.135,.0043)],by,48);boru([(.135,.0043),(.146,.0026),(.150,.0017)],by,48);boru([(.150,.0016),(.1545,.0009),(.1555,.0003)],simple('pu',(.55,.55,.57),.45),30)
grup(pk,.275,-.010,.0047,-38)
kalem_(-.190,-.345,-28,(.012,.012,.013))
makas(-.300,-.060,70,z=.0006,L=.105)
for i,(x,y,r_,c) in enumerate(((.318,-.150,70,(.30,.30,.31)),(.300,-.215,100,(.012,.012,.013)))):makara(x,y,c,r_,True,z=.0004,H=.046,R0=.0118)
kupa(.245,.345,200,'imza-k.png')
area((-1.5,.9,1.5),(0,0,0),.9,.9,46,(1,.975,.94),False);isik('photo_studio_loft_hall',.42,2.4)
for q_ in sc.objects:
    if q_.type=='MESH' and any(m_ and m_.use_nodes and any(getattr(n_,'image',None) and n_.image.filepath.split('/')[-1] in('a4a.png','a4b.png','a4c.png','a4d.png') for n_ in m_.node_tree.nodes) for m_ in q_.data.materials):
        for m_ in q_.data.materials:
            for n_ in m_.node_tree.nodes:
                if n_.type=='BSDF_PRINCIPLED':n_.inputs['Specular IOR Level'].default_value=.05
cek3([(e,'a4t.png')],(.045,-.52,1.02),(.005,-.022,.0),42,roll=float(os.environ.get('RO','5')),exp=float(os.environ.get('EX','.34')),f=9)
