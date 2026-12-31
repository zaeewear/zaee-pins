from ev import *
random.seed(1353)
duvar('oak_veneer_01',1.15,(.65,.30),.75,.80,.6,kab=.08)
def A4(fn,x,y,rot,z,yatay=True,kiv=(0,.004,.003,0),d=.0007):
    w,h=(.297,.210) if yatay else (.210,.297);return kagit(fn,x,y,w,h,rot,z,kiv,d)
A4('f4d',-.205,.140,11,.0012,False,(.002,.004,.0,.003));A4('f4b',.150,-.275,-8,.0014,True,(0,.004,.006,0))
A4('f4c',-.165,-.185,7,.0048,False,(.004,.0,.0,.006));A4('f4a',.065,-.005,-4,.0088,True,(.005,.004,.0,.007))
e=grup(lambda:tablet('f4t.png',.250,.180),.160,.235,.0006,-15)
kase(.312,.045,0,r=.034);tasdok(.312,.045,250,.0095,.006);tasdok(.300,-.040,34,.013,.0006);cimbiz(.312,-.110,82,.0006,.125)
def pk():
    by=simple('pb',(.04,.04,.043),.30,0,Coat_Weight=.5);boru([(0,.0022),(.001,.0036),(.003,.0043),(.135,.0043)],by,48);boru([(.135,.0043),(.146,.0026),(.150,.0017)],by,48);boru([(.150,.0016),(.1545,.0009),(.1555,.0003)],simple('pu',(.55,.55,.57),.45),30)
grup(pk,-.030,-.345,.0006,-64)
kupa(-.040,.315,150,'n3logo.png',(.70,.69,.66));makas(-.300,-.350,32,z=.0006,L=.105)
area((1.0,1.3,1.3),(0,0,0),.8,.8,40,(1,.965,.91),False);isik('photo_studio_loft_hall',.42,2.8)
for q_ in sc.objects:
    if q_.type=='MESH':
        for m_ in q_.data.materials:
            if m_ and m_.use_nodes and any(getattr(n_,'image',None) and n_.image.filepath.split('/')[-1][:2]=='f4' and 'f4t' not in n_.image.filepath for n_ in m_.node_tree.nodes):
                for n_ in m_.node_tree.nodes:
                    if n_.type=='BSDF_PRINCIPLED':n_.inputs['Specular IOR Level'].default_value=.05
cek3([(e,'f4t.png')],(-.030,-.50,1.04),(-.002,-.022,.0),42,roll=float(os.environ.get('RO','-3')),exp=float(os.environ.get('EX','.26')),f=9)
