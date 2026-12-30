from masa import *
random.seed(422)
duvar('dark_wood',1.1,(.4,.1),.85,.62,.5,kab=.06)
# ışıklı kopya masası
CX,CY,RO=.088,.128,-2.4
cer=simple('cerceve',(.018,.018,.020),.38,0,Coat_Weight=.3);em=bpy.data.materials.new('isikli');em.use_nodes=True;nt=em.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.9,.92,.95,1);b.inputs['Emission Color'].default_value=(.90,.95,1,1);b.inputs['Emission Strength'].default_value=5.0;b.inputs['Roughness'].default_value=.12
bas=set(sc.objects);box(-.180,.180,-.232,.232,0,.0060,cer,.0022);box(-.166,.166,-.218,.218,.0040,.0064,em,.0004);yerles([o for o in sc.objects if o not in bas],CX,CY,.0004,RO)
p=kagit('k22y',CX+.002,CY+.001,.300,.300*3351/2589,-3.6,.0068,(0,0,0,0),.0002)
n=p.data.materials[0].node_tree;t=[x for x in n.nodes if x.type=='TEX_IMAGE'][0];q=[x for x in n.nodes if x.type=='BSDF_PRINCIPLED'][0];n.links.new(t.outputs[0],q.inputs['Emission Color']);q.inputs['Emission Strength'].default_value=1.05
PW=.296;PH=PW*3150/2700;e=kagit('k22',-.116,-.156,PW,PH,3.0,.0105,(.002,.006,0,.012),.0009)
cetvel(-.222,.150,86,L_=.26,w=.028,z=.0004);kursun(-.150,.130,99,(.30,.02,.03),.0004,L=.165);kursun(-.128,.150,93,(.02,.02,.025),.0004,L=.140)
RK=[(118,22,34),(222,178,180),(70,92,66),(186,186,190),(26,26,28)]
for i,c in enumerate(RK):makara(.085+.044*i,-.170+[0,.004,-.003,.002,-.002][i],tuple((v/255)**2.2*.85 for v in c),90+[4,-3,5,-4,2][i],True,z=.0004)
makas(.180,-.262,166,z=.0006,L=.112)
igne(.075,-.300,24,(.65,.02,.03),.0004);igne(.098,-.318,-12,(.9,.9,.88),.0004);igne(.124,-.300,48,(.65,.02,.03),.0004)
area((-.95,.70,.60),(0,0,0),.40,.6,21,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,4,(1,.97,.93),False);isik('photo_studio_loft_hall',.36,1.0)
cek2(e,'k22f',(.0,-.23,1.12),(.0,-.004,0),34.6,roll=0,exp=float(os.environ.get('EX','.30')),f=10)
