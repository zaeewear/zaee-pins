from atolye import *
random.seed(141)
for o in [o for o in sc.objects if o.name.split('.')[0]=='box']:bpy.data.objects.remove(o)
# seksek kareleri: (x0,x1,y0,y1)
cw,ch=.300,.262;y0=-.625;CE=[(-cw/2,y0),(-cw,y0+ch),(0,y0+ch),(-cw/2,y0+2*ch),(-cw,y0+3*ch),(0,y0+3*ch)]
PH=[('p0','28-nakisli-oversize-sweatshirt',0,'28 nakışlı',(.04,.02,.96,.90)),('p1','a-baskili-oversize-premium-sweatshirt',0,'A baskılı',(.03,.03,.97,.92)),('p2','illusion-nakis-detayli-oversize-deri-ceket',2,'illusion deri',(.04,.02,.96,.92)),('p3','systm-baskili-yikamali-oversize-sweat',0,'systm',(.03,.05,.97,.95)),('p4','keep-it-real-nakisli-oversize-premium-sweatshirt',0,'keep it real',(.03,.03,.97,.93)),('p5','dark-washed-oversize-crop-sweatshirt',0,'dark washed',(.03,.03,.97,.93))]
for n,s,i,c,b_ in PH:photo(n,s,i,860,1010,b_,34,c,(236,234,228),120,None,92,.02,None,(17,17,19))
CU=[('c0',blackcut('premium-kontrast-dikis-detayli-oversize-zip-hoodie',5),-.355,-.505,.255,8,'kontrast zip',-.418,-.312),('c1',blackcut('dis-desenli-premium-beanie',2),.345,-.530,.200,-9,'dişli bere',.355,-.395),('c2',blackcut('basic-oversize-sweatshirt',2),-.375,.015,.235,-7,'basic hoodie',-.422,.165),('c3',blackcut('star-baskili-crossbody-bag',0),.350,.010,.210,6,'star çanta',.420,.135)]
_b=np.array(CU[3][1]);_h,_w=_b.shape[:2];_x=np.arange(_w)/_w;_q=(_b[...,:3].min(2)>150)&((_x<.27)|(_x>.73))[None];_b[...,3][cv2.dilate(np.uint8(_q),np.ones((5,5),np.uint8))>0]=0;CU[3]=(CU[3][0],Image.fromarray(_b))+CU[3][2:]
K=Chalk(1.5,1.7,1700,4)
for n,(x,y) in enumerate(CE):
    P=[(x,y),(x+cw,y),(x+cw,y+ch),(x,y+ch),(x,y)]
    for a,b in zip(P,P[1:]):d=(Vector(b)-Vector(a)).normalized()*.008;K.stroke([Vector(a)-d*R(0,1.2),Vector(b)+d*R(0,1.4)],.0085,.95)
    K.text(str(n+1),'CaveatBrush.ttf',.080,x+cw-.034,y+.045,R(-8,8),.98)
yt=y0+4*ch;K.stroke([(-cw+.0+cw*(1-math.cos(a)),yt+.215*math.sin(a)) for a in np.linspace(0,math.pi,60)],.0085,.95)
K.text('SİYAH','Jost.ttf',.158,0,yt+.090,1.5,1,900,True)
for n,im,x,y,w,rot,cap,cx,cy in CU:
    im.save(f'tex/{n}.png');K.around(im.split()[3],x,y,w,rot);K.text(cap,'CaveatBrush.ttf',.050,cx,cy,R(-5,5),.95)
# karalamalar: ok, yıldız, logo
K.stroke([(.40,.30),(.44,.36),(.42,.44),(.33,.47)],.007,.9);K.stroke([(.36,.445),(.325,.472),(.362,.497)],.007,.9)
s=[(math.pi/2+k*4*math.pi/5) for k in range(6)];K.stroke([(-.415+.052*math.cos(a),.405+.052*math.sin(a)) for a in s],.006,.9,.0012)
l=LOGO.resize((int(.17*1700),int(.17*1700*LOGO.height/LOGO.width)),Image.LANCZOS);X,Y=map(int,K.px(-.50,.565));m=1-np.array(l).astype('f4')/255;K.a[Y:Y+m.shape[0],X:X+m.shape[1]]=np.maximum(K.a[Y:Y+m.shape[0],X:X+m.shape[1]],m*.95)
K.text('28.12','CaveatBrush.ttf',.05,.44,.565,-6,.95);K.save('tebesir')
box(-4,4,-4,4,-.2,0,asphalt('tebesir',1.5,1.7),0)
for (n,s,i,c,b_),(x,y),rot in zip(PH,CE,(-3,4,-5,3,-4,5)):
    w=.202;sheet3(n,x+cw/2-.018,y+ch/2+.004,w,w*1010/860,rot,.0022,(R(0,.008),R(0,.012),R(0,.006),R(0,.010)),.0014,.55,False,sp=.3,thick=.0005)
for n,im,x,y,w,rot,cap,cx,cy in CU:sheet3(n,x,y,w,w*im.height/im.width,rot,.0024,(0,0,0,0),.0014,.62,True,sp=.25,thick=.0012)
# taşlar, tebeşirler, yapraklar
for x,y,r_,c in((-.205,-.385,.014,(.30,.28,.25)),(.085,-.590,.012,(.20,.19,.18)),(-.075,.115,.015,(.36,.33,.29)),(.225,.375,.013,(.26,.25,.24)),(.215,-.135,.012,(.33,.30,.26)),(-.47,-.20,.017,(.24,.23,.22))):pebble(x,y,r_,c,.003)
for _ in range(60):pebble(R(-.8,.8),R(-.9,.9),R(.0014,.0038),(R(.08,.3),)*3)
for x,y,L_,a,c in((.415,-.235,.068,35,(.82,.81,.78)),(.470,-.275,.045,-20,(.80,.42,.50)),(-.455,.300,.055,70,(.82,.81,.78)),(.395,-.300,.030,100,(.30,.48,.72))):
    cm=simple('tebesirc',c,.95);nt=cm.node_tree;b=nt.nodes['Principled BSDF'];bumps(nt,b,[(noisen(nt,400,4),.4,.0008)]);o=lathe([(0,0),(.0050,0),(.0056,.0008),(.0062,L_-.003),(.0050,L_),(.0015,L_+.001),(0,L_+.001)],0,0,0,cm,32);o.rotation_euler=(math.pi/2,0,math.radians(a));o.location=(x,y,.0068)
D=(.80,-.30,-.42);sun(D,7.5,(1,.86,.68),.5);leaves(D,16,-.85,.55,.7,.8,2.4,.10)
world('city.exr',.75,1)
shoot((.06,-.20,1.45),(.0,-.012,0),52,roll=2.4,exp=.35,fstop=2.8,focus=1.46)
