from masa import *
random.seed(415)
duvar('dark_wood',1.1,(.15,.3),.85,.82,.5,kab=.06)
kagit('k15y',.012,.168,.500,.300,-2.2,.0008,(.004,.010,0,0),.0006)
PW=.292;PH=PW*3150/2700;e=kagit('k15',-.108,-.140,PW,PH,3.2,.0030,(0,.008,.005,.012),.0009)
# mürekkep şişesi: cam gövde, siyah mürekkep, etiket
BX,BY=.150,-.030
ck=simple('murekkep',(.004,.004,.006),.05,0,Coat_Weight=1);cm,_,bc=mat('camsise');bc.inputs['Base Color'].default_value=(.02,.02,.025,1);bc.inputs['Roughness'].default_value=.04;bc.inputs['Coat Weight'].default_value=1
lathe([(0,0),(.029,0),(.032,.003),(.032,.030),(.028,.036),(.0175,.039),(.0170,.046),(.0150,.046),(.0148,.040),(.0148,.036),(0,.036)],BX,BY,.0004,cm,120)
lathe([(0,.0405),(.0148,.0405)],BX,BY,.0004,ck,60)
kp=simple('kapak',(.012,.012,.013),.38,0);lathe([(0,.013),(.0165,.013),(.0182,.0115),(.0186,0),(.0172,0),(.0165,.0100),(0,.0105)],.222,-.010,.0004,kp,90)
# mürekkep tabağı
kase(.178,-.150,.0004,r=.042,h=.012,col=(.78,.77,.74));lathe([(0,.0062),(.0330,.0062)],.178,-.150,.0004,ck,90)
# fırçalar
def firca(x,y,rot,z,L=.205,r=.0042,tilt=0,uc=.030):
    sap=simple('sap%f'%x,(.24,.018,.020),.25,0,Coat_Weight=.8);bi=simple('bilezik',(.80,.62,.30),.22,1)
    kl,n_,b_=mat('kil%f'%x);b_.inputs['Base Color'].default_value=(.010,.009,.010,1);b_.inputs['Roughness'].default_value=.35;t=n_.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1;mp=n_.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(30,2600,2600);co=n_.nodes.new('ShaderNodeTexCoord');n_.links.new(co.outputs['Object'],mp.inputs[0]);n_.links.new(mp.outputs[0],t.inputs[0]);bumps(n_,b_,[(t.outputs[0],.6,.0004)])
    o=[boru([(-L,.0012),(-L+.004,.0022),(-L*.6,r*.80),(-.03,r),(0,r*.95)],sap,40),boru([(-.002,r*1.02),(0,r*1.10),(.018,r*1.15),(.020,r*1.05)],bi,40)]
    P=[]
    for i in range(24):
        t=i/23;P.append((.019+uc*t,r*1.05*(1+.28*math.sin(math.pi*min(1,t*1.5)))*max(.02,(1-t**2.3))))
    o.append(boru(P,kl,40));yerles(o,x,y,z,rot,0)
    for q in o:q.rotation_mode='XYZ'
    return o
firca(.128,-.262,158,.0066,L=.128);firca(.150,-.312,172,.0058,L=.108,r=.0030,uc=.022)
# ZAEE mühür/etiket yerine küçük kırmızı kumaş parçası altta: renk vurgusu
m,nt,b=mat('kirmizi');b.inputs['Base Color'].default_value=(.27,.008,.018,1);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.4;bumps(nt,b,[(noisen(nt,1300,2),.35,.0004)])
def kz(u,t,px,py):return .0016+.004*max(0,noise.noise(Vector((px*9,py*8,4))))+.0015*noise.noise(Vector((px*25,py*25,2)))
o=grid('kbez',.190,-.268,.260,.190,math.radians(-7),kz,m,120,90);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.0012;q.offset=-1
for x,y,r_ in((.118,-.085,.0022),(.108,-.098,.0012),(.232,-.075,.0016),(.126,-.108,.0009)):lathe([(0,.0006),(r_*.8,.0005),(r_,.0001)],x,y,.0004,ck,30)
area((-.95,.70,.60),(0,0,0),.40,.6,25,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.45,1.0)
cek2(e,'k15f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.36')),f=10)
