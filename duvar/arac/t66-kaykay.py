from masa import *
import cv2
from mathutils import Matrix
random.seed(466);R=random.Random(66);rng=np.random.default_rng(65)
duvar(os.environ.get('DV','concrete_floor_worn_001'),1.1,(.62,.35),float(os.environ.get('SA','.5')),float(os.environ.get('BR','.95')),.4,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k66',.001,.197,PW,PH,-.8,.0010,(.0,.006,.0,.0),.0005)
t63=open('t63-golge.py').read();i=t63.index('def gen(');exec(t63[i:t63.index('bas=set',i)])
def torna(P,m,sg=56):
    # keskin kenarlı torna: her halka çift yazılır
    V=[];F=[];n=0
    for (x0,r0),(x1,r1) in zip(P[:-1],P[1:]):
        if abs(x0-x1)+abs(r0-r1)<1e-7:continue
        for x,r in((x0,r0),(x1,r1)):V+=[(x,r*math.cos(t),r*math.sin(t)) for t in np.arange(sg)*2*math.pi/sg]
        F+=[(n+k,n+(k+1)%sg,n+sg+(k+1)%sg,n+sg+k) for k in range(sg)];n+=2*sg
    return gen('torna',V,F,m)
def ag(ad,m,Zu,GX,mats,dz=.0036):
    """maske içi yüzey + alt yüzey + kırık yanakları"""
    ny,nx=m.shape;GY=GX*ny/nx;I=np.full((ny+1,nx+1),-1,'i8')
    vm=np.zeros((ny+1,nx+1),bool);vm[:-1,:-1]|=m;vm[1:,:-1]|=m;vm[:-1,1:]|=m;vm[1:,1:]|=m
    I[vm]=np.arange(vm.sum());gy,gx=np.nonzero(vm);vx=(gx/nx-.5)*GX;vy=(.5-gy/ny)*GY;zz=Zu[np.clip(gy,0,ny-1),np.clip(gx,0,nx-1)]
    qy,qx=np.nonzero(m);U=np.c_[I[qy,qx],I[qy+1,qx],I[qy+1,qx+1],I[qy,qx+1]];nv=len(vx);A=U[:,::-1]+nv
    pad=np.pad(m,1);W=[]
    for dy,dx,a,b in((-1,0,(0,1),(0,0)),(1,0,(1,0),(1,1)),(0,-1,(0,0),(1,0)),(0,1,(1,1),(0,1))):
        k=m&~pad[1+dy:ny+1+dy,1+dx:nx+1+dx];ky,kx=np.nonzero(k);p,q=I[ky+a[0],kx+a[1]],I[ky+b[0],kx+b[1]];W.append(np.c_[p,p+nv,q+nv,q][:, ::-1])
    W=np.concatenate(W);V=np.r_[np.c_[vx,vy,zz],np.c_[vx,vy,zz-dz]].astype('f4')
    # kenarı yumuşat (basamakları sil)
    be=np.zeros(nv,bool);be[np.unique(W[W<nv])]=True;ed=W[:,[0,3]];
    for _ in range(6):
        S=np.zeros((nv,2));c=np.zeros(nv)
        e0,e1=W[:,0]%nv,W[:,3]%nv
        np.add.at(S,e0,V[e1,:2]);np.add.at(S,e1,V[e0,:2]);np.add.at(c,e0,1);np.add.at(c,e1,1);k=c>0;V[:nv][k,:2]=.5*V[:nv][k,:2]+.5*(S[k]/c[k][:,None]);V[nv:,:2]=V[:nv,:2]
    F=np.concatenate([U,A,W]).astype('i4');me=bpy.data.meshes.new(ad);me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4'));me.polygons.foreach_set('loop_total',np.full(len(F),4,'i4'))
    for mm in mats:me.materials.append(mm)
    # yanakta dış kenar sırlı, kırık kenar killi
    c=V[W].mean(1);dis=np.zeros(len(W),bool);mi=np.r_[np.zeros(len(U)),np.full(len(A),1),np.where(dis,0,1)].astype('i4');me.polygons.foreach_set('material_index',mi);me.polygons.foreach_set('use_smooth',np.r_[np.ones(len(U)),np.ones(len(A)),np.ones(len(W))].astype(bool));me.update(calc_edges=True)
    uv=me.uv_layers.new(name='UVMap');vi=F.ravel();uv.data.foreach_set('uv',np.c_[V[vi,0]/GX+.5,V[vi,1]/GY+.5].astype('f4').ravel());u2=np.c_[V[vi,0]/GX+.5,V[vi,1]/GY+.5].astype('f4');s_=len(U)*4+len(A)*4;u2[s_:,1]=(vi[s_:]<nv).astype('f4');uv.data.foreach_set('uv',u2.ravel());o=bpy.data.objects.new(ad,me);sc.collection.objects.link(o);return o
def km(j):
    m,nt,b=mat('boya%d'%j);u_=nt.nodes.new('ShaderNodeUVMap')
    def tx(nm,cs):
        t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{os.getcwd()}/tex/{nm}.png');t.image.colorspace_settings.name=cs;t.interpolation='Cubic';nt.links.new(u_.outputs[0],t.inputs[0]);return t.outputs[0]
    nt.links.new(tx(f'k66c{j}','sRGB'),b.inputs['Base Color']);nt.links.new(tx(f'k66r{j}','Non-Color'),b.inputs['Roughness']);b.inputs['Coat Weight'].default_value=.35;b.inputs['Coat Roughness'].default_value=.12;bumps(nt,b,[(noisen(nt,300,4,.1,1),.10,.0004)]);return m
kat,nt,b=mat('kat');u_=nt.nodes.new('ShaderNodeUVMap');sx=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(u_.outputs[0],sx.inputs[0]);rp=nt.nodes.new('ShaderNodeValToRGB');rp.color_ramp.interpolation='CONSTANT';el=rp.color_ramp.elements
kr=[(.50,.30,.15),(.32,.17,.075),(.52,.32,.16),(.30,.020,.022),(.50,.31,.16),(.31,.16,.07),(.53,.34,.18)]
el[0].position=0;el[0].color=(*kr[0],1);el[1].position=1/7;el[1].color=(*kr[1],1)
for i in range(2,7):q=el.new(i/7);q.color=(*kr[i],1)
nt.links.new(sx.outputs[1],rp.inputs[0]);nt.links.new(rp.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6
Q=np.load('tex/k66.npz');Sm=Q['sil'];ny,nx=Sm.shape;GX,GY=.062,.235;xx,yy=np.meshgrid((np.arange(nx)+.5)/nx*GX-GX/2,GY/2-(np.arange(ny)+.5)/ny*GY)
ay=np.abs(yy);kk=np.clip((ay-.078)/.036,0,1);Z0=.0150-.0098*(kk**1.5)-.0021*(np.abs(xx)/.031)**2*(1-kk*.6)-.0006*np.clip((.6-Q['kn'])/.6,0,1)**2-.0009*Q['hol']
for j,(x,y,r_) in enumerate(((-.186,-.108,1.2),(-.113,-.114,-1.),(-.039,-.106,.9))):
    bas=set(sc.objects);A=cv2.resize(np.load('tex/k66a%d.npy'%j),(nx,ny),interpolation=cv2.INTER_AREA);ag('tahta%d'%j,Sm,Z0+.00007*A,GX,[km(j),kat]);bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],x,y,.0008,r_)
# --- truck: taban + hanger + burç + mil + iki teker
al_,nt,b=mat('dokum');b.inputs['Base Color'].default_value=(.60,.60,.61,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=.34;bumps(nt,b,[(noisen(nt,1500,3),.25,.0002),(noisen(nt,150,3),.1,.0006)])
ce=simple('celik',(.62,.62,.64),.2,1);sy_=simple('siyahv',(.012,.012,.013),.32,.6);bur=simple('burc',(.36,.004,.008),.35,0,Coat_Weight=.3);tek=simple('teker',(.74,.72,.66),.38,0,Subsurface_Weight=.15,Coat_Weight=.15);bas_=simple('yazi',(.36,.004,.008),.35);cek=simple('cekir',(.045,.040,.055),.35)
def halka(V,F,m):return gen('h',V,F,m)
def donel(P,m,sg=80):
    # x ekseni etrafında, kapalı kesit
    P=list(P)+[P[0]];return torna(P,m,sg)
def tekerlek():
    r=.0079;w=.0052;c=.0016;ark=[(w-c+c*math.sin(a),r-c+c*math.cos(a)) for a in np.linspace(0,1.45,9)]
    P=[(-u,v) for u,v in ark[::-1]]+ark+[(w-.0002,.0052),(w-.0014,.0044),(w-.0014,.0030),(-w+.0014,.0030),(-w+.0014,.0044),(-w+.0002,.0052)]
    A=[torna(P+[P[0]],tek,96)]
    for s in(-1,1):A+=[torna([(s*(w-.0013),.0044),(s*(w-.0011),.0043),(s*(w-.0011),.0036)],ce,64),torna([(s*(w-.0011),.0036),(s*(w-.0014),.0035),(s*(w-.0014),.0022)],sy_,64),torna([(s*(w-.0012),.0022),(s*(w-.0010),.0021),(s*(w-.0010),.0013)],ce,64),torna([(s*(w+.00005),.0068),(s*(w+.00005),.0060)],bas_,80)]
    for o in A:
        for p in o.data.polygons:p.use_smooth=len(o.data.polygons)>900
    return A
def kutu(x0,x1,y0,y1,z0,z1,m,bv=.0008,n=(0,0)):
    o=obj('k',[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0+n[0],y0+n[1],z1),(x1-n[0],y0+n[1],z1),(x1-n[0],y1-n[1],z1),(x0+n[0],y1-n[1],z1)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m);q=o.modifiers.new('b','BEVEL');q.width=bv;q.segments=4;return o
def truck(x,y,rot):
    G=[]
    G.append(kutu(-.0085,.0085,-.0125,.0115,0,.0026,al_,.0009))
    for ax in(-1,1):
        for by in(-.0092,.0082):lathe([(.0001,.0036),(.0010,.0036),(.0016,.0034),(.0018,.0027),(.0018,.0024)],ax*.0062,by,0,ce,32) if False else G.append(None)
    # hanger gövdesi: enine değişen kesit
    V=[];n=60;s=40;X=np.linspace(-.0205,.0205,n);
    for u in X:
        f=1-min(1,abs(u)/.0205);h=.0030+.0042*f**1.3;d=.0030+.0050*f**1.5;cy=-.0012*f
        for t in np.arange(s)*2*math.pi/s:V.append((u,cy+d*math.cos(t),.0118-.0025*f+h*math.sin(t)*(1 if math.sin(t)>0 else 1.1)))
    I=np.arange(n*s).reshape(n,s);J=np.roll(I,-1,1);G.append(gen('hanger',V,np.stack([I[:-1],J[:-1],J[1:],I[1:]],-1).reshape(-1,4),al_))
    ax=torna([(-.0350,0),(-.0350,.0009),(-.0347,.0011),(.0347,.0011),(.0350,.0009),(.0350,0)],ce,32);G.append(ax);bpy.context.view_layer.update();ax.location=(0,0,.0118)
    for s_ in(-1,1):
        T=tekerlek();nu=torna([(.0062,.0010),(.0062,.0024),(.0066,.0026),(.0086,.0026),(.0090,.0024),(.0090,.0010)],sy_,6);sp=torna([(-.0060,.0012),(-.0060,.0022),(-.0053,.0022)],ce,40)
        for o in T:o.location=(s_*.0268,0,.0118)
        for o in(nu,sp):o.location=(s_*.0268,0,.0118);o.scale=(s_,1,1)
        for p in nu.data.polygons:p.use_smooth=False
        G+=T+[nu,sp]
    # kingpin eğik: burçlar üstte
    K=[torna([(.0000,.0010),(.0000,.0046),(.0006,.0052),(.0030,.0050),(.0036,.0042),(.0036,.0010)],bur,64),torna([(.0036,.0010),(.0036,.0046),(.0043,.0046),(.0043,.0010)],ce,64),torna([(.0043,.0008),(.0043,.0029),(.0048,.0031),(.0068,.0031),(.0072,.0028),(.0072,.0008)],sy_,6),torna([(.0070,.0013),(.0088,.0013),(.0090,.0010),(.0090,0)],ce,32)]
    for p in K[2].data.polygons:p.use_smooth=False
    for o in K:o.rotation_euler=(0,-math.pi/2+.0,0);o.location=(0,-.0030,.0140);o.rotation_euler=(math.radians(18),-math.pi/2,0)
    G+=K;bpy.context.view_layer.update();yerles([o for o in G if o is not None],x,y,.0008,rot)
truck(.075,.024,5);truck(.172,.030,-9)
# tek duran tekerlekler: yatık
def yatik(x,y,rot):
    T=tekerlek()
    for o in T:o.rotation_euler=(0,-math.pi/2,0)
    bpy.context.view_layer.update();yerles(T,x,y,.0058,rot)
# --- vida/somun, T anahtar, boya kalemleri
for i in range(9):
    x,y=.066+R.gauss(0,.017),-.052+R.gauss(0,.010);A=[torna([(0,.0004),(.0002,.0010),(.0003,.0021),(.0015,.0011)]+[(.0015+.0003*k+d,.0010 if d==0 else .0008) for k in range(30) for d in(0,.00015)]+[(.0106,0)],ce if i%3 else sy_,28)];yerles(A,x,y,.0026,R.uniform(0,360))
for i in range(8):
    x,y=.115+R.gauss(0,.014),-.056+R.gauss(0,.009);A=[torna([(0,.0009),(0,.0019),(.0003,.0021),(.0016,.0021),(.0019,.0019),(.0019,.0009)],sy_ if i%3 else ce,6)]
    for p in A[0].data.polygons:p.use_smooth=False
    A[0].rotation_euler=(0,-math.pi/2,0);bpy.context.view_layer.update();yerles(A,x,y,.0009,R.uniform(0,360))
bas=set(sc.objects);torna([(-.026,0),(-.026,.0036),(-.0255,.0040),(-.017,.0040),(-.0165,.0034),(-.0150,.0028),(.0150,.0028),(.0165,.0034),(.017,.0040),(.0255,.0040),(.026,.0036),(.026,0)],ce,48);o=torna([(0,.0028),(.022,.0028),(.0225,.0038),(.034,.0038),(.0345,.0034),(.0345,.0024),(.030,.0024)],ce,48);o.rotation_euler=(0,0,-math.pi/2);kv=torna([(-.0145,.0029),(-.0143,.0033),(.0143,.0033),(.0145,.0029)],simple('kav',(.36,.004,.008),.5),48);bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],.188,-.052,.0046,24)
yatik(.063,-.092,20);yatik(.086,-.102,70)
def kalem(x,y,rot,c,kap):
    g=simple('kg',(.80,.79,.76),.34,0,Coat_Weight=.4);k=simple('kk',c,.3,0,Coat_Weight=.4);A=[torna([(0,0),(0,.0050),(.0006,.0056),(.064,.0056)],g,64),torna([(.004,.00568),(.0042,.0058),(.0122,.0058),(.0124,.00568)],k,64),torna([(.040,.00568),(.0401,.0058),(.0588,.0058),(.0590,.00568)],k,64)]
    if kap:A.append(torna([(.0640,.0056),(.0641,.0060),(.0880,.0056),(.0888,.0050),(.0888,0)],k,64));A.append(kutu(.068,.0855,-.0012,.0012,.0052,.0075,k,.0005))
    else:A+=[torna([(.0640,.0056),(.0640,.0046),(.0700,.0044),(.0745,.0030),(.0745,.0020)],g,64),torna([(.0745,.0020),(.0790,.0018),(.0802,.0010),(.0805,0)],k,40)]
    yerles(A,x,y,.0064,rot)
kalem(.052,-.135,-3,(.80,.79,.76),False);kalem(.058,-.163,4,(.36,.004,.008),True);kalem(.054,-.186,-1,(.040,.024,.066),True);kalem(.060,-.212,3,(.048,.055,.066),True)
def kapak(x,y,rot,c):
    k=simple('kk',c,.3,0,Coat_Weight=.4);yerles([torna([(0,.0050),(.0,.0060),(.0240,.0056),(.0248,.0050),(.0248,0)],k,64),kutu(.004,.0215,-.0012,.0012,.0052,.0075,k,.0005)],x,y,.0064,rot)
kapak(.170,-.118,-28,(.80,.79,.76));yatik(.180,-.176,0);yatik(.196,-.196,40)
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k66f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.06')),f=10)
