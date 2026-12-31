from ev import *
random.seed(66)
# fırçalanmış çelik pano
m,nt,b=mat('celik');b.inputs['Metallic'].default_value=1;b.inputs['Base Color'].default_value=(.50,.50,.505,1);b.inputs['Anisotropic'].default_value=.75
tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.6,260,1);nt.links.new(tc.outputs['Object'],mp.inputs[0]);nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=6;nz.inputs['Detail'].default_value=6;nt.links.new(mp.outputs[0],nz.inputs['Vector']);nt.links.new(ramp(nt,nz.outputs[0],.3,.7,.27,.39),b.inputs['Roughness']);bumps(nt,b,[(nz.outputs[0],.10,.0003),(noisen(nt,1.6,2),.22,.006)])
for x0,x1 in((-1.5,.485),(.4865,2.2)):box(x0,x1,-1.6,1.6,-.02,0,m,.0015)
PB=simple('pin',(.008,.008,.009),.28,0,Coat_Weight=.5)
def pin(x,y,z,k=0):lathe([(0,0),(.0052,0),(.0055,.001),(.0050,.0028),(.0034,.0040),(.0032,.0085),(.0050,.0105),(.0056,.0125),(.0050,.0148),(0,.0152)],x,y,z+.0002,PB,40)
def P(n,x,y,rot,w=.42,z=.0012,pins=(1,1,0,0)):paper(f'n6{n}',x,y,w,w*2480/3508,rot,pins,z,True,pin)
P(0,-.335,.395,-1.6);P(1,.200,.330,1.2);P(2,-.290,-.005,1.0,z=.0016);P(3,-.340,-.415,-1.2)
def K(n,s,i,bx,x,y,w,h,rot,z=.007):
    orgu(n,s,i,bx,x,y,w,h,rot,z);r=math.radians(rot);pin(x-(h/2-.010)*-math.sin(r)*-1 if 0 else x-math.sin(r)*(h/2-.012),y+math.cos(r)*(h/2-.012),z+.0052)
sl=lambda p:[k for k in json.load(open('web/J2.json')) if k.startswith(p)][0]
K('k1',sl('zaee-camo-nakisli-oversize-double'),4,(.36,.40,.62,.72),-.040,.215,.088,.150,-5,.030);K('k2',sl('blade-star'),5,(.31,.35,.42,.58),.022,.190,.072,.120,7,.036)
K('k3',sl('gridlock'),3,(.40,.30,.60,.50),-.060,-.165,.095,.120,-9,.014);K('k4',sl('ballon-fit'),0,(.32,.35,.45,.52),.010,-.195,.085,.110,6,.020)
K('k5',sl('blade-star'),7,(.31,.30,.42,.50),-.105,-.330,.075,.095,12,.030);K('k6',sl('yildiz-desenli'),0,(.38,.36,.62,.56),-.560,.170,.090,.080,-7,.008);K('k7',sl('blade-star'),0,(.31,.30,.42,.50),-.545,.105,.060,.070,9,.011)
K('k9',sl('blade-star'),5,(.31,.30,.42,.50),.235,-.045,.105,.135,-6,.010);K('ka',sl('blade-star'),7,(.31,.30,.42,.50),.315,-.085,.095,.125,8,.016);K('kb',sl('blade-star'),6,(.31,.30,.42,.50),.195,-.185,.100,.110,5,.013)
P(4,.170,-.420,1.1);P(1,.700,-.02,-1.0,z=.0016);P(2,.690,.395,1.4);P(0,-.815,.050,1.3);P(3,-.800,.470,-.8);P(1,-.820,-.40,1.0)
K('k8',sl('blade-star'),6,(.31,.30,.42,.50),-.560,-.215,.080,.100,-6,.008)
# dokuma etiketler
for i,(x,y,r_) in enumerate(((-.115,.150,-8),(.075,.120,5),(.335,-.205,-5),(-.120,-.115,6))):
    im=Image.new('RGB',(900,420),(14,14,15) if i%2==0 else (240,239,235));q=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');q=q.crop(q.point(lambda v:255*(v<128)).getbbox());q=q.resize((620,int(q.height*620/q.width)),Image.LANCZOS);im.paste(Image.new('RGB',q.size,(238,238,235) if i%2==0 else (16,16,18)),(140,210-q.height//2),q.point(lambda v:255-v));fn=f'n6e{i}';im.convert('RGBA').save(f'tex/{fn}.png');cloth(fn,x,y,.060,.028,r_,(.038,.038,.006,.022)[i],.002,30);pin(x,y+.009,(.0415,.0415,.0095,.0255)[i])

CX,CY,CZ=map(float,os.environ.get('CAM','-.80,.0,1.30').split(','));cam=Vector((CX,CY,CZ));look=Vector((float(os.environ.get('LX','-.03')),.0,0));fov=float(os.environ.get('FV','40'));D=float(os.environ.get('D','.95'))
area((-1.9,1.1,2.0),(-.1,0,0),1.1,.6,46,(1,.985,.96),True);area((2.6,.2,1.6),(.3,0,0),1.6,2.2,9,(1,.99,.97),True);area((.5,1.9,1.5),(0,.1,0),2.2,.25,24,(1,1,1),True);isik('photo_studio_loft_hall',.45,2.6)
shoot(tuple(cam),tuple(look),fov,roll=float(os.environ.get('RO','0')),exp=float(os.environ.get('EX','.65')),fstop=4,focus=1.42)
