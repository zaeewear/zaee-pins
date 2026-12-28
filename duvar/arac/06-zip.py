from atolye import *
random.seed(44)
SH='premium-nakisli-shadow-oversize-zipp-hoodie';SM='samuray-nakisli-oversize-double-zip-hoodie';KD='premium-kontrast-dikis-detayli-oversize-zip-hoodie';PL='planet-baskili-oversize-zip-hoodie';NM='nmt-cltive-nakisli-oversize-zip-hoodie';TR='baskili-oversize-zipp-hoodie';NZ='nakisli-oversize-premium-zipp-hoodie';NJ='ninja-premium-zipp';TS='24-tas-detayli-premium-oversize-zip-hoodie';SD='star-double-fermuar-oversize-zipp-hoodie'
xerox('x0',SH,0,1190,1560,(0,.02,1,.97),1,1.7);xerox('x1',NZ,8,840,1130,(0.05,.05,.95,1),2,1.5);xerox('x2',TS,0,840,1000,(.0,.05,1,.9),3,1.8)
photo('c0',SM,0,900,1180,(0,.05,1,1),0,fade=.02);photo('c1',NJ,8,900,1200,(.05,.02,.95,.92),30,fade=.02);photo('c2',SD,5,760,960,None,0,fade=.02);photo('c3',KD,6,760,980,(0,.05,1,1),30,fade=.02)
A0=diecut('d0','2m-motive-tasli-oversize-zip-hoodie',8,1000,14);A1=diecut('d1',NM,3,1000,14);A2=diecut('d2',TR,7,1000,14)
L=[dymo(f'l{i}',t,c) for i,(t,c) in enumerate([('SHADOW',(22,22,24)),('SAMURAY NAKIŞLI',(140,20,22)),('NINJA PREMIUM',(22,22,24)),('KONTRAST DİKİŞ',(22,22,24)),('2M MOTIVE',(140,20,22)),('NMT CLTIVE',(22,22,24)),('24 TAŞ DETAYLI',(140,20,22)),('STAR DOUBLE FERMUAR',(22,22,24)),('ZAEE',(140,20,22))])]
spray('zip','ZIP','Anton_400Regular.ttf',1250,2600,1900,seed=4,at=(1300,800))
for i in range(5):tapetex(f'g{i}','',300+i*31,150,col=(118,120,122))
# ---- dolaplar
def paint():
    m,nt,b=mat('dolap');sc1=ramp(nt,noisen(nt,55,4,.05,1),.70,.735,0,1);ch=ramp(nt,noisen(nt,14,9,1,1,.7),.695,.715,0,1);q=mixc(nt,ramp(nt,noisen(nt,3,8),.3,.7,0,1),(.009,.0115,.0115),(.016,.019,.0185));q=mixc(nt,sc1,q,(.10,.105,.10));q=mixc(nt,ch,q,(.23,.20,.17));nt.links.new(q,b.inputs['Base Color'])
    nt.links.new(ramp(nt,noisen(nt,7,9),.3,.7,.26,.5),b.inputs['Roughness']);bumps(nt,b,[(noisen(nt,3.2,2),.5,.010),(noisen(nt,420,2),.12,.0006),(ch,.4,.0008)]);b.inputs['Specular IOR Level'].default_value=.32;return m
PM=paint();box(-2,2,-2,2,-.06,-.045,dk,0)
for i in range(-3,4):
    x=i*.395-.06;box(x,x+.389,-1.4,1.4,-.03,R(-.002,0),PM,.004)
    for k in range(6):
        y=.60+k*.022;o=box(-.085,.085,-.0055,.0055,-.0015,.0015,PM,.001);o.location=(x+.19,y,.004);o.rotation_euler=(.6,0,0);box(x+.105,x+.275,y-.009,y-.004,-.0005,.0006,dk,0)
    kr=simple('krom',(.7,.7,.7),.16,1)
    if i==-1:continue
    box(x+.335,x+.365,-.20,-.08,0,.004,kr,.0015);box(x+.343,x+.357,-.185,-.095,.012,.018,kr,.003);box(x+.345,x+.355,-.185,-.175,.003,.014,kr,.001);box(x+.345,x+.355,-.105,-.095,.003,.014,kr,.001)
decal('zip',-.03,.372,.72,.526,.0016,.55,-2)
def g(i,x,y,w,rot):tape(f'g{i%5}',x,y,w,.026,rot,z=.0045)
sheet3('x0',-.245,.10,.255,.335,-4,.0014,(.0,.012,.02,.0),.0018,.75,True,creases=9,sp=.25,thick=.00015);g(0,-.36,.262,.085,38);g(1,-.135,.247,.08,-42)
sheet3('c0',.075,.115,.20,.262,3,.0016,(0,.01,0,.02),.0012,.2,coat=.6);g(2,.075,.248,.075,2)
sheet3('x2',.335,.150,.185,.22,5,.0014,(0,0,.012,.0),.0016,.75,True,creases=10,sp=.25,thick=.00015);g(3,.26,.255,.07,42);g(4,.418,.265,.07,-38)
sheet3('c1',-.405,-.235,.185,.247,5,.0016,(0,0,.018,.004),.0012,.2,coat=.6);g(1,-.40,-.112,.07,8)
sheet3('x1',-.155,-.215,.19,.255,-3,.0030,(0,0,0,.016),.0016,.75,True,creases=9,sp=.25,thick=.00015);g(0,-.152,-.088,.08,-4)
sheet3('c3',.385,-.175,.165,.213,-6,.0016,(.0,.012,0,.0),.0012,.2,coat=.6);g(2,.39,-.068,.07,-9)
sheet3('d0',.195,-.128,.20,.20*A0,-6,.0032,(0,0,0,0),.0010,.35,True,thick=.0004);sheet3('d1',.17,-.40,.21,.21*A1,6,.0014,(0,0,0,0),.0010,.35,True,thick=.0004);sheet3('d2',-.20,-.455,.20,.20*A2,-7,.0045,(0,0,0,0),.0010,.35,True,thick=.0004)
sheet3('c2',.385,-.43,.16,.202,4,.0016,(.0,.0,.014,0),.0012,.2,coat=.6);g(3,.385,-.327,.07,5)
for i,(x,y,r_,z) in enumerate([(-.265,-.045,-4,.008),(.085,-.022,3,.008),(-.405,-.366,5,.008),(.375,-.289,-6,.008),(.215,-.238,-8,.004),(.165,-.522,6,.004),(.345,.028,5,.008),(.372,-.537,4,.008)]):label(f'l{i}',L[i],x,y,r_,z,.0148)
zipper([(.025,-.075),(.012,-.20),(.035,-.32),(.005,-.44),(.03,-.56),(.01,-.80)],open_=.24,z=.004)
# ---- telefon flaşı
C=(-.10,.045,1.24);area((C[0]+.035,C[1]+.05,C[2]+.01),(-.02,-.02,0),.014,.014,24,(.93,.96,1))
world('warehouse.exr',.05,2)
shoot(C,(-.022,.022,0),54.5,roll=3.5,exp=.4,fstop=2)
