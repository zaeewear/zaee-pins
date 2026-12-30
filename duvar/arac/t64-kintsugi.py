from masa import *
import cv2
random.seed(464);R=random.Random(64);rng=np.random.default_rng(64)
duvar(os.environ.get('DV','oak_veneer_01'),1.2,(.3,.1),float(os.environ.get('SA','.5')),float(os.environ.get('BR','1.')),.4,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k64',-.001,.197,PW,PH,.9,.0010,(.0,.0,.006,.0),.0005)
t63=open('t63-golge.py').read();i=t63.index('def gen(');exec(t63[i:t63.index('bas=set',i)])
Q=np.load('tex/k64.npz');n=1500;MR=.126;R_=.122;X,Y=np.meshgrid((np.arange(n)+.5)/n*2*MR-MR,MR-(np.arange(n)+.5)/n*2*MR);r=np.hypot(X,Y)/R_
# --- tabak profili
prf=lambda q:np.interp(q,[0,.60,.68,.74,.82,.90,.965,.985,.996,1.004],[.0062,.0060,.0064,.0080,.0118,.0160,.0196,.0201,.0196,.0180])
q1=np.linspace(0,1.01,2000);p1=cv2.GaussianBlur(prf(q1)[None].astype('f4'),(0,0),18)[0];p1=np.where(q1>.97,prf(q1),p1)
Zu=np.interp(r,q1,p1)+.00042*Q['kub']+.00012*np.sin(X*61+1)*np.cos(Y*47)+.00010*np.sin(np.arctan2(Y,X)*3)*r
yas=cv2.GaussianBlur
def ag(ad,mk,dz,mats):
    """maske içi yüzey + alt yüzey + kırık yanakları"""
    I=np.full((n+1,n+1),-1,'i8');m=mk
    vm=np.zeros((n+1,n+1),bool);vm[:-1,:-1]|=m;vm[1:,:-1]|=m;vm[:-1,1:]|=m;vm[1:,1:]|=m
    I[vm]=np.arange(vm.sum());gy,gx=np.nonzero(vm);vx=gx/n*2*MR-MR;vy=MR-gy/n*2*MR;zz=Zu[np.clip(gy,0,n-1),np.clip(gx,0,n-1)]
    qy,qx=np.nonzero(m);U=np.c_[I[qy,qx],I[qy+1,qx],I[qy+1,qx+1],I[qy,qx+1]];nv=len(vx);A=U[:,::-1]+nv
    pad=np.pad(m,1);W=[]
    for dy,dx,a,b in((-1,0,(0,1),(0,0)),(1,0,(1,0),(1,1)),(0,-1,(0,0),(1,0)),(0,1,(1,1),(0,1))):
        k=m&~pad[1+dy:n+1+dy,1+dx:n+1+dx];ky,kx=np.nonzero(k);p,q=I[ky+a[0],kx+a[1]],I[ky+b[0],kx+b[1]];W.append(np.c_[p,p+nv,q+nv,q][:, ::-1])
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
    c=V[W].mean(1);dis=np.hypot(c[:,0],c[:,1])>R_*.992;mi=np.r_[np.zeros(len(U)),np.full(len(A),1),np.where(dis,0,1)].astype('i4');me.polygons.foreach_set('material_index',mi);me.polygons.foreach_set('use_smooth',np.r_[np.ones(len(U)),np.ones(len(A)),np.where(dis,1,0)].astype(bool));me.update(calc_edges=True)
    uv=me.uv_layers.new(name='UVMap');vi=F.ravel();uv.data.foreach_set('uv',np.c_[V[vi,0]/MR/2+.5,V[vi,1]/MR/2+.5].astype('f4').ravel());o=bpy.data.objects.new(ad,me);sc.collection.objects.link(o);return o
si,nt,b=mat('sir');u_=nt.nodes.new('ShaderNodeUVMap')
def tx(nm,cs):
    t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{os.getcwd()}/tex/{nm}.png');t.image.colorspace_settings.name=cs;t.interpolation='Cubic';nt.links.new(u_.outputs[0],t.inputs[0]);return t.outputs[0]
nt.links.new(tx('k64c','sRGB'),b.inputs['Base Color']);nt.links.new(tx('k64m','Non-Color'),b.inputs['Metallic']);nt.links.new(tx('k64r','Non-Color'),b.inputs['Roughness']);bumps(nt,b,[(noisen(nt,90,3),.05,.0010),(noisen(nt,700,3),.05,.0002)])
ki,nt,b=mat('kil');v=noisen(nt,900,4);nt.links.new(mixc(nt,v,(.40,.29,.20),(.60,.46,.34)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;bumps(nt,b,[(v,.6,.0004)])
bas=set(sc.objects);ic=r<1.0;ag('tabak',ic&~Q['par'],.0044,[si,ki]);bpy.context.view_layer.update();TX,TY=-.090,-.082;yerles([o for o in sc.objects if o not in bas],TX,TY,-.0008,0)
# --- yerine konacak parça: masada, biraz dönük
bas=set(sc.objects);mx,my=Q['mer'];o=ag('parca',ic&Q['par'],.0044,[si,ki]);bpy.context.view_layer.update()
from mathutils import Matrix
o.matrix_world=Matrix.Translation((.150,-.108,-.0006+.0014))@Matrix.Rotation(math.radians(38),4,'Z')@Matrix.Rotation(math.radians(3.2),4,Vector((-my,mx,0)).normalized() if 'Vector' in globals() else __import__('mathutils').Vector((-my,mx,0)).normalized())@Matrix.Translation((-mx,-my,-.0045))
# --- gümüş tozu: siyah lake kâse
la=simple('lake',(.007,.006,.007),.08,0,Coat_Weight=.6);r0=.0215
lathe([(.0001,.0012),(r0*.55,.0012),(r0*.60,.0),(r0*.66,.0002),(r0*.68,.0020),(r0*.90,.0070),(r0,.0135),(r0*1.01,.0140),(r0*.985,.0143),(r0*.955,.0136),(r0*.86,.0078),(r0*.62,.0034),(.0001,.0028)],.103,.066,.0006,la,112)
to,nt,b=mat('toz');g1=noisen(nt,2600,2);nt.links.new(mixc(nt,g1,(.45,.44,.42),(.90,.88,.84)),b.inputs['Base Color']);b.inputs['Metallic'].default_value=.85;b.inputs['Roughness'].default_value=.42;bumps(nt,b,[(g1,.9,.0005),(noisen(nt,240,4),.5,.0012)])
m_=90;t=np.linspace(0,2*np.pi,120,endpoint=False);q=np.linspace(0,1,m_);qx,qy=q[:,None]*np.cos(t)*r0*.93,q[:,None]*np.sin(t)*r0*.93;gz=np.zeros((m_,120))
for _ in range(9):cx,cy=rng.normal(0,.006,2);gz+=rng.uniform(.0006,.0018)*np.exp(-((qx-cx)**2+(qy-cy)**2)/(2*rng.uniform(.003,.007)**2))
zz=.0096+gz*np.clip((1-q[:,None])*4,0,1)+.0016*q[:,None]**6;I=np.arange(m_*120).reshape(m_,120);J=np.roll(I,-1,1);gen('toz',np.c_[(qx+.103).ravel(),(qy+.066).ravel(),(zz+.0006).ravel()],np.stack([I[:-1],I[1:],J[1:],J[:-1]],-1).reshape(-1,4),to)
gu=simple('gumus',(.86,.84,.80),.3,1)
V=[];F=[]
for i in range(620):
    if i<330:x,y=.103+R.gauss(0,.026),.066+R.gauss(-.004,.020)
    else:
        f=R.random();x,y=.118+f*.05+R.gauss(0,.012),.040-f*.05+R.gauss(0,.010)
    if math.hypot(x-.103,y-.066)<r0*1.05 or y>.093:continue
    s=R.uniform(.00012,.00036);a=R.uniform(0,6);k=len(V);V+=[(x+s*math.cos(a+j*1.571),y+s*math.sin(a+j*1.571),.0009+R.uniform(-.00008,.00008)) for j in range(4)];F.append((k,k+1,k+2,k+3))
gen('zerre',V,F,gu)
# --- lake (urushi) küçük tabak
por=simple('porselen',(.66,.64,.59),.16,0,Coat_Weight=.6);r1=.0175;lathe([(.0001,.0012),(r1*.6,.0012),(r1*.63,.0),(r1*.70,.0002),(r1*.74,.0018),(r1*.95,.0052),(r1,.0066),(r1*.975,.0070),(r1*.93,.0060),(r1*.72,.0030),(.0001,.0026)],.157,.070,.0006,por,96)
ur=simple('urusi',(.030,.0035,.0025),.05,0,Coat_Weight=.8);t=np.linspace(0,2*np.pi,96,endpoint=False);rb=.0112*(1+.06*np.sin(3*t+1)+.04*np.sin(5*t));P=[]
for f,z in((0,.0043),(.5,.0043),(.85,.0041),(.96,.0037),(1,.0030)):P+=[(.157+f*a*math.cos(k),.070+f*a*math.sin(k),z+.0006) for a,k in zip(rb,t)]
I=np.arange(5*96).reshape(5,96);J=np.roll(I,-1,1);gen('urusi',P,np.stack([I[:-1],I[1:],J[1:],J[:-1]],-1).reshape(-1,4),ur)
# --- fırçalar: bambu saplı ince
bam,nt,b=mat('bambu');v=noisen(nt,200,5,.04,1);nt.links.new(mixc(nt,v,(.46,.29,.12),(.66,.46,.23)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.38;b.inputs['Coat Weight'].default_value=.3
kil=simple('kilf',(.16,.085,.040),.6);ks=simple('kilk',(.022,.004,.003),.25);ipk=simple('ipk',(.24,.018,.020),.6)
def firca(x,y,rot,rs,L,uc,z=.0042):
    A=[boru([(0,.0002),(.0003,rs*.9),(.002,rs)]+[(L*f+d,rs*(1.10 if d==0 else 1)) for f in(.28,.58,.86) for d in(-.0016,0,.0016)]+[(L,rs*.96),(L+.0002,rs*.5)],bam,40)]
    A.append(boru([(L-.009,rs*1.02),(L-.0088,rs*1.10),(L-.0022,rs*1.10),(L-.002,rs*1.02)],ipk,32));u=uc*4.6
    for i in range(170):
        a=R.uniform(0,6.28);q=math.sqrt(R.random());l=u*R.uniform(.86,1);A.append(strand([(L-.002,q*rs*.72*math.cos(a),q*rs*.72*math.sin(a)),(L+l*.45,q*uc*math.cos(a),q*uc*math.sin(a)),(L+l,q*uc*.10*math.cos(a),q*uc*.10*math.sin(a))],.00013,ks if i%3==0 else kil))
    yerles([a for a in A if a is not None],x,y,z,rot)
bas=set(sc.objects);firca(.232,-.006,176,.0028,.110,.0022);firca(.236,-.030,171,.0036,.106,.0034,.0048)
# --- parlatma taşı + lake spatulası
ah=simple('spat',(.52,.36,.20),.5);o=obj('spatula',[(0,-.0035,0),(.060,-.0045,0),(.078,-.0075,0),(.083,-.0060,0),(.083,.0060,0),(.078,.0075,0),(.060,.0045,0),(0,.0035,0)]+[(0,-.0035,.0026),(.060,-.0045,.0024),(.078,-.0075,.0013),(.083,-.0060,.0007),(.083,.0060,.0007),(.078,.0075,.0013),(.060,.0045,.0024),(0,.0035,.0026)],[tuple(range(8))[::-1],tuple(range(8,16))]+[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)],ah);q=o.modifiers.new('b','BEVEL');q.width=.0005;q.segments=3;yerles([o],.104,-.224,.0007,8)
# --- kırık küçük parçalar
for i in range(9):
    x,y=.150+R.gauss(.01,.035),-.190+R.gauss(0,.008);s=R.uniform(.0012,.0036);k=R.choice((3,4,5));a=R.uniform(0,6);p=[(x+s*R.uniform(.6,1.1)*math.cos(a+j*6.283/k),y+s*R.uniform(.6,1.1)*math.sin(a+j*6.283/k)) for j in range(k)];h=.0022;sr=simple('sirk',(.075,.004,.010),.12) if i==0 else sr
    o=obj('kirik',[(u,v,.0007) for u,v in p]+[(u,v,.0007+h) for u,v in p],[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(j,(j+1)%k,k+(j+1)%k,k+j) for j in range(k)],ki);o.data.materials.append(sr);o.data.polygons[1].material_index=1
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k64f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.06')),f=10)
