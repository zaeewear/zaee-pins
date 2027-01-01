from ev import *
random.seed(1454)
duvar('grey_plaster',1.4,(.45,.20),.42,.75,.6,kab=.10)
def A4(fn,x,y,rot,z,yatay=True,kiv=(0,.004,.003,0),d=.0007):
    w,h=(.297,.210) if yatay else (.210,.297);return kagit(fn,x,y,w,h,rot,z,kiv,d)
A4('i4d',-.215,.150,-10,.0012,False,(.002,.004,.0,.003));A4('i4b',.160,.225,-7,.0014,True,(0,.004,.006,0))
A4('i4c',.200,-.135,8,.0048,False,(.004,.0,.0,.006));A4('i4a',-.050,-.010,-5,.0088,True,(.005,.004,.0,.007))
e=grup(lambda:tablet('i4t.png',.250,.180),-.150,-.270,.0006,12)
def pk():
    by=simple('pb',(.04,.04,.043),.30,0,Coat_Weight=.5);boru([(0,.0022),(.001,.0036),(.003,.0043),(.135,.0043)],by,48);boru([(.135,.0043),(.146,.0026),(.150,.0017)],by,48);boru([(.150,.0016),(.1545,.0009),(.1555,.0003)],simple('pu',(.55,.55,.57),.45),30)
grup(pk,.060,-.345,.0006,100)
kupa(-.060,.315,140,'imza-k.png',(.03,.03,.032));makas(.215,-.375,160,z=.0006,L=.105)
for i,(x,y,r_,c) in enumerate(((.265,.085,75,(.02,.02,.022)),(.318,.070,98,(.52,.53,.56)))):makara(x,y,c,r_,True,z=.0004,H=.046,R0=.0118)
sun(Vector((.60,-.45,-1.0)),2.0,(1,.94,.85));isik('photo_studio_loft_hall',.42,.9)
for q_ in sc.objects:
    if q_.type=='MESH':
        for m_ in q_.data.materials:
            if m_ and m_.use_nodes and any(getattr(n_,'image',None) and n_.image.filepath.split('/')[-1][:2]=='i4' and 'i4t' not in n_.image.filepath for n_ in m_.node_tree.nodes):
                for n_ in m_.node_tree.nodes:
                    if n_.type=='BSDF_PRINCIPLED':n_.inputs['Specular IOR Level'].default_value=.05
cek3([(e,'i4t.png')],(.030,-.50,1.04),(-.002,-.022,.0),42,roll=float(os.environ.get('RO','-3')),exp=float(os.environ.get('EX','.10')),f=9)
