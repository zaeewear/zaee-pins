from atolye import *
random.seed(31)
IS='InstrumentSerif_400Regular.ttf';ISI='InstrumentSerif_400Regular_Italic.ttf'
CH='clean-heart-oversize-premium-triko-kazak';OK='orme-ekstra-kalin-desenli-premium-triko-kazak';DP='desenli-oversize-premium-triko-kazak';SI='silence-suzene-nakisli-oversize-yunlu-kazak';PF='pixel-fade-oversize-triko';OR='orme-triko-kazak';FD='falling-detail-oversize-triko-kazak';SS='studio-stripe-knit-crop-boy-triko-ceket';DD='dis-desenli-oversize-triko-kazak';HR='desenli-oversize-triko-hirka'
def pr(fn,s,i,b,cap,w=760,h=980):photo(fn,s,i,w,h,b,44,cap,ink=(38,34,32),bot=84,capy=h-66,size=50,font=ISI,paper=(238,233,221),fade=.04)
pr('a0',OK,4,(0,.12,1,1),'Örme Ekstra Kalın');pr('a1',CH,2,(0,.12,1,1),'Clean Heart');pr('a2',SI,2,(0,.12,1,1),'Silence');pr('a3',FD,4,(0,.12,1,1),'Falling Detail');pr('a4',SS,5,(0,.14,1,1),'Studio Stripe')
# dergi sayfaları
photo('pr',PF,0,1260,1680,(0,.10,1,1),0,fade=.03)
pg=Image.new('RGB',(1260,1680),(239,235,225));d=ImageDraw.Draw(pg);logo(pg,96,100,230)
d.text((84,240),'Triko',font=F(IS,420),fill=(30,26,24));d.text((250,590),'& kazak',font=F(ISI,250),fill=(116,26,30))
for i,t in enumerate(['Pixel Fade','Örme Ekstra Kalın','Clean Heart','Silence Süzene Nakışlı','Falling Detail','Studio Stripe','Diş Desenli']):
    d.text((96,1010+i*78),t,font=F(IS,66),fill=(40,36,33));d.line((96,1084+i*78,1160,1084+i*78),fill=(176,168,154),width=2)
d.text((1160,1590),'kış',font=F(ISI,54),fill=(40,36,33),anchor='ra');pg.save('tex/pl.png')
knittex('k0',OR,2,(.12,.22,.74,.92));knittex('k1',PF,3,(.25,.30,.95,.98));knittex('k2',DP,4,(.0,.18,.85,.98));knittex('k3',HR,7,(.42,.30,.98,.98))
AD=diecut('dis',DD,3,900,12,(238,233,221))
# ---- masa
planks(0,.150,-1.25,1.9);box(-3,3,-3,4,-.80,-.78,simple('yer',(.10,.085,.07),.6),0)
# açık dergi
def page(n,cx,cy,rot,side,w=.205,h=.273):
    m,nt,b=pmat(n,.42,sp=.4);bumps(nt,b,[(noisen(nt,200,3),.05,.0004)]);r=math.radians(rot);c,s=math.cos(r),math.sin(r);N1,N2=60,24;v=[];uv=[]
    for j in range(N2+1):
        for i in range(N1+1):
            t=i/N1;q=t if side>0 else 1-t;px=side*q*w;py=(j/N2-.5)*h;z=.0065+.0125*math.sin(min(1,q*2.6)*math.pi/2)*(1-.42*q)+.0015*math.sin(q*5+j*.05)-(.004*(1-q/.03) if q<.03 else 0)
            if side>0:z+=.022*max(0,(q-.72)/.28)**2*max(0,1-(j/N2)/.5)**1.5
            v.append((cx+px*c-py*s,cy+px*s+py*c,z));uv.append((t,j/N2))
    obj(n,v,[(j*(N1+1)+i,j*(N1+1)+i+1,(j+1)*(N1+1)+i+1,(j+1)*(N1+1)+i) for j in range(N2) for i in range(N1)],m,uv).modifiers.new('s','SOLIDIFY').thickness=.0002
    pm=simple('yaprakblok',(.70,.67,.60),.9)
    for k in range(9):
        g=k*.0008;o=box(min(0,side*(w-.001-g*.8)),max(0,side*(w-.001-g*.8)),-h/2+.0005,h/2-.0005,.0006+g,.0011+g,pm,0);o.location=(cx,cy,0);o.rotation_euler=(0,0,r)
CX,CY,RO=-.115,.075,5
page('pl',CX,CY,RO,-1);page('pr',CX,CY,RO,1)
sheet3('a0',.315,.215,.165,.213,-7,.0008,(.004,.012,.0,.006),.0010,.5,thick=.0005);sheet3('a1',.30,-.055,.155,.20,6,.0012,(0,.006,.008,0),.0010,.5,thick=.0005)
sheet3('a2',-.375,-.215,.155,.20,9,.0012,(.006,0,0,.009),.0010,.5,thick=.0005);sheet3('a3',-.165,-.265,.150,.193,-5,.0022,(0,.007,.004,0),.0010,.5,thick=.0005);sheet3('a4',.155,-.285,.150,.193,8,.0012,(.0,.004,.009,.0),.0010,.5,thick=.0005)
sheet3('dis',.005,-.20,.17,.17*AD,-14,.0045,(0,0,0,0),.0008,.5,True,thick=.0005)
knit('k0',-.415,.36,.19,.22,14,.001,1);knit('k1',.345,-.30,.17,.19,-12,.001,2);knit('k2',.135,.375,.18,.19,-9,.001,3);knit('k3',-.02,-.455,.20,.16,6,.001,4)
yarn(.42,.42,.062,(.23,.02,.035),seed=2,tail=[(.38,.40,.01),(.30,.355,0),(.26,.42,0),(.20,.47,0),(.05,.46,0),(-.02,.40,0),(-.08,.45,0)])
yarn(-.20,.41,.052,(.72,.66,.54),seed=5,tail=[(-.23,.38,.01),(-.29,.30,0),(-.36,.245,0),(-.43,.20,0),(-.46,.08,0),(-.41,.0,0),(-.46,-.08,0)])
yarn(-.40,-.405,.046,(.05,.09,.24),seed=8)
# ahşap şişler
nd=simple('sis',(.62,.42,.22),.35)
for a,b_ in(((-.02,.53,.006),(.232,.325,.012)),((.06,.33,.012),(.33,.52,.007))):
    p,q=Vector(a),Vector(b_);dd=(q-p);o=cyl(0,0,0,.0032,dd.length,nd,20);o.location=(p+q)/2;o.rotation_euler=dd.to_track_quat('Z','Y').to_euler();bpy.ops.mesh.primitive_uv_sphere_add(radius=.0075,location=p);bpy.context.object.data.materials.append(nd)
# çay bardağı yerine seramik kupa
ce=simple('seramik',(.62,.58,.50),.35,Coat_Weight=.5);lathe([(0,0),(.034,0),(.039,.006),(.041,.05),(.0415,.085),(.040,.0865),(.038,.085),(.0375,.05),(.034,.012),(0,.010)],-.435,.155,0,ce);lathe([(0,0),(.0376,0)],-.435,.155,.068,simple('cay',(.16,.035,.008),.05));torus(-.392,.155,.045,.020,.005,ce).rotation_euler=(math.pi/2,0,0)
# ---- sabah ışığı, yaprak gölgesi
D=(.80,-.28,-.62);sun(D,5.2,(1,.87,.70),.9);gobo(D,-.75,.62,-.60,.66,2,1,.05,1.7);leaves(D,46,-.10,.18,.62,.42,1.5,.075)
world('apartment.exr',1.0,.4)
shoot((.04,-.80,1.12),(-.01,-.005,0),46,roll=-3,exp=.5,fstop=.9)
