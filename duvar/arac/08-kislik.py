from atolye import *
random.seed(82)
AE='alpine-eagle-nakisli-premium-baggy-ayarlanabilir-esofman-alti';AR='anatolia-rug-oversize-ayarlanabilir-paca-esofman-alti';DN='desert-nomad-nakisli-baggy-esofman-alti';DR='dragon-nakisli-premium-oversize-baggy-esofman-alti';FA='falling-angel-nakisli-premium-esofman';AL='alone-sovalye-baggy-esofman-alti';TK='basic-esofman-sweatshirt-takimi'
CB='CaveatBrush.ttf'
stamp('s0',AE,3,'Alpine Eagle','kış',box_=(0,0,.84,1),seed=1);stamp('s1',AR,3,'Anatolia Rug','kış',box_=(.10,0,.86,1),bg=(238,230,214),ink=(96,24,26),seed=2);stamp('s2',FA,3,'Falling Angel','kış',box_=(0,0,.74,1),seed=3);stamp('s3',TK,4,'Basic Takım','kış',box_=(0,.02,1,1),bg=(228,234,240),seed=4);stamp('s4',DN,3,'Desert Nomad','kış',bg=(238,230,214),ink=(96,24,26),seed=5)
A={k:diecut(k,pantcut(s,0),0,900,13) for k,s in dict(d0=AR,d1=AE,d2=DN,d3=DR,d4=AL).items()};print(A)
if not os.path.exists('tex/camr.png') or os.environ.get('CAM'):
    fogglass('cam',1.24,1.20,[('KIŞLIK',CB,.215,-.155,.405,2),('eşofman',CB,.095,-.335,.265,2),('ejderha',CB,.036,.065,-.058,4),('sakura',CB,.036,.415,-.055,-4),('kartal',CB,.036,-.215,-.055,5)],seed=8,drips=15)
fogplane('cam',0,0,1.24,1.20,0,1.45,.10)
for i in range(3):tapetex(f'w{i}','',300+i*40,130,col=[(214,206,190),(196,60,54),(92,116,142)][i])
def t(i,x,y,w,rot):tape(f'w{i%3}',x,y,w,.019,rot,z=.0045)
def st(n,x,y,w,rot,cu=(0,.012,0,.006)):sheet3(n,x,y,w,w*1180/900,rot,.0016,cu,.0012,.55,True,sp=.3,thick=.0003)
def dc(n,x,y,w,rot,k):sheet3(n,x,y,w,w*A[n],rot,.0015,(0,0,.010,.006),.0011,.42,True,sp=.4,thick=.0004);t(k,x,y+w*A[n]/2-.004,.055,rot+R(-6,6))
dc('d1',-.385,.055,.150,3,0);st('s0',-.205,.10,.165,-4);t(1,-.20,.212,.05,-7)
dc('d3',.045,-.235,.165,-3,2);st('s1',-.355,-.235,.170,5);t(2,-.36,-.120,.05,3);dc('d0',-.155,-.225,.165,2,1)
st('s4',.045,.085,.165,4,(.010,0,0,.012));t(0,.045,.197,.05,8)
st('s2',.415,.39,.165,-3);t(1,.412,.502,.05,-2);dc('d4',.415,.125,.155,-3,0);st('s3',.415,-.225,.165,5);t(2,.42,-.112,.05,6)
# ahşap pencere
def wood():
    m,nt,b=mat('cita');q=mixc(nt,ramp(nt,noisen(nt,5,8,1,6,.6),.35,.7,0,1),(.62,.60,.55),(.50,.47,.42));ch=ramp(nt,noisen(nt,22,9,1,2.5,.7),.69,.71,0,1);q=mixc(nt,ch,q,(.24,.15,.08));nt.links.new(q,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42;bumps(nt,b,[(noisen(nt,60,3,1,.12),.18,.0008),(ch,.5,.0008)]);return m
WM=wood()
def bar(x0,x1,y0,y1,d=.030):box(x0,x1,y0,y1,-.01,d,WM,.004)
bar(.225,.262,-.44,.7);box(.215,.272,-.44,.7,-.01,.012,WM,.004)
bar(-.76,-.545,-.6,.7,.05);bar(.565,.80,-.6,.7,.05);bar(-.8,.8,.575,.8,.05);bar(-.8,.8,-.475,-.425,.05)
box(-.9,.9,-.500,-.470,-.02,.26,WM,.006)
# pervaz: mum ve kahve bardağı
def up(o,x,z):o.rotation_euler=(-math.pi/2,0,0);o.location=(x,-.470,z);return o
wx=simple('mum',(.75,.66,.50),.45,0);o=lathe([(0,0),(.028,0),(.029,.062),(.026,.064),(.012,.058),(0,.057)],0,0,0,wx);up(o,-.30,.13)
dsh=lathe([(0,-.001),(.045,-.001),(.050,.008),(.048,.009),(.043,.002),(0,.002)],0,0,0,simple('tabak',(.10,.13,.17),.25));up(dsh,-.30,.13)
fl,nt,b=mat('alev');b.inputs['Emission Color'].default_value=(1,.50,.14,1);b.inputs['Emission Strength'].default_value=26;f=lathe([(0,0),(.0042,.006),(.0036,.013),(.0012,.022),(0,.026)],0,0,0,fl);up(f,-.30,.13);f.location.y+=.060
l=bpy.data.lights.new('m','POINT');l.energy=1.3;l.color=(1,.56,.22);l.shadow_soft_size=.008;q=bpy.data.objects.new('m',l);q.location=(-.30,-.385,.13);sc.collection.objects.link(q)
cp=simple('bardak',(.80,.78,.73),.6);c=lathe([(0,0),(.027,0),(.040,.098),(.0385,.098),(.026,.004),(0,.004)],0,0,0,cp);up(c,.40,.13);kf=lathe([(0,.082),(.0370,.082)],0,0,0,simple('kahve',(.06,.028,.012),.12));up(kf,.40,.13)
im=Image.new('RGB',(600,300),(231,229,222));logo(im,90,110,420);im.save('tex/blogo.png');m_,_,_=pmat('blogo',.6,sp=.5);v=[];uv=[]
for j in(0,1):
    for i in range(21):a=(i/20-.5)*1.5-math.pi/2+.2;H=.036+.034*j;q=.0272+.013*H/.098;v.append((q*math.cos(a),q*math.sin(a),H));uv.append((i/20,j))
up(obj('blogo',v,[(i,i+1,i+22,i+21) for i in range(20)],m_,uv),.40,.13)
# içeride sıcak ışık, soğuk pencere
area((-.9,.75,1.35),(0,0,0),.5,.5,15,(1,.74,.48),False);area((.7,.2,1.6),(0,-.1,0),1.2,1.2,3.5,(.80,.88,1),False)
world('apartment.exr',.16,1)
shoot((.12,-.03,1.42),(.022,.018,0),48.5,roll=-.8,exp=.35,fstop=2.8,focus=1.41)
