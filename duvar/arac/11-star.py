from atolye import *
random.seed(117)
for o in [o for o in sc.objects if o.name.split('.')[0]=='box']:bpy.data.objects.remove(o)
AW='star-oversize-acid-wash-zipp-hoodie';VS='vintage-star-oversize-yikamali-tisort';ZT='zaee-star-premium-oversize-triko-kazak';SL='starline-oversize-tas-islemeli-tisort';PZ='star-oversize-premium-zipp-hoodie';FG='starfang-premium-oversize-hoodie';FL='oversize-tasli-star-flame-tisort';TT='star-tasli-oversize-tisort';SN='star-nakisli-oversize-tisort';NJ='ozel-seri-star-nakisli-parcali-oversize-batman-ninja-hoodie';GT='oversize-star-graphic-triko-kazak';BG='star-baskili-crossbody-bag'
film45('f0',AW,7,'ZAEE STAR  ACID WASH ZIPP',b_=(.03,.02,.97,1),seed=1);film45('f1',ZT,0,'ZAEE STAR  TRIKO',b_=(.03,.02,.97,1),seed=2);film45('f2',VS,8,'ZAEE STAR  VINTAGE STAR',b_=(.05,.04,.95,1),seed=3);film45('f3',FG,0,'ZAEE STAR  STARFANG',b_=(.04,.02,.96,1),seed=4);film45('f4',FL,4,'ZAEE STAR  STAR FLAME',b_=(.05,.02,.95,1),seed=5);film45('f5',PZ,4,'ZAEE STAR  PREMIUM ZIPP',b_=(.03,.03,.97,1),seed=6)
a0=strip35('s0',[(TT,0,None),(TT,6,None),(SL,0,None),(SL,8,None)]);a1=strip35('s1',[(ZT,3,None),(ZT,4,None),(ZT,6,None),(GT,4,None)],True)
def dr(d,m):
    t='STAR';f=F('SyncopateBold.ttf',430);x=150
    for c in t:d.text((x,400),c,font=f,fill=255,anchor='lm');x+=f.getlength(c)+150
    l=LOGO.resize((300,int(300*LOGO.height/LOGO.width)),Image.LANCZOS);m.paste(255,(160,70),l.point(lambda v:255-v));f=F('SpaceMono_700Bold.ttf',46);d.text((2250,92),'SERİ 11 / 28.12.26',font=f,fill=255,anchor='rm');d.rectangle((160,690,2250,696),fill=255)
    for i,s in enumerate(['ACID WASH ZIPP','TRİKO','VINTAGE STAR','STARFANG','STAR FLAME']):d.text((160+[0,560,800,1290,1700][i],745),s,font=F('SpaceMono_700Bold.ttf',44),fill=255,anchor='lm')
lith('ti',2400,820,dr)
# ışıklı masa
m,nt,b=mat('opal');q=mixc(nt,ramp(nt,noisen(nt,1.3,2),.3,.7,0,1),(1,.965,.90),(.93,.965,1));nt.links.new(q,b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.55;b.inputs['Base Color'].default_value=(.6,.6,.6,1);b.inputs['Roughness'].default_value=.16
dt=ramp(nt,noisen(nt,170,3),.70,.74,1,.93);mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=1.30;nt.links.new(dt,mu.inputs[0]);nt.links.new(mu.outputs[0],b.inputs['Emission Strength'])
box(-.60,.60,-.66,.66,-.02,0,m,0);ME=simple('kasa',(.022,.022,.024),.38,.4)
for q in((-.68,-.60,-.74,.74),(.60,.68,-.74,.74),(-.60,.60,.66,.74),(-.60,.60,-.74,-.66)):box(*q,-.05,.010,ME,.004)
box(-3,3,-3,3,-.09,-.05,simple('masa',(.05,.032,.022),.5),0)
film('ti',-.02,.475,.86,.294,1.2,.0005,.006,'x')
def f4(n,x,y,rot,z=.0006,c=.006):film(n,x,y,.235,.296,rot,z,c)
f4('f0',-.435,.13,-4);f4('f1',-.165,.12,2.5,.0006,.009);f4('f2',.11,.125,-2);f4('f3',-.33,-.215,3.5);f4('f4',-.055,-.225,-5,.0006,.010);f4('f5',.225,-.195,4,.0006,.008)
film('s0',.375,.07,.098,.098*a0,-7,.004,.010);film('s1',.515,.10,.098,.098*a1,3,.0008,.012)
mount('m0',TT,3,-.455,-.47,.128,-9,.001,None,'Star taşlı');mount('m1',SN,2,-.305,-.495,.128,5,.001,(.1,.1,.9,.9),'Star nakışlı');mount('m2',SL,6,-.155,-.475,.128,-4,.001,None,'Starline');mount('m3',NJ,3,.02,-.50,.128,8,.001,(.05,.02,.95,.9),'Star ninja');mount('m4',GT,8,.165,-.465,.128,-6,.001,(.1,.0,.9,.9),'Graphic triko')
mount('m5',BG,0,.445,-.40,.128,12,.001,None,'Crossbody');mount('m6',AW,6,.52,-.555,.128,-14,.001,(.1,.0,.9,.85),'Acid wash')
# kırmızı yağlı kalem işareti
def ring(cx,cy,rx,ry,s):
    P=[];r=np.random.default_rng(s)
    for a in np.linspace(.3,6.9,60):k=1+.02*math.sin(a*3+s)+.035*(a/6.9);P.append((cx+rx*k*math.cos(a),cy+ry*k*math.sin(a),.0105))
    strand(P,.0019,simple('yagli',(.95,.015,.012),.6))
ring(-.165,.095,.075,.062,1);ring(.115,.085,.066,.055,4)
strand([(-.40+t*.075,-.052+.0*t+.06*abs(t-.35),.011) for t in np.linspace(0,1,14)],.0019,simple('yagli',(.95,.015,.012),.6))
pn=simple('kalem',(.62,.02,.025),.3);
for (z0,h,r_,mm) in((0,.20,.0062,pn),(.20,.022,.0062,simple('ahsap',(.62,.42,.22),.6))):
    o=lathe([(r_,0),(r_,h)] if mm is pn else [(r_,0),(.0018,h),(0,h+.004)],0,0,0,mm);o.rotation_euler=(math.pi/2,0,math.radians(118));o.location=(.30-math.cos(math.radians(28))*0+(z0)*math.sin(math.radians(118)),-.60-(z0)*math.cos(math.radians(118))*1,.009)
# büyüteç
lm=simple('lup',(.012,.012,.013),.28);LX,LY=.300,-.225
lathe([(.050,.002),(.054,.002),(.054,.012),(.046,.040),(.050,.052),(.050,.062),(.043,.062),(.043,.050),(.040,.040),(.048,.012),(.050,.002)],LX,LY,.004,lm)
g=mat('mercek')[0];nt=g.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=0;b.inputs['IOR'].default_value=1.5;b.inputs['Base Color'].default_value=(1,1,1,1)
RL=.0428;lathe([(0,.0445)]+[(RL*k/8,.0445+.008*(k/8)**2) for k in range(1,9)]+[(RL*k/8,.0665-.0085*(k/8)**2) for k in range(8,0,-1)]+[(0,.0665)],LX,LY,.004,g)
# karanlık oda, uzakta pencere yansıması
area((-1.3,1.2,1.5),(0,0,0),.5,.7,9,(.55,.68,1),True);area((1.5,-.6,1.3),(0,-.2,0),.8,.8,30,(1,.86,.70),False)
world('night.exr',.10,1)
shoot((.10,-.34,1.46),(.012,-.022,0),52.5,roll=2.2,exp=-.15,fstop=2.6,focus=1.5)
