from masa import *
random.seed(63)
duvar('oak_veneer_01',1.3,(.3,.4),.55,.95,.55,kab=.10)
CX,CY,RR=.045,-.045,.186
# --- kasnağa gerili kumaş: içi düz, dışı masaya dökülüp kırışıyor
m,nt,b=pmat('k3',.88,False,.15);b.inputs['Sheen Weight'].default_value=.45;b.inputs['Sheen Roughness'].default_value=.5
t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.getcwd()+'/tex/k3h.png');t.image.colorspace_settings.name='Non-Color';t.interpolation='Cubic';bumps(nt,b,[(t.outputs[0],.8,.0007)])
KZ=.0105
def kf(u,t,px,py):
    r=math.hypot(px,py);th=math.atan2(py,px)
    if r<RR-.004:return KZ+.0003*noise.noise(Vector((px*14,py*14,1)))
    q=r-RR+.004;d=math.exp(-(q/.030)**1.3)
    k=(.5+.5*math.sin(th*17+2.2*noise.noise(Vector((th*2.1,r*9,3)))))**1.6*min(1,max(0,q-.018)/.035)**1.5*.021*(.35+1.1*abs(noise.noise(Vector((th*3,2,7)))))*math.exp(-q/.16)
    X_,Y_=CX+px,CY+py;k*=1-math.exp(-(max(0,X_-(-.055))**2+max(0,.075-Y_)**2)/.0016)*(1 if 1 else 0)
    return .0012+KZ*d*.92+k+.007*max(0,noise.noise(Vector((px*11,py*11,9))))*min(1,max(0,q-.018)/.04)*min(1,k*400)
e=grid('k3',CX,CY,.514,.514*5800/5400,math.radians(-4),kf,m,420,450);e.data.polygons.foreach_set('use_smooth',[True]*len(e.data.polygons))
# --- ahşap kasnak + vida
w_,nt,b=mat('kasnak');nt.links.new(mixc(nt,ramp(nt,noisen(nt,70,6,.6,2),.3,.72,0,1),(.50,.30,.15),(.70,.48,.27)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45;b.inputs['Coat Weight'].default_value=.15;bumps(nt,b,[(noisen(nt,420,4),.10,.0004)])
def halka(r0,r1,z0,z1):
    c=.0010;lathe([(r0,z0),(r0,z1-c),(r0+c,z1),(r1-c,z1),(r1,z1-c),(r1,z0),(r0,z0)],CX,CY,0,w_,220)
halka(RR-.0005,RR+.0068,.001,.0205)
g=simple('pirinc',(.72,.53,.24),.25,1);sx,sy=CX+.03,CY+RR+.0068
for s in(-1,1):box(sx+s*.0085-.0022,sx+s*.0085+.0022,sy-.002,sy+.0135,.004,.0185,g,.0008)
yerles([boru([(-.018,.0019),(.024,.0019)],g,24),boru([(.024,.0046),(.0255,.0052),(.033,.0052),(.0345,.0046)],g,16,False)],sx,sy+.0075,.0118,0)
# --- iğne ve iplik: son dikişten çıkan kırmızı ip
ra=math.radians(-4);HH=.514*5800/5400
def K(u,v,z):X,Y=u*.514,v*HH;return Vector((CX+X*math.cos(ra)-Y*math.sin(ra),CY+X*math.sin(ra)+Y*math.cos(ra),KZ+z))
kr=simple('kirip',(.42,.010,.014),.5,0,Sheen_Weight=.4)
S0=(440/1050-.5,.5-770/1300);NX,NY=.150,-.215
strand([K(S0[0],S0[1],.0002),K(S0[0]+.02,S0[1]-.05,.006),K(.10,-.13,.0012),K(.19,-.09,.0010),K(.235,-.16,.0010),K(NX+.030,NY+.004,.0012),K(NX,NY,.0011)],  .00062,kr)
n0=K(NX,NY,0);cl=simple('igne',(.80,.80,.82),.16,1);L=.052
yerles([boru([(0,.0004),(.001,.00085),(.004,.00085),(.007,.00062),(.040,.00060),(L,.00005)],cl,20)],n0.x,n0.y,KZ+.0011,-118)
strand([n0+Vector((0,0,.0010)),n0+Vector((-.004,-.012,.0004)),n0+Vector((-.016,-.022,.0002)),n0+Vector((-.034,-.018,.0004))],  .00062,kr)
# --- eskiz kâğıdı, iplikler, makas yerine tebeşir ve kalem
kagit('k3p',-.196,.222,.180,.2368,6,.0060,(.006,0,.012,.004))
R_=(.42,.010,.014);KR=(.80,.75,.64);KH=(.25,.12,.045);FU=(.045,.045,.05);BY=(.84,.84,.82)
makara(.045,.262,R_,z=.001);makara(.110,.290,KR,z=.001);makara(.168,.262,KH,z=.001);makara(.232,.292,FU,z=.001);makara(.288,.258,BY,z=.001)
makara(-.258,-.02,R_,78,True,z=.001);makara(-.250,-.13,KR,z=.001)
makara(-.262,-.245,KH,40,True,z=.001)
kursun(-.262,.050,28,(.02,.02,.025),.001,L=.13) if 0 else None
tebesir(-.225,-.345,24,(.86,.85,.82),.001)
area((-.95,.70,.55),(0,0,0),.40,.6,23,(1,.92,.82),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.42,1.0)
cek2(e,'k3f',(.004,-.245,1.12),(.004,-.016,0),34.6,roll=0,exp=float(os.environ.get('EX','0')),f=10)
