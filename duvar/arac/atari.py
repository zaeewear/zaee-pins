import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
from mathutils import Matrix, noise as mn
R=random.Random(64);SL='full-tasli-zaee-nakisli-oversize-zipp-hoodie';FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def kaydet(M,f):
    once=set(sc.collection.objects);f()
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
def plas(ad,c,r=.28):
    m=simple(ad,c,r);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Coat Weight'].default_value=.4;return m
sy=plas('sy',(.012,.012,.016),.35);kr=simple('kr',(.55,.56,.58),.2,1);RN=dict(pembe=(1,.03,.38),mavi=(.02,.42,1),mor=(.36,.05,1),sari=(1,.52,.03),yes=(.06,1,.26),kir=(1,.03,.04),bey=(1,.9,.8))
ne={k:isikli('ne_'+k,c,9) for k,c in RN.items()};dg={k:simple('dg_'+k,c,.2) for k,c in RN.items()}
for k,m in dg.items():
    b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*RN[k],1);b.inputs['Emission Strength'].default_value=.55
gv={k:plas('gv_'+k,tuple(.02+.20*v for v in c),.32) for k,c in RN.items()}
def torna(x,y,z,pr_,M_,k=32):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('tn',[(x+r_*math.cos(a),y+r_*math.sin(a),z+h_) for r_,h_ in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],M_)
# ---------- oyun ekranları (kendi çizimimiz)
def ekran(i,tip,rr):
    G=Image.new('RGB',(150,200),(4,4,16));D=ImageDraw.Draw(G);r=random.Random(i*7+3)
    if tip=='uzay':
        for _ in range(60):x,y=r.randrange(150),r.randrange(200);D.point((x,y),(200,200,255))
        for a in range(4):
            for b in range(6):
                x,y=18+b*20+(a%2)*5,24+a*20;c=((255,70,140),(90,220,255),(255,200,60),(120,255,120))[a];D.polygon([(x,y+8),(x+5,y),(x+10,y+8),(x+7,y+6),(x+3,y+6)],fill=c);D.rectangle((x+4,y+8,x+6,y+10),fill=c)
        D.polygon([(68,186),(75,168),(82,186)],fill=(255,255,255));[D.rectangle((74,y,75,y+7),fill=(255,240,90)) for y in(150,128,112)]
    elif tip=='yol':
        for y in range(80):
            t=y/80;D.line((0,y,150,y),fill=(int(60+190*t),int(20+70*t),int(110+40*t)))
        D.ellipse((48,38,102,92),fill=(255,200,70));D.rectangle((0,80,150,200),fill=(24,8,60))
        for y in range(80,200):
            t=(y-80)/120;w=4+70*t;D.line((75-w,y,75+w,y),fill=(40,40,56));D.line((75-w-3*t,y,75-w,y),fill=(255,60,170));D.line((75+w,y,75+w+3*t,y),fill=(255,60,170))
            if int(9/(t+.12))%2==0:D.line((75-2*t,y,75+2*t,y),fill=(255,255,220))
        D.rectangle((60,166,90,182),fill=(40,210,255));D.rectangle((65,158,85,167),fill=(20,110,160));D.rectangle((62,178,68,186),fill=(10,10,10));D.rectangle((82,178,88,186),fill=(10,10,10))
    elif tip=='tugla':
        for a in range(8):
            for b in range(8):
                if r.random()<.82:x,y=6+b*17.5,26+a*9;D.rectangle((x,y,x+15,y+6),fill=((255,60,60),(255,140,40),(255,220,60),(90,230,110),(60,190,255),(110,110,255),(200,90,255),(255,90,180))[a])
        D.rectangle((58,182,92,187),fill=(255,255,255));D.rectangle((84,140,88,144),fill=(255,255,255))
    else:
        D.rectangle((0,0,150,200),fill=(20,60,120));[D.ellipse((x,y,x+30,y+12),fill=(150,200,240)) for x,y in((10,40),(80,28),(100,62))]
        for x,y,w in((0,180,150),(8,140,50),(80,118,56),(20,92,44)):D.rectangle((x,y,x+w,y+7),fill=(230,120,50));D.rectangle((x,y,x+w,y+2),fill=(110,230,90))
        D.rectangle((26,124,36,139),fill=(255,60,80));D.rectangle((27,116,35,124),fill=(255,210,170));[D.ellipse((x,y,x+7,y+7),fill=(255,225,60)) for x,y in((90,106),(104,106),(118,106),(30,80),(44,80))]
    f_=ImageFont.truetype(FB,13);D.text((6,4),'SKOR %05d'%r.randrange(1000,90000),font=f_,fill=(255,255,255));G=G.resize((900,1200),0);a=np.asarray(G,np.float32);a[::6]*=.45;a[1::6]*=.75;fn='tex/at_e%d.png'%i;Image.fromarray(a.astype(np.uint8)).save(fn);return isikli('ek%d'%i,K+fn,1.7)
def tabela(i,ad,c1,c2,logolu=False):
    T=Image.new('RGB',(1400,330));q=np.linspace(0,1,1400)[None,:,None];a=(np.array(c1)*(1-q)+np.array(c2)*q)*np.linspace(.75,1.1,330)[:,None,None];T=Image.fromarray(np.clip(a,0,255).astype(np.uint8));D=ImageDraw.Draw(T);r=random.Random(i)
    for _ in range(26):x,y,s=r.randrange(1400),r.randrange(330),r.randrange(4,11);D.polygon([(x,y-2*s),(x+s*.5,y-s*.5),(x+2*s,y),(x+s*.5,y+s*.5),(x,y+2*s),(x-s*.5,y+s*.5),(x-2*s,y),(x-s*.5,y-s*.5)],fill=(255,255,255))
    if logolu:c,al=logo(SL,820,(255,255,255));T.paste(c,(700-c.width//2,165-c.height//2),al)
    else:
        f_=ImageFont.truetype(FB,150)
        for d in range(9,0,-1):D.text((700+d,165+d),ad,font=f_,fill=(30,8,60),anchor='mm')
        D.text((700,165),ad,font=f_,fill=(255,255,255),anchor='mm')
    fn='tex/at_t%d.png'%i;T.save(fn);return isikli('tb%d'%i,K+fn,2.1)
# ---------- makine
KP={}
for i_,(k_,c_) in enumerate(RN.items()):
    T=Image.new('RGB',(900,900),tuple(int(255*(.05+.16*v)) for v in c_));D=ImageDraw.Draw(T);cc=tuple(int(255*min(1,.25+.75*v)) for v in c_)
    for q_ in range(5):D.line([(-50,560+q_*62),(300,560+q_*62),(620,240+q_*62),(960,240+q_*62)],fill=cc if q_%2==0 else (250,240,230),width=26,joint='curve')
    T.save('tex/at_k%d.png'%i_);m=plas('kp_'+k_,(1,1,1),.35);nt=m.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/at_k%d.png'%i_);nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']);KP[k_]=m
def makine(w,sc_m,tb,renk,kenar,sh,foto=False):
    zs=1.05;zt=zs+sh+.10;pr=[(-.40,0),(-.40,.74),(-.66,.86),(-.66,.95),(-.33,1.02),(-.20,zt-.02),(-.40,zt+.08),(-.40,zt+.36),(-.32,zt+.42),(.36,zt+.42),(.36,0)]
    for s in(-1,1):
        x0,x1=sorted((s*w/2,s*(w/2+.028)));n=len(pr);V=[(x0,y,z) for y,z in pr]+[(x1,y,z) for y,z in pr];gen('yan',V,[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],gv[renk],None,False);xm=(x0+x1)/2;tel([(xm,y-.004,z) for y,z in pr[:9]],.0085,ne[kenar])
    yp=lambda a,b,m,t=.0:gen('p',[(-w/2,a[0],a[1]),(w/2,a[0],a[1]),(w/2,b[0],b[1]),(-w/2,b[0],b[1])],[(0,1,2,3)],m,[(0,0),(1,0),(1,1),(0,1)],False)
    yp((-.37,0),(-.37,.76),KP[renk]);yp((-.37,.76),(-.64,.86),sy);yp((-.64,.86),(-.64,.95),sy);yp((-.64,.95),(-.31,1.02),gv[renk]);yp((-.31,1.02),(-.18,zt-.02),sy);yp((-.18,zt-.02),(-.385,zt+.08),sy);yp((-.385,zt+.09),(-.385,zt+.35),tb);yp((-.32,zt+.41),(.36,zt+.41),sy)
    e=Vector((0,.13,sh+.10+.0)).normalized();n_=Vector((0,-e.z,e.y));o=Vector((0,-.31,1.02))+e*.075+n_*.006;sw=w-.10
    if foto:sw=sh/foto
    q=[tuple(o+e*sh+Vector((-sw/2,0,0))),tuple(o+e*sh+Vector((sw/2,0,0))),tuple(o+Vector((sw/2,0,0))),tuple(o+Vector((-sw/2,0,0)))];yuzey(q[3],q[2],q[1],q[0],sc_m,1,1)
    # kumanda
    T=Matrix.Translation((0,-.475,.988))@Matrix.Rotation(math.atan2(.07,.33),4,'X');rk=list(RN)[:6]
    for s in((-1,1) if w>.8 else (-1,)):
        jx=s*w*.36 if w>.8 else -w*.28
        kaydet(T,lambda:(torna(jx,-.02,0,[(.045,0),(.045,.006),(.012,.012),(.010,.012)],sy),tel([(jx,-.02,.0),(jx+.008,-.02,.082)],.0065,kr),torna(jx+.008,-.02,.076,[(.022*math.sin(a),.022-.022*math.cos(a)) for a in np.linspace(.01,3.13,14)],dg['kir' if s<0 else 'mavi'])))
        for a in range(2):
            for b in range(3):
                bx=(jx-s*(.095+b*.058)) if w>.8 else (-.02+b*.075);kaydet(T,lambda:(torna(bx,-.055+a*.062+.008*b,0,[(.024,0),(.024,.006),(.018,.008)],sy),torna(bx,-.055+a*.062+.008*b,.0,[(.0175,0),(.0175,.015),(.014,.018),(0,.017)],dg[rk[(a*3+b)%6]])))
    for s in(-1,1):kaydet(T,lambda:(torna(s*.028,.105,0,[(.014,0),(.014,.010),(0,.011)],dg['bey'])))
    # jeton kapağı
    kutu(-.16,.16,-.385,-.37,.16,.62,sy,.006)
    for s in(-1,1):kutu(*sorted((s*.02,s*.13)),-.392,-.384,.42,.57,kr,.004);kutu(*sorted((s*.045,s*.105)),-.396,-.390,.455,.535,ne['kir' if foto else kenar],.003);kutu(*sorted((s*.03,s*.12)),-.392,-.384,.22,.33,simple('jd',(.05,.05,.055),.4,1),.004)
    kutu(-w/2-.02,w/2+.02,-.36,.34,-.01,.05,sy,0)
    for s in(-1,1):
        for k in range(5):tel([(s*(w*.30)+(k-2)*.028,-.29,zt+.035-.0),(s*(w*.30)+(k-2)*.028,-.36,zt+.069)],.005,gv[renk])
    return q
f=urun(SL,0);f.save('tex/at_af.png');RT=f.height/f.width;SH=1.24
M0=Matrix.Translation((0,0,0));KS=[]
kaydet(M0,lambda:KS.extend(makine(SH/RT+.13,isikli('af',K+'tex/at_af.png',.8),tabela(0,'',(225,20,90),(90,20,220),True),'kir','pembe',SH,RT)))
L=[(-1.02,'yol','ROTA',(255,120,30),(230,20,120),'mavi','sari'),(-1.84,'uzay','YILDIZ',(20,60,200),(20,190,220),'mor','mavi'),(-2.66,'tugla','BLOK',(30,160,90),(230,200,40),'yes','yes'),(1.02,'zipla','ZIPLA',(30,150,230),(60,220,140),'sari','yes'),(1.84,'tugla','BLOK',(230,60,30),(250,190,40),'pembe','sari'),(2.66,'uzay','YILDIZ',(60,20,160),(200,40,200),'mavi','pembe')]
for i,(x,tp,ad,c1,c2,rk,kn) in enumerate(L):kaydet(Matrix.Translation((x,.06,0)),lambda:makine(.70,ekran(i+1,tp,0),tabela(i+1,ad,c1,c2),rk,kn,.82))
# ---------- halı
if not os.path.exists('tex/at_hali.png'):
    N=3600;T=Image.new('RGB',(N,N),(10,7,30));D=ImageDraw.Draw(T);r=random.Random(5);C=[(255,40,150),(30,190,255),(255,190,30),(90,255,130),(160,70,255),(255,90,50)];say=0;koy=[]
    while say<150:
        x,y=r.randrange(N),r.randrange(N);s=r.uniform(45,120)
        if any((x-a)**2+(y-b)**2<(s+q)**2*1.15 for a,b,q in koy):continue
        koy.append((x,y,s));say+=1;c=r.choice(C);a=r.uniform(0,6.28);t=r.choice('ucszhg')
        rot=lambda u,v:(x+s*(u*math.cos(a)-v*math.sin(a)),y+s*(u*math.sin(a)+v*math.cos(a)))
        if t=='u':D.polygon([rot(0,-1),rot(.87,.5),rot(-.87,.5)],outline=c,width=14)
        elif t=='c':D.ellipse((x-s*.7,y-s*.7,x+s*.7,y+s*.7),outline=c,width=14);D.ellipse((x-s*.25,y-s*.25,x+s*.25,y+s*.25),fill=r.choice(C))
        elif t=='s':D.polygon([rot((1 if k%2==0 else .42)*math.cos(k*.6283),(1 if k%2==0 else .42)*math.sin(k*.6283)) for k in range(10)],fill=c)
        elif t=='z':D.line([rot(-1+k*.33,(.35 if k%2 else -.35)) for k in range(7)],fill=c,width=17,joint='curve')
        elif t=='h':D.line([rot(-1+k*.05,.4*math.sin(k*.05*6.3)) for k in range(41)],fill=c,width=17,joint='curve')
        else:D.polygon([rot(-.15,-1),rot(.45,-1),rot(.12,-.2),rot(.55,-.2),rot(-.35,1),rot(-.02,.1),rot(-.45,.1)],fill=c)
    for _ in range(700):x,y,s=r.randrange(N),r.randrange(N),r.uniform(3,9);D.ellipse((x-s,y-s,x+s,y+s),fill=r.choice(C))
    a=np.asarray(T,np.float32);nz=np.random.default_rng(2).random((N,N,1))*.5+.62;Image.fromarray(np.clip(a*nz,0,255).astype(np.uint8)).save('tex/at_hali.png')
m,nt,b=mat('hali');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/at_hali.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.13;b.inputs['Roughness'].default_value=1;b.inputs['Sheen Weight'].default_value=.3
for i in(-1,0):
    for j in(-1,0):yuzey((i*4.2,j*4.2+.6,0),(i*4.2+4.2,j*4.2+.6,0),(i*4.2+4.2,j*4.2+4.8,0),(i*4.2,j*4.2+4.8,0),m,1,1)
# ---------- duvar + neonlar
dv=kaplama('dv','painted_brick',2.2,(.2,.1),.25,.62,1.,.55);yuzey((-6,.62,0),(6,.62,0),(6,.62,5),(-6,.62,5),dv,12,5)
def neon(P,r,k,cyc=False,dx=0,dz=0,s=1.):tel([(dx+s*x,.55,dz+s*z) for x,z in P],r,ne[k],cyc)
Y1=[(.10,1.),(-.42,-.05),(-.02,-.05),(-.16,-1.),(.42,.16),(.02,.16)];neon(Y1,.014,'sari',True,-1.18,2.83,.36)
st=[((1 if k%2==0 else .44)*math.sin(k*.6283),(1 if k%2==0 else .44)*math.cos(k*.6283)) for k in range(10)];neon(st,.014,'mavi',True,-1.95,2.78,.30);neon(st,.010,'mor',True,-1.95,2.78,.17)
kp=[(0,-1),(.2,-1),(.2,-.8),(.4,-.8),(.4,-.6),(.6,-.6),(.6,-.4),(.8,-.4),(.8,-.2),(1,-.2),(1,.4),(.8,.4),(.8,.6),(.3,.6),(.3,.4),(-.1,.4),(-.1,.6),(-.6,.6),(-.6,.4),(-.8,.4),(-.8,-.2),(-.6,-.2),(-.6,-.4),(-.4,-.4),(-.4,-.6),(-.2,-.6),(-.2,-.8),(0,-.8)];neon(kp,.014,'pembe',True,1.98,2.80,.28)
kol=[tuple(p[:2]) for p in egri([(-1,.05,0),(-.72,.55,0),(-.35,.46,0),(.35,.46,0),(.72,.55,0),(1,.05,0),(1.08,-.55,0),(.80,-.62,0),(.45,-.15,0),(-.45,-.15,0),(-.80,-.62,0),(-1.08,-.55,0),(-1,.05,0)],8)];neon(kol,.014,'yes',False,1.16,2.86,.33)
for a in(((-.62,.18),(-.30,.18)),((-.46,.02),(-.46,.34))):neon(a,.010,'mavi',False,1.16,2.86,.33)
for x,z,k in((.50,.30,'sari'),(.66,.16,'kir'),(.34,.16,'mavi')):neon([(x+.055*math.cos(a),z+.055*math.sin(a)) for a in np.linspace(0,6.28,16,endpoint=False)],.009,k,True,1.16,2.86,.33)
for z,k in((3.42,'pembe'),(3.50,'mavi')):tel([(-6,.56,z),(6,.56,z)],.013,ne[k])
# ---------- tabure, bilet, jeton, bardak
def tabure(x,y,k):torna(x,y,0,[(.19,0),(.19,.015),(.03,.035),(.025,.60),(.06,.62)],kr,48);torna(x,y,.62,[(0,0),(.17,0),(.185,.02),(.185,.06),(.165,.085),(0,.09)],dg_[k],48);torna(x,y,.645,[(.187,0),(.191,.008),(.187,.016)],kr,48)
dg_={'mavi':plas('tbm',(.02,.16,.42),.25),'pembe':plas('tbp',(.45,.02,.16),.25)};tabure(-.98,-1.05,'mavi');tabure(1.02,-.92,'pembe')
bl=simple('bl',(.85,.42,.10),.8);bl2=simple('bl2',(.45,.16,.05),.8);P=egri([(.11,-.392,.30),(.12,-.47,.18),(.13,-.60,.012),(.20,-.85,.010),(.12,-1.08,.035),(.26,-1.25,.012),(.44,-1.18,.03),(.42,-1.45,.010)],14);V=[];n=len(P)
for i,p in enumerate(P):q=Vector(P[min(i+1,n-1)])-Vector(P[max(i-1,0)]);s=Vector((0,0,1)).cross(q);s=s.normalized()*.030 if i>18 else Vector((.030,0,0));V+=[Vector(p)-s,Vector(p)+s]
o=gen('blt',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],bl);o.data.materials.append(bl2);o.data.polygons.foreach_set('material_index',[1 if i%7==0 else 0 for i in range(n-1)])
jt=simple('jt',(.85,.55,.16),.25,1)
for _ in range(9):x,y=R.uniform(-.55,.05),R.uniform(-1.35,-.75);torna(x,y,.002,[(0,0),(.022,0),(.024,.002),(.022,.005),(.018,.004),(0,.004)],jt)
# ---------- ışık
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;bg=w_.node_tree.nodes['Background'];bg.inputs[0].default_value=(.10,.05,.22,1);bg.inputs[1].default_value=.16
for a in(alan((-2.8,-2.4,2.9),(-.6,0,1.),1.2,1.2,44,(1,.10,.55)),alan((3.0,-2.3,2.8),(.6,0,1.),1.2,1.2,46,(.10,.42,1)),alan((.4,-4.2,1.5),(0,-.4,.4),1.6,1.,44,(.85,.70,1))):a.visible_glossy=False
cek((.78,-4.05,1.34),(.05,0,1.49),43,float(os.environ.get('EX','.25')),5,4.1)
D=oku();D,_=yapistir(D,KS,f,OUT);yaz(D)
