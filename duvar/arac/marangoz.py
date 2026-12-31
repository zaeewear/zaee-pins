import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw
from mathutils import Matrix, noise as mn
R=random.Random(53);SL='cok-cepli-baggy-kargo-pantolon'
def kaydet(M,f):
    once=set(sc.collection.objects);f()
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
TR=lambda *a:Matrix.Translation(a);RO=lambda d,e:Matrix.Rotation(math.radians(d),4,e)
def ahsap(ad,c1,c2,eks,r=.55,yog=2.4,v=.2):
    m,nt,b=mat(ad);s=[13,13,13];s[eks]=.7;L=nt.links;n=noise(nt,yog,9,s);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*c1,1);mx.inputs[7].default_value=(*c2,1);L.new(ramp(nt,n,.33,.68),mx.inputs[0]);h=nt.nodes.new('ShaderNodeHueSaturation');L.new(mx.outputs[2],h.inputs['Color']);oi=nt.nodes.new('ShaderNodeObjectInfo');L.new(ramp(nt,oi.outputs['Random'],0,1,1-v,1+v),h.inputs['Value']);L.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.25;bu.inputs['Distance'].default_value=.002;L.new(n,bu.inputs['Height']);L.new(bu.outputs[0],b.inputs['Normal']);return m
mx_=ahsap('mx',(.36,.215,.105),(.60,.40,.22),0);my_=ahsap('my',(.36,.215,.105),(.60,.40,.22),1);mz_=ahsap('mz',(.36,.215,.105),(.60,.40,.22),2)
cx_=ahsap('cx',(.13,.062,.030),(.30,.155,.075),0,.4);cz_=ahsap('cz',(.13,.062,.030),(.30,.155,.075),2,.4);ac=ahsap('ac',(.62,.44,.25),(.80,.62,.40),0,.6);acz=ahsap('acz',(.62,.44,.25),(.80,.62,.40),2,.6)
sap=ahsap('sp',(.40,.20,.075),(.62,.36,.16),2,.3,3.,.3);cel=simple('cel',(.56,.57,.58),.24,1);dem=simple('dem',(.07,.07,.075),.45,.8);kir=simple('kir',(.55,.035,.02),.35);mavi=simple('mavi',(.02,.12,.36),.35);sari=simple('sari',(.80,.46,.03),.4);pir=simple('pir',(.78,.52,.20),.25,1);sy=simple('sy',(.015,.015,.017),.5)
def torna(pr_,M_,k=36):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('tn',[(r_*math.cos(a),r_*math.sin(a),h_) for r_,h_ in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],M_)
def levha(P,y0,y1,m,bev=.0015,delik=()):
    """xz çokgenini y boyunca kalınlaştır (Blender eğrisi: delikler desteklenir)"""
    c=bpy.data.curves.new('lv','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=(y1-y0)/2;c.bevel_depth=bev;c.bevel_resolution=2;c.materials.append(m)
    for q in(P,)+tuple(delik):
        s=c.splines.new('POLY');s.points.add(len(q)-1);s.use_cyclic_u=True
        for i,(x,z) in enumerate(q):s.points[i].co=(x,z,0,1)
    o=bpy.data.objects.new('lv',c);sc.collection.objects.link(o);o.matrix_world=TR(0,(y0+y1)/2,0)@RO(90,'X');return o
# ---------- arka duvar, delikli pano
dv=kaplama('dv','white_bricks',2.4,(.2,.1),.5,1.5,.5,.25);yuzey((-4,.62,0),(4,.62,0),(4,.62,4),(-4,.62,4),dv,8,4)
T=Image.new('RGB',(1000,1000),(134,146,130));D=ImageDraw.Draw(T);nz=cv2.resize(np.random.default_rng(1).random((60,60)).astype(np.float32),(1000,1000),interpolation=cv2.INTER_CUBIC)
for i in range(10):
    for j in range(10):x,y=50+i*100,50+j*100;D.ellipse((x-13,y-13,x+13,y+13),fill=(14,14,13));D.arc((x-15,y-15,x+15,y+15),20,160,fill=(170,182,166),width=3)
Image.fromarray(np.clip(np.asarray(T,np.float32)*(.92+.14*nz)[...,None],0,255).astype(np.uint8)).save('tex/mr_p.png');m,nt,b=mat('pano');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/mr_p.png');uvn=nt.nodes.new('ShaderNodeUVMap');nt.links.new(uvn.outputs[0],t.inputs[0]);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6
PX,PZ0,PZ1=1.72,1.06,2.42;gen('pn',[(-PX,.56,PZ0),(PX,.56,PZ0),(PX,.56,PZ1),(-PX,.56,PZ1)],[(0,1,2,3)],m,[(0,0),(PX*2/.36,0),(PX*2/.36,(PZ1-PZ0)/.36),(0,(PZ1-PZ0)/.36)],False)
for q in((-PX-.03,PX+.03,PZ0-.04,PZ0),(-PX-.03,PX+.03,PZ1,PZ1+.04)):kutu(q[0],q[1],.53,.60,q[2],q[3],mx_,.005)
# raf + ahşap ZAEE harfleri
kutu(-1.75,1.75,.34,.60,2.60,2.635,cx_,.006)
for x in(-1.5,-.5,.5,1.5):levha([(x-.012,2.60),(x-.012,2.46),(x+.012,2.46),(x+.012,2.60)],.56,.60,dem);tel([(x,.57,2.47),(x,.36,2.595)],.008,dem)
P,hr=logo_cizgi(SL);lw=.98;[levha([(-.06+(x-.5)*lw,2.637+(y if y>=0 else y)*lw*1.) for x,y in q],.40,.46,acz,.003) for q in [[(a,(hr-b_)) for a,b_ in p] for p in P]]
def kavanoz(x,s,m):
    kaydet(TR(x,.47,2.636),lambda:(torna([(0,0),(.045*s,0),(.048*s,.01),(.048*s,.10*s),(.038*s,.12*s),(.038*s,.135*s)],cam_),torna([(0,.004),(.043*s,.004),(.043*s,.075*s),(0,.08*s)],m),torna([(.041*s,.125*s),(.043*s,.128*s),(.043*s,.155*s),(0,.158*s)],dem)))
cam_=simple('cam',(.85,.95,.93),.03);cam_.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.18
for x,s,m in((-1.38,1.2,pir),(-1.23,1.,dem),(-1.08,1.2,kir),(-.92,1.,sari),(.92,1.3,mavi),(1.10,1.,pir),(1.27,1.15,dem),(1.42,1.,cel)):kavanoz(x,s,m)
# ---------- tezgâh
TZ=.90
for i in range(7):kutu(-1.9,1.9,-.62+i*.158,-.62+i*.158+.156,TZ-.075,TZ+R.uniform(-.0006,.0006),mx_,.0025)
kutu(-1.85,1.85,-.58,-.55,.60,TZ-.075,cx_,.004)
for x in(-1.0,-.20,.60):
    kutu(x-.33,x+.33,-.60,-.575,.625,.80,mx_,.006);kaydet(TR(x,-.60,.712)@RO(90,'X'),lambda:torna([(.010,0),(.010,.012),(.022,.022),(.024,.032),(.014,.040),(0,.041)],pir))
for x in(-1.78,1.70):kutu(x,x+.12,-.58,-.46,0,.83,cz_,.006);kutu(x,x+.12,.34,.46,0,.83,cz_,.006)
kutu(-1.8,1.8,-.50,.45,.20,.235,cx_,.004)
for k in range(9):kutu(-1.5+k*.03,-.2+R.uniform(-.2,.2),-.44+(k%4)*.11,-.36+(k%4)*.11,.235+(k//4)*.035,.265+(k//4)*.035,(mx_,cx_,ac)[k%3],.003)
for k in range(5):kaydet(TR(.65+(k%3)*.17,-.30+.10*(k//3),.235),lambda:torna([(0,0),(.075,0),(.08,.01),(.08,.16),(.075,.17),(0,.17)],(cel,dem,pir)[k%3]))
yer=kaplama('yer','wood_table_001',1.6,(0,0),.6,.6,.8,.6);yuzey((-4,-5,0),(4,-5,0),(4,.7,0),(-4,.7,0),yer,8,5.7)
# mengene
kutu(1.06,1.52,-.72,-.635,.63,TZ-.004,cx_,.008);kaydet(TR(1.29,-.72,.73)@RO(90,'X'),lambda:(torna([(.032,0),(.032,.018),(.019,.022),(.019,.13),(.028,.135),(.028,.175),(0,.18)],cel),));tel([(1.29-.15,-.875,.695),(1.29+.15,-.875,.765)],.011,sap)
for s in(-1,1):kaydet(TR(1.29+s*.15,-.875,.73+s*.035),lambda:torna([(0,-.02),(.018,-.014),(.02,0),(.018,.014),(0,.02)],sap))
# ---------- çerçeve + ürün
f=urun(SL,0);print(f.size);f=f.crop((0,0,f.width,int(f.width*1.30))) if f.height>f.width*1.3 else f;f.save('tex/mr_af.png');w=1.03;h=w*f.height/f.width;e=.075;tl=math.radians(8);MF=TR(-.10,.27,TZ+.001)@RO(-3,'Z')@Matrix.Rotation(-tl,4,'X')
def cer():
    for s in(-1,1):kutu(*sorted((s*w/2,s*(w/2+e))),0,.040,0,h+2*e,mz_,.004)
    for q in((0,e),(h+e,h+2*e)):kutu(-w/2,w/2,.0,.040,q[0],q[1],ac,.004)
    for s in(-1,1):
        for z in(e/2,h+1.5*e):
            for d in(-.018,.018):kaydet(TR(s*(w/2+e/2+0),-.001,z+d)@RO(90,'X'),lambda:torna([(.007,0),(.007,.0012),(0,.0012)],cx_,20))
    kutu(-w/2,w/2,.016,.034,e,e+h,cx_,0)
    # işkence: arkadan bar, yanlardan çeneler
    for z,m in((.24,kir),(h-.36,mavi)):
        X=w/2+e;kutu(-X-.16,X+.10,.050,.062,z-.016,z+.016,cel,.002);kutu(X,X+.040,-.030,.075,z-.022,z+.022,m,.007);kutu(-X-.062,-X-.022,-.030,.075,z-.022,z+.022,m,.007);tel([(-X-.02,-.005,z),(-X,-.005,z)],.009,cel);kaydet(TR(-X,-.005,z)@RO(-90,'Y'),lambda:torna([(0,0),(.017,0),(.017,.008),(0,.009)],dem));kaydet(TR(-X-.06,-.005,z)@RO(-90,'Y'),lambda:torna([(.008,0),(.008,.03),(.016,.035),(.0185,.06),(.0185,.13),(.014,.145),(0,.147)],sap))
kaydet(MF,cer);KS=[tuple(MF@Vector(p)) for p in((-w/2,.014,e+h),(w/2,.014,e+h),(w/2,.014,e),(-w/2,.014,e))];yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/mr_af.png',.82),1,1)
# ---------- panodaki aletler
def testere():
    B=[(0,0),(.46,.055)];n=46;P=[(0,0)]+[q for i in range(n) for q in((.46*i/n+.004,-.0045+.0*i),(.46*(i+1)/n,.0))]+[(.46,.055),(0,.125)];levha(P,-.0012,.0,cel,.0002)
    H=[(.045,.135),(.02,.15),(-.03,.145),(-.085,.155),(-.125,.135),(-.118,.10),(-.098,.075),(-.105,.035),(-.13,.01),(-.115,-.018),(-.07,-.02),(-.03,-.005),(.02,-.006),(.035,.04)];D_=[(-.02,.10),(-.06,.105),(-.072,.085),(-.062,.045),(-.075,.025),(-.03,.028),(-.008,.05)];levha([tuple(p[:2]) for p in egri([(x,z,0) for x,z in H+H[:1]],5)[:-1]],-.013,.011,sap,.003,([tuple(p[:2]) for p in egri([(x,z,0) for x,z in D_+D_[:1]],5)[:-1]],))
    for x,z in((.005,.035),(.0,.105)):kaydet(TR(x,-.014,z)@RO(90,'X'),lambda:torna([(.007,0),(.007,.002),(0,.003)],pir,16))
def cekic(L,m):
    def f_():
        kaydet(TR(0,0,0),lambda:torna([(0,0),(.014,.0),(.018,.02),(.016,.08),(.0115,.16),(.0115,L)],m));kaydet(TR(0,0,L-.012),lambda:(kutu(-.017,.017,-.014,.014,-.016,.018,dem,.003),kaydet(TR(.017,0,.001)@RO(90,'Y'),lambda:torna([(.010,0),(.010,.02),(.016,.026),(.016,.044),(.013,.047),(0,.047)],dem))));levha([(-.017,L+.004),(-.05,L+.002),(-.085,L-.022),(-.088,L-.026),(-.05,L-.012),(-.017,L-.026)],-.011,.011,dem,.001)
    return f_
def tornav(m,L):return lambda:(torna([(0,0),(.013,.004),(.0155,.02),(.0155,.075),(.010,.09),(.008,.095)],m,8),torna([(.0035,-L),(.0035,0)],cel,12),kutu(-.005,.005,-.001,.001,-L-.012,-L+.002,cel,.0005))
def iskarpela(g,L):return lambda:(torna([(0,.125),(.011,.122),(.0145,.11),(.0125,.06),(.0135,.02),(.010,.004),(0,0)],sap,24),torna([(.0145,.110),(.0155,.112),(.0155,.120),(.0145,.122)],pir,24),torna([(.0055,-.035),(.007,-.01),(.0095,.004)],cel,16),kutu(-g/2,g/2,-.002,.002,-L,-.03,cel,.0008))
def gonye():kutu(-.018,.018,-.009,.009,0,.17,sap,.003);kutu(.018,.27,-.0012,.0012,.135,.172,cel,.0004);[kutu(.03+i*.0095,.0306+i*.0095,-.0014,-.0012,.135,.135+(.012 if i%5 else .02),sy,0) for i in range(25)]
def anahtar(L):
    def f_():
        P=[(-.007,.02),(-.007,L-.02)]+[(-.020+.0*k,L+.0) for k in(0,)]+[(-.021,L+.018),(-.009,L+.032),(-.0085,L+.012),(.0085,L+.012),(.009,L+.032),(.021,L+.018),(.020,L),(.007,L-.02),(.007,.02)];levha(P,-.003,.003,cel,.001);t=np.linspace(0,6.283,28,endpoint=False);levha([(.0175*math.cos(a),.0175*math.sin(a)) for a in t],-.0035,.0035,cel,.001,([(.0095*math.cos(a),.0095*math.sin(a)) for a in np.linspace(0,6.283,6,endpoint=False)],))
    return f_
def kanca(x,z):tel([(x,.56,z),(x,.515,z),(x,.508,z+.014)],.0028,cel)
Yp=.525
kaydet(TR(-1.30,Yp,2.20)@RO(4,'Y'),testere);kanca(-1.32,2.27)
for x,L,m in((-1.40,.30,sap),(-1.25,.27,kir),(-1.10,.32,sap),(-.95,.25,mavi)):kaydet(TR(x,Yp,1.72-0*L),cekic(L,m));kanca(x-.022,1.72+L-.045);kanca(x+.022,1.72+L-.045)
kutu(-1.50,-.72,.49,.56,1.445,1.465,mx_,.003)
for i,(g,L) in enumerate(((.007,.13),(.010,.14),(.014,.14),(.019,.15),(.025,.15),(.030,.16),(.036,.16))):kaydet(TR(-1.43+i*.098,.522,1.468),iskarpela(g,L))
for i,(m,L) in enumerate(((kir,.12),(sari,.15),(mavi,.11),(kir,.17),(sy,.14),(sari,.10))):kaydet(TR(.78+i*.085,.522,1.468),tornav(m,L))
kutu(.72,1.50,.49,.56,1.445,1.465,mx_,.003)
kaydet(TR(.80,Yp,2.08),gonye);kanca(.95,2.235)
for i in range(6):kaydet(TR(1.13+i*.068,Yp,2.23-(.10+i*.022)),anahtar(.10+i*.022));kanca(1.13+i*.068,2.245)
kaydet(TR(.86,Yp,1.72),cekic(.24,sari));kanca(.838,1.915);kanca(.882,1.915)
for i,(x,z) in enumerate(((1.10,1.83),(1.32,1.83))):
    t=np.linspace(0,6.283,64,endpoint=False)
    if i==0:   # daire testere bıçağı
        n=36;levha([((.095 if k%2 else .083)*math.cos((k+.45*(k%2))*math.pi/n),(.095 if k%2 else .083)*math.sin((k+.45*(k%2))*math.pi/n)) for k in range(2*n)],-.0014,.0014,cel,.0003,([(.012*math.cos(a),.012*math.sin(a)) for a in t[::3]],)).matrix_world=TR(x,Yp+.012,z)@RO(90,'X')
    else:kaydet(TR(x,Yp+.005,z)@RO(90,'X'),lambda:(torna([(.0,.030),(.055,.030),(.062,.022),(.062,-.012),(0,-.012)],sari,48),torna([(.028,.0305),(.030,.032),(0,.033)],sy,32)))
# ---------- oyma levhası
c,al=logo(SL,1700,(0,0,0));W_,H_=2400,900;M_=Image.new('L',(W_,H_),0);M_.paste(al,((W_-c.width)//2,(H_-c.height)//2));a=np.asarray(M_,np.float32)/255
d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5);v=np.clip(d/34,0,1);v=v*(1+.06*np.sin(np.mgrid[0:H_,0:W_][1]/7.+np.mgrid[0:H_,0:W_][0]/19.));cv2.imwrite('tex/mr_y.png',np.clip(255-v*255,0,255).astype(np.uint8));cv2.imwrite('tex/mr_m.png',(cv2.GaussianBlur(a,(0,0),1.2)*255).astype(np.uint8))
lv=ahsap('lvh',(.22,.105,.048),(.46,.255,.125),0,.38,2.0,.0);nt=lv.node_tree;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket
def tx(fn):t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);t.image.colorspace_settings.name='Non-Color';u=nt.nodes.new('ShaderNodeUVMap');nt.links.new(u.outputs[0],t.inputs[0]);return t.outputs[0]
mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(.74,.52,.29,1);nt.links.new(tx('tex/mr_m.png'),mx.inputs[0]);nt.links.new(src,mx.inputs[6]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=1;bu.inputs['Distance'].default_value=.016;nt.links.new(tx('tex/mr_y.png'),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
LW,LH=.66,.2475;MO=TR(-.52,-.475,TZ+.004)@RO(7,'Z')@RO(-62+0,'X') if 0 else TR(-.55,-.50,TZ+.002)@RO(6,'Z')@RO(38,'X')
kaydet(MO,lambda:(yuzey((-LW/2,0,.0405),(LW/2,0,.0405),(LW/2,LH,.0405),(-LW/2,LH,.0405),lv,1,1),kutu(-LW/2,LW/2,0,LH,.004,.040,cx_,.002)))
kaydet(TR(-.55,-.50,TZ)@RO(6,'Z'),lambda:kutu(-.22,.22,.16,.20,0,.115,mx_,.003))
# ---------- rende
def rende():
    P=[(-.13,0),(.13,0),(.13,.045),(.09,.052),(-.09,.052),(-.13,.045)];levha(P,-.032,.032,sap,.004);kutu(-.131,.131,-.0325,.0325,-.002,.004,cel,.001);kaydet(TR(.015,0,.03)@RO(-42,'Y'),lambda:kutu(-.002,.002,-.024,.024,-.01,.13,cel,.001));kaydet(TR(-.01,0,.035)@RO(-30,'Y'),lambda:kutu(-.008,.008,-.024,.024,0,.07,sap,.003));kaydet(TR(-.095,0,.052),lambda:torna([(.010,0),(.010,.015),(.022,.03),(.024,.045),(.015,.058),(0,.06)],cz_));H=[(.055,.052),(.10,.052),(.112,.085),(.125,.135),(.118,.15),(.10,.145),(.092,.11),(.07,.08)];levha([tuple(p[:2]) for p in egri([(x,z,0) for x,z in H+H[:1]],5)[:-1]],-.011,.011,cz_,.004)
kaydet(TR(.62,-.40,TZ+.024)@RO(158,'Z'),rende);kutu(.20,1.06,-.47,-.33,TZ,TZ+.022,ac,.002)
# tokmak, kalem, metre, tutkal
kaydet(TR(1.28,-.10,TZ+.045)@RO(-35,'Z')@RO(90,'Y'),lambda:(torna([(0,-.20),(.015,-.198),(.017,-.12),(.013,.0),(.013,.05)],sap),));kaydet(TR(1.28,-.10,TZ)@RO(-35,'Z'),lambda:kutu(.03,.13,-.075,.075,0,.092,mx_,.010))
kaydet(TR(.02,-.45,TZ+.006)@RO(-24,'Z')@RO(90,'Y'),lambda:(torna([(.0055,0),(.0055,.15)],kir,6),torna([(.0055,.15),(.0018,.168)],ac,12),torna([(.0018,.168),(.0002,.174)],sy,8),torna([(.0055,-.012),(.0055,0)],pir,12)))
kutu(.03,.34,-.565,-.538,TZ,TZ+.0022,cel,.0004);[kutu(.035+i*.01,.0355+i*.01,-.565,-.565+(.007 if i%5 else .012),TZ+.0022,TZ+.0024,sy,0) for i in range(30)]
kaydet(TR(1.10,.22,TZ),lambda:(torna([(0,0),(.042,0),(.045,.006),(.045,.13),(.036,.15),(.018,.165),(.018,.175)],sari),torna([(.021,.172),(.019,.20),(.006,.225),(.004,.245),(0,.246)],kir),torna([(.0455,.035),(.0457,.036),(.0457,.10),(.0455,.101)],simple('et',(.85,.80,.70),.7))))
kaydet(TR(1.30,.26,TZ),lambda:(torna([(0,0),(.055,0),(.060,.005),(.060,.11),(.055,.11),(.055,.01)],dem),[tel([(.03*math.cos(a),.03*math.sin(a),.01),(.05*math.cos(a),.05*math.sin(a),.24+.02*(i%3))],.0045,(kir,sap,mavi,sy,sari)[i%5]) for i,a in enumerate(np.linspace(0,6.283,9,endpoint=False))]))
# ---------- talaşlar
ts,nt,b=mat('talas');oi=nt.nodes.new('ShaderNodeObjectInfo');h_=nt.nodes.new('ShaderNodeHueSaturation');h_.inputs['Color'].default_value=(.82,.60,.35,1);nt.links.new(ramp(nt,oi.outputs['Random'],0,1,.75,1.12),h_.inputs['Value']);nt.links.new(h_.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;out=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0];tr=nt.nodes.new('ShaderNodeBsdfTranslucent');nt.links.new(h_.outputs[0],tr.inputs[0]);mm=nt.nodes.new('ShaderNodeMixShader');mm.inputs[0].default_value=.4;nt.links.new(b.outputs[0],mm.inputs[1]);nt.links.new(tr.outputs[0],mm.inputs[2]);nt.links.new(mm.outputs[0],out.inputs[0])
def talas(M,r,tur,g,ad):
    N=int(tur*26);V=[]
    for i in range(N+1):
        t=i/N;a=t*tur*6.283;rr=r*(1-.45*t);c=Vector((ad*t*tur+.15*g*math.sin(a),rr*math.cos(a),rr*math.sin(a)))
        for s in(-1,1):V.append(M@(c+Vector((s*g/2*(1-.3*abs(2*t-1)**6),0,0))))
    gen('tl',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(N)],ts)
def serp(n,cx,cy,sx,sy_,z,yig=0):
    for _ in range(n):
        x,y=R.gauss(cx,sx),R.gauss(cy,sy_);r=R.uniform(.010,.024);y=max(-.60,min(.22,y)) if z>.5 else y;talas(TR(x,y,z+r*.95+yig*R.random()*math.exp(-((x-cx)/sx)**2))@Matrix.Rotation(R.uniform(0,6.3),4,'Z')@Matrix.Rotation(R.uniform(-.25,.25),4,'Y')@Matrix.Rotation(R.uniform(0,6.3),4,'X'),r,R.uniform(1.2,3.2),R.uniform(.012,.030),R.uniform(.003,.012))
serp(34,.42,-.42,.13,.07,TZ,.06);serp(26,.30,-.30,.35,.12,TZ);serp(16,-.95,-.42,.16,.09,TZ);serp(9,.88,-.52,.12,.05,TZ);serp(60,.4,-.85,.55,.18,0,.03);serp(20,-.8,-.9,.4,.2,0)
talas(kaydet and TR(.60,-.40,TZ+.095)@RO(60,'Z')@RO(20,'Y'),.026,3.4,.040,.004);talas(TR(.54,-.43,TZ+.085)@RO(30,'Z'),.020,2.6,.040,.006)
V=[];F=[]
for _ in range(9000):
    x,y=R.gauss(.2,.62),R.gauss(-.33,.16)
    if not(-1.85<x<1.85 and -.62<y<.42):continue
    s=R.uniform(.0008,.0026);b0=len(V);a=R.uniform(0,6.3);V+=[(x+s*math.cos(a),y+s*math.sin(a),TZ+.0008),(x-s*math.sin(a),y+s*math.cos(a),TZ+.0008),(x-s*math.cos(a),y-s*math.sin(a),TZ+.0008+s)];F.append((b0,b0+1,b0+2))
gen('toz',V,F,simple('toz',(.80,.60,.36),.9),None,False)
# ---------- çalışma lambası
kaydet(TR(-1.42,.18,TZ),lambda:(torna([(0,0),(.085,0),(.09,.008),(.085,.022),(.02,.028),(.012,.04)],kir,48),tel([(0,0,.03),(-.10,0,.36)],.0085,cel),tel([(-.10,0,.36),(.17,-.10,.60)],.0085,cel),kaydet(TR(-.10,0,.36)@RO(90,'X'),lambda:torna([(0,-.016),(.017,-.016),(.017,.016),(0,.016)],dem)),kaydet(TR(.17,-.10,.60)@RO(24,'Y')@RO(-28,'X'),lambda:(torna([(.0,.055),(.024,.050),(.030,.02),(.085,-.085),(.083,-.086),(.027,.018),(0,.03)],kir,48),torna([(0,.0),(.022,-.02),(.028,-.045),(.018,-.065),(0,-.072)],isikli('ap',(1,.72,.42),16),24)))))
l=bpy.data.lights.new('sp','SPOT');l.energy=26;l.color=(1,.70,.42);l.spot_size=1.9;l.spot_blend=.8;l.shadow_soft_size=.04;o=bpy.data.objects.new('sp',l);o.location=(-1.25,.06,TZ+.50);o.rotation_euler=Vector((.45,-.35,-.75)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
# ---------- pencereden giren güneş
for q in((-1.2,-3.2,0,4),(.15,3,0,4),(-1.2,.15,0,1.75),(-1.2,.15,3.25,5)):kutu(-2.95,-2.90,*sorted(q[:2]),q[2],q[3],sy,0)
for y in(-.52,):kutu(-2.94,-2.91,y-.03,y+.03,1.75,3.25,sy,0)
kutu(-2.94,-2.91,-1.2,.15,2.48,2.53,sy,0)
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];e_=nt.nodes.new('ShaderNodeTexEnvironment');e_.image=bpy.data.images.load(K+'ph/artist_workshop.hdr' if os.path.exists(K+'ph/artist_workshop.hdr') else K+'ph/lythwood_room.hdr');nt.links.new(e_.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.75
l=bpy.data.lights.new('g','SUN');l.energy=5.2;l.color=(1,.82,.58);l.angle=math.radians(.9);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-3.0,-1.55,1.65))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
alan((1.6,-3.0,2.8),(0,0,1.2),1.8,1.8,60,(.95,.96,1)).visible_glossy=False
cek((-.55,-3.65,1.86),(-.03,.05,1.70),36.5,float(os.environ.get('EX','.1')),4.5,3.95)
D=oku();D,_=yapistir(D,KS,f,OUT);yaz(D)
