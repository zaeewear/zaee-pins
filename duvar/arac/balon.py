import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw
from mathutils import Matrix, noise as mn
R=random.Random(64);SL='sandstorm-baskili-oversize-tisort'
def kaydet(M,f):
    once=set(sc.collection.objects);f()
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
TR=lambda *a:Matrix.Translation(a);RO=lambda d,e:Matrix.Rotation(math.radians(d),4,e)
def kop(me,M):o=bpy.data.objects.new('i',me);o.matrix_world=M;sc.collection.objects.link(o)
def al_(o):d=o.data;bpy.data.objects.remove(o);return d
def mix(nt,f,a,b,bl='MIX'):
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type=bl
    for i,v in((0,f),(6,a),(7,b)):
        if isinstance(v,(int,float)):x.inputs[i].default_value=v
        elif isinstance(v,tuple):x.inputs[i].default_value=(*v,1)
        else:nt.links.new(v,x.inputs[i])
    return x.outputs[2]
PUS=(.96,.66,.50)
def pus(m,L=1500.):
    """uzaklaştıkça sabah pusuna karışsın"""
    nt=m.node_tree;out=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0];s=out.inputs[0].links[0].from_socket;cd=nt.nodes.new('ShaderNodeCameraData');a=nt.nodes.new('ShaderNodeMath');a.operation='DIVIDE';a.inputs[1].default_value=-L;nt.links.new(cd.outputs['View Distance'],a.inputs[0]);e=nt.nodes.new('ShaderNodeMath');e.operation='EXPONENT';nt.links.new(a.outputs[0],e.inputs[0]);em=nt.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(*PUS,1);em.inputs[1].default_value=.95;mx=nt.nodes.new('ShaderNodeMixShader');nt.links.new(e.outputs[0],mx.inputs[0]);nt.links.new(em.outputs[0],mx.inputs[1]);nt.links.new(s,mx.inputs[2]);nt.links.new(mx.outputs[0],out.inputs[0]);return m
# ---------- Kapadokya
G=-46.
def zem(x,y):
    p=Vector((x*.006,y*.006,1.7));v=abs(mn.noise(p*1.25));h=mn.fractal(p*1.2,1.,2.,3);r=1-abs(mn.noise(Vector((x*.022+.8*h,y*.022,5))))*2
    d=20*h+12*r*r*min(1,.25+v*2)+3*(1-abs(mn.noise(Vector((x*.07,y*.07,2))))*2)*min(1,.2+v*2)
    if y>560:d+=(y-560)*.11*(.7+.6*mn.noise(Vector((x*.002,0,3))))
    return G+d-6
nx,ny=520,560;V=[]
for j in range(ny+1):
    y=22+1500*(j/ny)**2.1;hw=30+y*.56
    for i in range(nx+1):x=(-1+2*i/nx)*hw;V.append((x,y,zem(x,y)))
def kayac(ad,koyu=False):
    m,nt,b=mat(ad);ge=nt.nodes.new('ShaderNodeNewGeometry');s=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(ge.outputs['Position'],s.inputs[0])
    mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.012,.012,.30);nt.links.new(ge.outputs['Position'],mp.inputs[0]);n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.;n.inputs['Detail'].default_value=6;nt.links.new(mp.outputs[0],n.inputs['Vector'])
    cr=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(n.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements;K_=((.30,(.50,.27,.17)),(.42,(.80,.60,.42)),(.52,(.70,.40,.27)),(.60,(.88,.74,.56)),(.72,(.60,.34,.22)));e[0].position=K_[0][0];e[0].color=(*K_[0][1],1);e[1].position=K_[-1][0];e[1].color=(*K_[-1][1],1)
    for p,c in K_[1:-1]:q=e.new(p);q.color=(*c,1)
    m2=nt.nodes.new('ShaderNodeMapping');m2.inputs['Scale'].default_value=(.9,.9,.12);nt.links.new(ge.outputs['Position'],m2.inputs[0]);n2=nt.nodes.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=.55;n2.inputs['Detail'].default_value=9;nt.links.new(m2.outputs[0],n2.inputs['Vector']);c=mix(nt,.55,cr.outputs[0],mix(nt,ramp(nt,n2.outputs[0],.3,.7),(.55,.48,.44),(1.,1.,1.)),'MULTIPLY')
    if not koyu:   # düzlüklerde çalılar
        nz=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(ge.outputs['Normal'],nz.inputs[0]);n3=nt.nodes.new('ShaderNodeTexNoise');n3.inputs['Scale'].default_value=.35;n3.inputs['Detail'].default_value=8;nt.links.new(ge.outputs['Position'],n3.inputs['Vector']);mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';nt.links.new(ramp(nt,nz.outputs[2],.80,.95),mu.inputs[0]);nt.links.new(ramp(nt,n3.outputs[0],.50,.60),mu.inputs[1]);c=mix(nt,mu.outputs[0],c,(.17,.19,.075))
    nt.links.new(c,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.7;bu.inputs['Distance'].default_value=.6;nt.links.new(n2.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);return pus(m)
ky=kayac('kayac');gen('arz',V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],ky)
kk=kayac('koni',True);bz=pus(simple('bazalt',(.16,.115,.095),.9))
def peri(sd,sapka):
    k,n=46,40;q=random.Random(sd);H=1.;V=[];ox=q.uniform(-.05,.05)
    pr=lambda t:(.36*(1-t)**.62*(1-.10*math.sin(t*9+sd))+.045+.12*math.exp(-t*9))
    for j in range(k+1):
        t=j/k
        for i in range(n):a=2*math.pi*i/n;d=Vector((math.cos(a),math.sin(a),0));r=pr(t)*(1+.16*mn.noise(Vector((d.x*1.6+sd,d.y*1.6,t*2.2)))+.07*mn.noise(Vector((d.x*5+sd,d.y*5,t*1.5)))+.05*abs(mn.noise(Vector((d.x*9,d.y*9,sd)))));V.append((d.x*r+ox*t,d.y*r,H*t))
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k) for i in range(n)]+[tuple(k*n+i for i in range(n))];o=gen('pr',V,F,kk);A=al_(o);B=None
    if sapka:
        V=[]
        for j in range(21):
            t=math.pi*j/20
            for i in range(30):a=2*math.pi*i/30;d=Vector((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)));g=1+.35*mn.fractal(d*1.4+Vector((sd,0,0)),1.,2.,4);V.append((ox+d.x*.115*g,d.y*.115*g,1.055+d.z*.085*g*(1 if d.z>0 else .7)))
        B=al_(gen('sp',V,[(j*30+i,j*30+(i+1)%30,(j+1)*30+(i+1)%30,(j+1)*30+i) for j in range(20) for i in range(30)],bz))
    return A,B
PE=[peri(s,s%4!=3) for s in range(9)]
def dik(x,y,h):
    A,B=R.choice(PE);w_=h*R.uniform(.75,1.05);M=TR(x,y,zem(x,y)-h*.10)@RO(R.uniform(0,360),'Z')@Matrix.Diagonal((w_,w_,h,1));kop(A,M)
    if B:kop(B,M)
for cx,cy,n,s,hh in((-26,62,15,9,17),(27,74,16,11,18),(-8,96,10,14,15),(-52,130,24,20,20),(48,150,26,22,22),(6,170,22,24,19),(-95,240,34,40,24),(80,260,36,44,25),(0,330,34,60,24),(-160,420,30,60,28),(170,430,30,60,28),(18,52,7,6,11),(-14,48,6,5,9)):
    for _ in range(n):dik(R.gauss(cx,s),max(40,R.gauss(cy,s*.7)),hh*R.uniform(.45,1.1))
# çalı ve kavaklar
ag=pus(simple('ag',(.075,.11,.035),.9));k_=al_(gen('ka',[((.12*math.sin(math.pi*t)**.7+.01)*(1+.35*mn.noise(Vector((math.cos(a)*2,math.sin(a)*2,t*9))))*math.cos(a),(.12*math.sin(math.pi*t)**.7+.01)*(1+.35*mn.noise(Vector((math.cos(a)*2+7,math.sin(a)*2,t*9))))*math.sin(a),t) for t in np.linspace(0,1,22) for a in np.linspace(0,6.283,16,endpoint=False)],[(j*16+i,j*16+(i+1)%16,(j+1)*16+(i+1)%16,(j+1)*16+i) for j in range(21) for i in range(16)],ag))
for _ in range(420):
    y=45+R.random()**1.6*420;x=R.uniform(-1,1)*(18+y*.5);z=zem(x,y);kop(k_,TR(x,y,z-.4)@Matrix.Scale(R.uniform(2.5,7),4)@Matrix.Diagonal((R.uniform(.9,2.6),R.uniform(.9,2.6),R.uniform(.5,1.),1)))
# ---------- balon dokusu
c,al=logo(SL,1500,(0,0,0))
def doku(fn,taban,s1,s2,yazi,desen,W=4096,H=2048,yb=(.385,.665)):
    T=Image.new('RGB',(W,H),taban);D=ImageDraw.Draw(T);n=24;g=W/n
    if desen=='serit':
        for i in range(n):
            if i%4==0:D.rectangle((i*g,0,(i+1)*g,H),fill=s1)
            elif i%4==2:D.rectangle((i*g,0,(i+1)*g,H),fill=s2)
    elif desen=='zik':
        for r,(y,cc) in enumerate(((.18,s1),(.27,s2),(.80,s2),(.89,s1))):
            P=[(i*g/2,H*y+(H*.035 if i%2 else -H*.035)) for i in range(2*n+1)];D.polygon(P+[(x,yy+H*.075) for x,yy in P[::-1]],fill=cc)
    elif desen=='halka':
        for y0,y1,cc in((0,.14,s1),(.20,.27,s2),(.76,.83,s2),(.88,1,s1)):D.rectangle((0,H*y0,W,H*y1),fill=cc)
    elif desen=='capraz':
        for i in range(-n,2*n,4):
            for cc,o in((s1,0),(s2,2)):D.polygon([((i+o)*g,0),((i+o+2)*g,0),((i+o+2+12)*g,H),((i+o+12)*g,H)],fill=cc)
    yb0,yb1=1-yb[1],1-yb[0];D.rectangle((0,H*yb0,W,H*yb1),fill=taban);[D.rectangle((0,H*y,W,H*(y+.012)),fill=s1) for y in(yb0,yb1-.012)]
    lw=int(W*.27);lh=int(lw*al.height/al.width*1.0);L=al.resize((lw,lh),3)
    for q in(0,1,2):T.paste(yazi,(int(W*(q/3+1/6)-lw/2),int(H*(yb0+yb1)/2-lh/2)),L)
    for i in range(n+1):D.line((i*g,0,i*g,H),fill=tuple(int(v*.72) for v in taban),width=5)
    T.save('tex/'+fn);return 'tex/'+fn
def zarf_mat(fn,uz):
    m,nt,b=mat('zf'+fn);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45;b.inputs['Sheen Weight'].default_value=.2;tr=nt.nodes.new('ShaderNodeBsdfTranslucent');nt.links.new(t.outputs[0],tr.inputs[0]);out=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0];mm=nt.nodes.new('ShaderNodeMixShader');mm.inputs[0].default_value=.30;nt.links.new(b.outputs[0],mm.inputs[1]);nt.links.new(tr.outputs[0],mm.inputs[2]);nt.links.new(mm.outputs[0],out.inputs[0])
    n=noise(nt,1.4,6);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.35;bu.inputs['Distance'].default_value=.08;nt.links.new(n,bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
    return pus(m) if uz else m
def zarf(m,Rz=5.0,H=10.4,seg=14):
    pr=egri([(.115,0,0),(.42,0,.10),(.80,0,.25),(.98,0,.41),(.985,0,.55),(.84,0,.76),(.52,0,.92),(.18,0,.99),(.002,0,1.0)],8);N=24*8;V=[];uv=[];k=len(pr);L=[0]
    for i in range(1,k):L.append(L[-1]+math.dist(pr[i],pr[i-1]))
    for i,(r,_,z) in enumerate(pr):
        for j in range(N+1):
            a=2*math.pi*j/N;f=(j%8)/8;bl=1+.030*math.sin(math.pi*f)*(1-.3*z);kr=.012*math.sin(z*150+math.sin(j*.785)*2)*max(0,1-z*5);V.append((r*Rz*(bl+kr)*math.cos(a),r*Rz*(bl+kr)*math.sin(a),z*H));uv.append((j/N,z))
    F=[(i*(N+1)+j,i*(N+1)+j+1,(i+1)*(N+1)+j+1,(i+1)*(N+1)+j) for i in range(k-1) for j in range(N)];return gen('zarf',V,F,m,uv)
# sepet
hs,nt,b=mat('hasir');tc=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],s.inputs[0])
ad=nt.nodes.new('ShaderNodeMath');nt.links.new(s.outputs[0],ad.inputs[0]);nt.links.new(s.outputs[1],ad.inputs[1])
cm=nt.nodes.new('ShaderNodeCombineXYZ');nt.links.new(ad.outputs[0],cm.inputs[0]);nt.links.new(s.outputs[2],cm.inputs[1]);bk=nt.nodes.new('ShaderNodeTexBrick');bk.inputs['Scale'].default_value=1;bk.inputs['Brick Width'].default_value=.075;bk.inputs['Row Height'].default_value=.024;bk.inputs['Mortar Size'].default_value=.004;bk.inputs['Mortar Smooth'].default_value=1;bk.inputs['Color1'].default_value=(.42,.22,.08,1);bk.inputs['Color2'].default_value=(.60,.36,.15,1);bk.inputs['Mortar'].default_value=(.10,.045,.015,1);nt.links.new(cm.outputs[0],bk.inputs['Vector']);nt.links.new(bk.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;bu=nt.nodes.new('ShaderNodeBump');bu.invert=True;bu.inputs['Distance'].default_value=.02;nt.links.new(bk.outputs['Fac'],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
der=simple('deri',(.13,.045,.018),.45);cel=simple('cel',(.60,.60,.62),.22,1);ip=simple('ip',(.62,.50,.34),.85);sy=simple('sy',(.02,.02,.022),.5)
def torna(pr_,M_,k=32):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('tn',[(r_*math.cos(a),r_*math.sin(a),h_) for r_,h_ in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],M_)
alv,nt,b=mat('alev');out=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0];tc=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],s.inputs[0]);cr=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(s.outputs[2],cr.inputs[0]);e=cr.color_ramp.elements;e[0].color=(.10,.30,1,1);e[1].color=(1,.18,.02,1);q=e.new(.22);q.color=(1,.62,.18,1);q=e.new(.6);q.color=(1,.42,.07,1);em=nt.nodes.new('ShaderNodeEmission');em.inputs[1].default_value=9;nt.links.new(cr.outputs[0],em.inputs[0]);lw_=nt.nodes.new('ShaderNodeLayerWeight');lw_.inputs[0].default_value=.4;tr=nt.nodes.new('ShaderNodeBsdfTransparent');mm=nt.nodes.new('ShaderNodeMixShader');nt.links.new(ramp(nt,lw_.outputs[1],.35,.95),mm.inputs[0]);nt.links.new(em.outputs[0],mm.inputs[1]);nt.links.new(tr.outputs[0],mm.inputs[2]);nt.links.new(mm.outputs[0],out.inputs[0])
def sepet(W=2.3,D_=1.5,H=1.15,zm=2.55,rm=.58):
    kutu(-W/2,W/2,-D_/2,D_/2,0,H,hs,.07);kutu(-W/2-.03,W/2+.03,-D_/2-.03,D_/2+.03,-.03,.10,der,.03)
    P=[(-W/2,-D_/2,H),(W/2,-D_/2,H),(W/2,D_/2,H),(-W/2,D_/2,H)];tel(P,.075,der,True)
    for x in(-W*.17,W*.17):kutu(x-.02,x+.02,-D_/2-.012,-D_/2+.01,.02,H,der,.004)
    ust=[(-.5,-.34),(.5,-.34),(.5,.34),(-.5,.34)];zt=2.15
    for (x,y,_),(u,v) in zip(P,ust):tel([(x*.94,y*.94,H),(u,v,zt)],.036,der);tel([(u,v,zt),(u*rm*1.75,v*rm*2.,zm+.12)],.010,cel);tel([(u,v,zt),(u*.4*rm*1.9,v*rm*2.4,zm+.12)],.010,cel)
    tel([(u,v,zt) for u,v in ust],.03,cel,True);tel([(-.5,0,zt),(.5,0,zt)],.03,cel)
    for x in(-.17,.17):
        kaydet(TR(x,0,zt-.05),lambda:(torna([(.05,-.18),(.10,-.15),(.12,.02),(.115,.10),(.10,.10),(.095,.02),(0,.0)],cel),torna([(.0,.06),(.085,.10),(.10,.28),(.085,.60),(.045,.95),(.002,1.2)],alv)))
        for z in(.05,-.06):kaydet(TR(x,0,zt-.05),lambda:tel([(.13*math.cos(a),.13*math.sin(a),z) for a in np.linspace(0,6.283,24,endpoint=False)],.012,simple('bk',(.75,.33,.14),.3,1),True))
    for x in(-.85,.85):kaydet(TR(x,-D_/2-.10,.62),lambda:(torna([(0,-.24),(.075,-.22),(.09,-.10),(.075,.04),(.03,.09),(.035,.14)],simple('kum',(.72,.60,.42),.9)),tel([(0,0,.10),(0,.06,.48)],.008,ip)))
# ---------- ana balon + ürün afişi
f=urun(SL,2);w=5.35;h=w*f.height/f.width
if h>w*1.32:f=f.crop((0,0,f.width,int(f.width*1.32)));h=w*1.32
f.save('tex/bl_af.png');ZS=h+.72
lac=(24,38,74);krm=(244,232,208);kir=(196,62,34);tur=(232,140,44)
kaydet(TR(0,0,ZS+2.55)@RO(-90+0,'Z')@RO(-60,'Z'),lambda:zarf(zarf_mat(doku('bl_1.png',krm,kir,lac,lac,'serit',yb=(.215,.415)),False)))
kaydet(TR(0,0,ZS)@RO(-7,'Z'),sepet)
ahs=simple('ahs',(.36,.19,.08),.5);kenar=simple('kenar',(.86,.78,.62),.8)
MA=RO(-2.5,'Z')@RO(1.2,'Y');e=.20
def afis():
    kutu(-w/2-e,w/2+e,.012,.03,-e,h+e,kenar,0)
    kaydet(TR(-w/2-e-.22,.02,h+e+.05)@RO(90,'Y'),lambda:torna([(0,0),(.055,.0),(.055,w+2*e+.44),(0,w+2*e+.44)],ahs));kaydet(TR(-w/2-e-.10,.02,-e-.04)@RO(90,'Y'),lambda:torna([(0,0),(.045,.0),(.045,w+2*e+.20),(0,w+2*e+.20)],ahs))
    for x in(-w/2-e-.22,w/2+e+.22):
        kaydet(TR(x,.02,h+e+.05),lambda:torna([(0,-.10),(.075,-.075),(.10,0),(.075,.075),(0,.10)],simple('pr',(.80,.52,.18),.25,1)))
    for i in range(15):kaydet(TR(-w/2+.05+i*(w-.1)/14,.02,h+e-.03),lambda:tel([(0,-.066*math.cos(a),.08+.075*math.sin(a)) for a in np.linspace(0,6.283,18,endpoint=False)],.011,ip,True))
    n=13;g=(w+2*e)/n   # bayrakçıklar
    for i in range(n):
        x=-w/2-e+i*g;m=simple('by%d'%i,[(.55,.06,.02),(.85,.72,.50),(.012,.022,.075),(.80,.30,.03)][i%4],.8);gen('by',[(x+.02,.02,-e-.06),(x+g-.02,.02,-e-.06),(x+g/2,.02+.05*math.sin(i*2),-e-.62)],[(0,1,2)],m,None,False)
kaydet(MA,afis)
for x in(-w/2-.05,-1.0,1.0,w/2+.05):
    p=MA@Vector((x,.02,h+e+.09));tel([tuple(p),(max(-1.08,min(1.08,x*.5)),-.10,ZS+.02)],.017,ip)
KS=[tuple(MA@Vector(p)) for p in((-w/2,0,h),(w/2,0,h),(w/2,0,0),(-w/2,0,0))];yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/bl_af.png',.8),1,1)
# ---------- uzaktaki balonlar
FN=[doku('bl_2.png',(226,86,38),(250,214,120),(120,24,30),(255,246,226),'zik',2048,1024),doku('bl_3.png',(28,86,120),(244,232,208),(240,160,50),(250,242,224),'halka',2048,1024),doku('bl_4.png',(250,200,60),(200,50,40),(30,60,110),(30,40,80),'capraz',2048,1024),doku('bl_5.png',(150,30,50),(240,180,160),(250,226,196),(255,240,224),'serit',2048,1024),doku('bl_6.png',(36,120,104),(246,226,170),(224,90,50),(250,242,220),'zik',2048,1024)]
once=set(sc.collection.objects);SP=[];sepet();SP=[(o.data,o.matrix_world.copy()) for o in set(sc.collection.objects)-once];[bpy.data.objects.remove(o) for o in set(sc.collection.objects)-once];ZM=[al_(zarf(zarf_mat(fn,True))) for fn in FN]
for i,(x,y,z) in enumerate(((-9.2,45,6.2),(14.5,38,-4.0),(18.5,66,18.5),(-19,85,23),(-11.2,60,-8.5),(9.5,96,-7),(-46,150,4),(39,140,3),(58,230,26),(-13,190,-10),(-70,260,28),(24,250,6),(-34,330,2),(78,380,14),(-120,420,16),(4,420,20),(60,520,0))):
    M=TR(x,y,z)@RO(-150-math.degrees(math.atan2(x+2.2,y+25))+R.uniform(-9,9),'Z');kop(ZM[i%5],M@TR(0,0,2.55));[kop(d,M@q) for d,q in SP]
# ---------- gökyüzü + ışık
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],s.inputs[0]);cr=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(s.outputs[2],cr.inputs[0]);e_=cr.color_ramp.elements;e_[0].position=0;e_[0].color=(.96,.66,.50,1);e_[1].position=1;e_[1].color=(.12,.22,.50,1)
for p,q in((.05,(1.,.68,.45,1)),(.14,(.92,.62,.52,1)),(.28,(.55,.55,.70,1)),(.5,(.28,.40,.68,1))):x=e_.new(p);x.color=q
# ince pembe bulutlar
mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(2.2,2.2,15);nt.links.new(tc.outputs['Generated'],mp.inputs[0]);n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.5;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.58;n.inputs['Distortion'].default_value=.4;nt.links.new(mp.outputs[0],n.inputs['Vector']);mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';nt.links.new(ramp(nt,n.outputs[0],.50,.74),mu.inputs[0]);nt.links.new(ramp(nt,s.outputs[2],.02,.12),mu.inputs[1]);nt.links.new(mix(nt,mu.outputs[0],cr.outputs[0],(1.25,.80,.62)),bg.inputs[0]);bg.inputs[1].default_value=.95
l=bpy.data.lights.new('g','SUN');l.energy=5.6;l.color=(1,.74,.48);l.angle=math.radians(1.2);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-3.0,-2.0,1.6))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cek((-2.2,-25.5,7.2),(0,0,7.45),30,float(os.environ.get('EX','-.08')),11,26);sc.render.engine='CYCLES';sc.camera.data.clip_end=5000
D=oku();D,_=yapistir(D,KS,f,OUT);yaz(D)
