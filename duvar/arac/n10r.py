from gercek import *
o=duvar('plastered_wall_04',2.0,(.15,.55),0,.9,.5,W=9,kab=.10)
# duvar boyası: düz beyaz, dokusu kalsın
b=[n for n in o.data.materials[0].node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0];nt=o.data.materials[0].node_tree
for l in list(b.inputs['Base Color'].links):nt.links.remove(l)
b.inputs['Base Color'].default_value=(.50,.435,.36,1)
FY=-.90
f=duvar('concrete_floor_worn_001',2.0,(.5,.2),.5,.6,.7,W=9,kab=.2);f.rotation_euler=(-math.pi/2,0,0);f.location=(0,FY,0)
box(-4.5,4.5,FY,FY+.0025,0,.0015,simple('derz',(.05,.05,.05),.9,0),.0002)
from atolye import *
for i,(n,x) in enumerate((('r101',-.645),('r102',0),('r103',.645))):
    e=sheet3(n,x,.10+(.002,-.001,.001)[i],.61,.61*1.38,(.12,-.10,.08)[i],.0012,((.006,.004,.012,.016),(.005,.006,.015,.011),(.004,.007,.013,.018))[i],.0024,.8,False,sp=.4,thick=.0003,nx=90,ny=120);q=e.modifiers.new('k','EDGE_SPLIT');q.split_angle=math.radians(40)
area((3.2,1.3,2.6),(.2,-.1,0),.9,2.2,235,(1,.985,.96),True);area((-2.8,2.6,3.0),(0,0,0),2,2,12,(.97,.985,1),True);isik('photo_studio_loft_hall',.20,2.2)
shoot((1.10,-.06,3.80),(-.01,-.07,0),36.5,roll=-.15,exp=float(os.environ.get('EX','.5')),fstop=5.6,focus=3.85)
