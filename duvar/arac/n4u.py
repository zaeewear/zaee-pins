from ev import *
random.seed(1252)
duvar('concrete_floor_worn_001',1.4,(.30,.15),.70,.75,.6,kab=.05)
def A4(fn,x,y,rot,z,yatay=True,kiv=(0,.004,.003,0),d=.0007):
    w,h=(.297,.210) if yatay else (.210,.297);return kagit(fn,x,y,w,h,rot,z,kiv,d)
A4('u4d',.215,.145,12,.0012,False,(.002,.004,.0,.003));A4('u4b',-.165,.215,8,.0014,True,(0,.004,.006,0))
A4('u4c',-.175,-.105,-9,.0048,False,(.004,.0,.0,.006));A4('u4a',.050,-.020,4,.0088,True,(.005,.004,.0,.007))
e=grup(lambda:tablet('u4t.png',.250,.180),.155,-.265,.0006,-13)
def pk():
    by=simple('pb',(.04,.04,.043),.30,0,Coat_Weight=.5);boru([(0,.0022),(.001,.0036),(.003,.0043),(.135,.0043)],by,48);boru([(.135,.0043),(.146,.0026),(.150,.0017)],by,48);boru([(.150,.0016),(.1545,.0009),(.1555,.0003)],simple('pu',(.55,.55,.57),.45),30)
grup(pk,-.030,-.330,.0006,72)
kupa(.050,.300,40,'n3logo.png',(.70,.69,.66));makas(-.225,-.345,40,z=.0006,L=.105)
for i,(x,y,r_,c) in enumerate(((-.335,.040,75,(.06,.075,.03)),(-.335,-.250,98,(.40,.31,.18)))):makara(x,y,c,r_,True,z=.0004,H=.046,R0=.0118)
sun(Vector((-.55,-.55,-1.0)),2.0,(1,.93,.83));isik('photo_studio_loft_hall',.42,.9)
for q_ in sc.objects:
    if q_.type=='MESH':
        for m_ in q_.data.materials:
            if m_ and m_.use_nodes and any(getattr(n_,'image',None) and n_.image.filepath.split('/')[-1][:2]=='u4' and 'u4t' not in n_.image.filepath for n_ in m_.node_tree.nodes):
                for n_ in m_.node_tree.nodes:
                    if n_.type=='BSDF_PRINCIPLED':n_.inputs['Specular IOR Level'].default_value=.05
cek3([(e,'u4t.png')],(-.030,-.50,1.04),(-.002,-.022,.0),42,roll=float(os.environ.get('RO','3')),exp=float(os.environ.get('EX','.10')),f=9)
