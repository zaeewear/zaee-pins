from ev import *
random.seed(953)
duvar('concrete_wall_004',1.5,(.55,.20),.75,.80,.6,kab=.08)
def A4(fn,x,y,rot,z,yatay=True,kiv=(0,.004,.003,0),d=.0007):
    w,h=(.297,.210) if yatay else (.210,.297);return kagit(fn,x,y,w,h,rot,z,kiv,d)
A4('h4d',.205,.150,-14,.0012,False,(.002,.004,.0,.003));A4('h4b',-.140,-.255,10,.0014,True,(0,.004,.006,0))
A4('h4c',.178,-.180,-6,.0048,False,(.004,.0,.0,.006));A4('h4a',-.070,.020,5,.0088,True,(.005,.004,.0,.007))
e=grup(lambda:tablet('h4t.png',.250,.180),-.170,.250,.0006,18)
def pk():
    by=simple('pb',(.04,.04,.043),.30,0,Coat_Weight=.5);boru([(0,.0022),(.001,.0036),(.003,.0043),(.135,.0043)],by,48);boru([(.135,.0043),(.146,.0026),(.150,.0017)],by,48);boru([(.150,.0016),(.1545,.0009),(.1555,.0003)],simple('pu',(.55,.55,.57),.45),30)
grup(pk,-.330,.045,.0006,62)
kupa(.050,.300,120,'n3logo.png',(.70,.69,.66));makas(.075,-.355,150,z=.0006,L=.105)
for i,(x,y,r_,c) in enumerate(((.312,-.080,75,(.34,.010,.014)),(.320,-.145,98,(.02,.02,.022)))):makara(x,y,c,r_,True,z=.0004,H=.046,R0=.0118)
area((-.9,1.4,1.3),(0,0,0),.8,.8,40,(1,.965,.91),False);isik('photo_studio_loft_hall',.42,2.8)
for q_ in sc.objects:
    if q_.type=='MESH':
        for m_ in q_.data.materials:
            if m_ and m_.use_nodes and any(getattr(n_,'image',None) and n_.image.filepath.split('/')[-1][:2]=='h4' and 'h4t' not in n_.image.filepath for n_ in m_.node_tree.nodes):
                for n_ in m_.node_tree.nodes:
                    if n_.type=='BSDF_PRINCIPLED':n_.inputs['Specular IOR Level'].default_value=.05
cek3([(e,'h4t.png')],(-.030,-.50,1.04),(-.002,-.022,.0),42,roll=float(os.environ.get('RO','4')),exp=float(os.environ.get('EX','.26')),f=9)
