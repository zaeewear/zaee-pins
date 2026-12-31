from ev import *
random.seed(852)
duvar('oak_veneer_01',1.2,(.10,.45),.80,.80,.6,kab=.05)
def A4(fn,x,y,rot,z,yatay=True,kiv=(0,.004,.003,0),d=.0007):
    w,h=(.297,.210) if yatay else (.210,.297);return kagit(fn,x,y,w,h,rot,z,kiv,d)
A4('s4d',-.200,.170,9,.0012,False,(.002,.004,.0,.003));A4('s4b',.150,.225,-11,.0014,True,(0,.004,.006,0))
A4('s4c',.165,-.120,7,.0048,False,(.004,.0,.0,.006));A4('s4a',-.060,-.010,-5,.0088,True,(.005,.004,.0,.007))
e=grup(lambda:tablet('s4t.png',.250,.180),-.145,-.255,.0006,14)
def pk():
    by=simple('pb',(.04,.04,.043),.30,0,Coat_Weight=.5);boru([(0,.0022),(.001,.0036),(.003,.0043),(.135,.0043)],by,48);boru([(.135,.0043),(.146,.0026),(.150,.0017)],by,48);boru([(.150,.0016),(.1545,.0009),(.1555,.0003)],simple('pu',(.55,.55,.57),.45),30)
grup(pk,.020,-.365,.0006,8)
kupa(-.310,-.040,160,'n3logo.png',(.70,.69,.66));makas(.255,-.330,120,z=.0006,L=.105)
for i,(x,y,r_,c) in enumerate(((.315,.050,75,(.34,.010,.014)),(.322,-.010,98,(.26,.20,.13)))):makara(x,y,c,r_,True,z=.0004,H=.046,R0=.0118)
area((1.4,.8,1.4),(0,0,0),.8,.8,40,(1,.965,.91),False);isik('photo_studio_loft_hall',.42,.9)
for q_ in sc.objects:
    if q_.type=='MESH':
        for m_ in q_.data.materials:
            if m_ and m_.use_nodes and any(getattr(n_,'image',None) and n_.image.filepath.split('/')[-1][:2]=='s4' and 's4t' not in n_.image.filepath for n_ in m_.node_tree.nodes):
                for n_ in m_.node_tree.nodes:
                    if n_.type=='BSDF_PRINCIPLED':n_.inputs['Specular IOR Level'].default_value=.05
cek3([(e,'s4t.png')],(-.030,-.50,1.04),(-.002,-.022,.0),42,roll=float(os.environ.get('RO','-5')),exp=float(os.environ.get('EX','.26')),f=9)
