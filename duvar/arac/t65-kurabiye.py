from masa import *
import cv2
from mathutils import Matrix
random.seed(465);R=random.Random(65);rng=np.random.default_rng(65)
duvar(os.environ.get('DV','plastered_wall'),1.3,(.4,.2),float(os.environ.get('SA','.5')),float(os.environ.get('BR','.95')),.4,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k65',.001,.197,PW,PH,-.8,.0010,(.0,.006,.0,.0),.0005)
t63=open('t63-golge.py').read();i=t63.index('def gen(');exec(t63[i:t63.index('bas=set',i)])
def ag(ad,m,Zu,GX,mats):
    """maske içi yüzey + alt yüzey + kırık yanakları"""
    ny,nx=m.shape;GY=GX*ny/nx;I=np.full((ny+1,nx+1),-1,'i8')
    vm=np.zeros((ny+1,nx+1),bool);vm[:-1,:-1]|=m;vm[1:,:-1]|=m;vm[:-1,1:]|=m;vm[1:,1:]|=m
    I[vm]=np.arange(vm.sum());gy,gx=np.nonzero(vm);vx=(gx/nx-.5)*GX;vy=(.5-gy/ny)*GY;zz=Zu[np.clip(gy,0,ny-1),np.clip(gx,0,nx-1)]
    qy,qx=np.nonzero(m);U=np.c_[I[qy,qx],I[qy+1,qx],I[qy+1,qx+1],I[qy,qx+1]];nv=len(vx);A=U[:,::-1]+nv
    pad=np.pad(m,1);W=[]
    for dy,dx,a,b in((-1,0,(0,1),(0,0)),(1,0,(1,0),(1,1)),(0,-1,(0,0),(1,0)),(0,1,(1,1),(0,1))):
        k=m&~pad[1+dy:ny+1+dy,1+dx:nx+1+dx];ky,kx=np.nonzero(k);p,q=I[ky+a[0],kx+a[1]],I[ky+b[0],kx+b[1]];W.append(np.c_[p,p+nv,q+nv,q][:, ::-1])
    W=np.concatenate(W);V=np.r_[np.c_[vx,vy,zz],np.c_[vx,vy,zz*0]].astype('f4')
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
    uv=me.uv_layers.new(name='UVMap');vi=F.ravel();uv.data.foreach_set('uv',np.c_[V[vi,0]/GX+.5,V[vi,1]/GY+.5].astype('f4').ravel());o=bpy.data.objects.new(ad,me);sc.collection.objects.link(o);return o

# --- tel ızgara
tl=simple('tel',(.70,.70,.72),.22,1);IX,IY,cx,cy=.131,.131,-.080,-.0765;bas=set(sc.objects);c_=.012
ko=[(IX,IY-c_),(IX,-IY+c_)]+[(IX-c_+c_*math.cos(a),-IY+c_+c_*math.sin(a)) for a in np.linspace(0,-1.57,7)]+[(-IX+c_,-IY)]+[(-IX+c_+c_*math.cos(a),-IY+c_+c_*math.sin(a)) for a in np.linspace(-1.57,-3.14,7)]+[(-IX,IY-c_)]+[(-IX+c_+c_*math.cos(a),IY-c_+c_*math.sin(a)) for a in np.linspace(3.14,1.57,7)]+[(IX-c_,IY)]+[(IX-c_+c_*math.cos(a),IY-c_+c_*math.sin(a)) for a in np.linspace(1.57,0,7)]
for a,b_ in zip(ko,ko[1:]+ko[:1]):math.dist(a,b_)>1e-5 and strand([(a[0],a[1],.0095),((a[0]+b_[0])/2,(a[1]+b_[1])/2,.0095),(b_[0],b_[1],.0095)],.0019,tl)
for x in np.linspace(-IX,IX,23)[1:-1]:strand([(x,-IY,.0112),(x,0,.0112),(x,IY,.0112)],.00085,tl)
for y in(-.066,0,.066):strand([(-IX,y,.0097),(0,y,.0097),(IX,y,.0097)],.0012,tl)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],cx,cy,.0006,.8)
# --- kurabiyeler
def km(j):
    m,nt,b=mat('kur%d'%j);u_=nt.nodes.new('ShaderNodeUVMap')
    def tx(nm,cs):
        t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{os.getcwd()}/tex/{nm}.png');t.image.colorspace_settings.name=cs;t.interpolation='Cubic';nt.links.new(u_.outputs[0],t.inputs[0]);return t.outputs[0]
    nt.links.new(tx(f'k65c{j}','sRGB'),b.inputs['Base Color']);nt.links.new(tx(f'k65r{j}','Non-Color'),b.inputs['Roughness']);b.inputs['Subsurface Weight'].default_value=.08;b.inputs['Subsurface Radius'].default_value=(.002,.0012,.0010);bumps(nt,b,[(noisen(nt,1100,4),.12,.0003)]);return m
ku,nt,b=mat('kakao');v=noisen(nt,520,5);nt.links.new(mixc(nt,v,(.020,.009,.005),(.055,.026,.016)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;bumps(nt,b,[(v,.8,.0006)])
Sm=np.load('tex/k65s.npy');GX=.118
for j,(x,y,r_) in enumerate(((-.143,-.013,1.6),(-.018,-.015,-1.8),(-.142,-.139,-1.2),(-.019,-.140,2.4))):
    bas=set(sc.objects);ag('kurabiye%d'%j,Sm,np.load(f'tex/k65h{j}.npy')*1e-3,GX,[km(j),ku]);bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],x,y,.0127,r_)
# --- krema torbaları
lin=lambda c:tuple((v/255)**2.2 for v in c);RK=[lin(c) for c in((240,168,204),(90,98,62),(76,16,60),(112,12,42))]
KM=[simple('krema%d'%i,c,.22,0,Coat_Weight=.25,Subsurface_Weight=.08) for i,c in enumerate(RK)]
def torba(x,y,rot,k,L=.066):
    m,nt,b=mat('torba%d'%k);b.inputs['Base Color'].default_value=(*RK[k],1);b.inputs['Roughness'].default_value=.38;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.12;w1=noisen(nt,70,3,.25,1);w2=noisen(nt,190,3,.15,1);bumps(nt,b,[(w1,.45,.0030),(w2,.3,.0012)])
    pl,nt,b=mat('naylon%d'%k);b.inputs['Base Color'].default_value=(.80,.81,.82,1);b.inputs['Roughness'].default_value=.22;b.inputs['Alpha'].default_value=.42;b.inputs['Coat Weight'].default_value=1;bumps(nt,b,[(noisen(nt,120,3,.12,1),.7,.0030)])
    A=[boru([(-.0004,.0008),(0,.0011),(.017,.0042),(.0172,.0050),(.0190,.0050)],tl,48)]
    n,s=150,72;V=[];q=np.linspace(0,1,n)
    X_=.0165+q*(L+.018);r=np.interp(q,[0,.10,.35,.62,.78,.90,1],[.0046,.0066,.0128,.0182,.0170,.0085,.0032]);r=cv2.GaussianBlur(r[None].astype('f4'),(0,0),5)[0];ph=R.uniform(0,6)
    for i in range(n):
        bz=max(0,(q[i]-.70)/.30)
        for t in np.arange(s)*2*math.pi/s:f=1+.022*math.sin(3*t+ph+q[i]*5)+.018*math.sin(5*t-q[i]*9)+bz*.13*math.sin(9*t+q[i]*16);V.append((X_[i],r[i]*f*math.cos(t),r[i]*f*.80*math.sin(t)))
    I=np.arange(n*s).reshape(n,s);J=np.roll(I,-1,1);A.append(gen('torba',V,np.stack([I[:-1],J[:-1],J[1:],I[1:]],-1).reshape(-1,4),m))
    V=[];n=60;q=np.linspace(0,1,n);X2=X_[-1]-.001+q*.034;r2=np.interp(q,[0,.12,.5,1],[.0032,.0030,.0105,.0165])
    for i in range(n):
        for t in np.arange(s)*2*math.pi/s:f=1+(.10+.20*q[i])*math.sin(7*t+q[i]*4+ph)+.10*q[i]*math.sin(4*t+1);V.append((X2[i]+.003*q[i]*math.sin(5*t),r2[i]*f*math.cos(t),r2[i]*f*.42*math.sin(t)))
    I=np.arange(n*s).reshape(n,s);J=np.roll(I,-1,1);A.append(gen('uc',V,np.stack([I[:-1],J[:-1],J[1:],I[1:]],-1).reshape(-1,4),pl))
    ls=simple('lastik',(.62,.50,.34),.5)
    for d in(-.0009,.0004,.0017):A.append(strand([(X_[-1]-.0005+d,.0036*math.cos(t),.0033*math.sin(t)) for t in np.linspace(0,6.4,26)],.0007,ls))
    A.append(boru([(-.0052,.0002),(-.0046,.0010),(-.0028,.0013),(-.0010,.0011),(.0002,.0010)],KM[k],28))
    yerles([o for o in A if o is not None],x,y,.0155,rot)
torba(.098,-.030,14,0);torba(.092,-.082,-8,1)
# --- kâselerde krema
por=simple('porselen',(.68,.66,.61),.16,0,Coat_Weight=.6)
def kase(x,y,k,r):
    lathe([(.0001,.0012),(r*.55,.0012),(r*.60,.0),(r*.66,.0002),(r*.68,.0020),(r*.90,.0080),(r,.0155),(r*1.01,.0160),(r*.985,.0163),(r*.955,.0156),(r*.86,.0088),(r*.62,.0034),(.0001,.0028)],x,y,.0006,por,96)
    m_,s=70,120;t=np.linspace(0,2*np.pi,s,endpoint=False);q=np.linspace(0,1,m_)[:,None];z=.0112+.0011*np.sin(q*15-t[None]*1+R.uniform(0,6))*np.clip((1-q)*5,0,1)*np.clip(q*4,0,1)+.0012*np.exp(-(q/.12)**2)+.0009*q**8;I=np.arange(m_*s).reshape(m_,s);J=np.roll(I,-1,1);gen('kr',np.c_[(x+q*r*.925*np.cos(t)).ravel(),(y+q*r*.925*np.sin(t)).ravel(),(z+.0006).ravel()],np.stack([I[:-1],I[1:],J[1:],J[:-1]],-1).reshape(-1,4),KM[k])
kase(.100,-.146,2,.0215);kase(.156,-.150,3,.0215)
# --- krema iğnesi + yıldız şeker
bas=set(sc.objects);boru([(0,.0002),(.0004,.0026),(.004,.0034),(.030,.0028),(.055,.0036),(.066,.0026),(.0665,.0010)],simple('sapi',(.34,.15,.06),.3,0,Coat_Weight=.6),44);boru([(.0660,.0011),(.092,.0009),(.104,.0001)],tl,24);bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],.205,-.128,.0040,-104)
def yildiz(x,y,s,m):
    a=R.uniform(0,6);p=[(x+(s if j%2==0 else s*.48)*math.cos(a+j*math.pi/5),y+(s if j%2==0 else s*.48)*math.sin(a+j*math.pi/5)) for j in range(10)];o=obj('yildiz',[(u,v,.0007) for u,v in p]+[(u,v,.0020) for u,v in p],[tuple(range(10))[::-1],tuple(range(10,20))]+[(j,(j+1)%10,10+(j+1)%10,10+j) for j in range(10)],m);q=o.modifiers.new('b','BEVEL');q.width=.0003;q.segments=3
for i in range(26):yildiz(.135+R.gauss(0,.034),-.214+R.gauss(0,.013),R.uniform(.0021,.0029),KM[R.choice((0,0,0,1,2,3))])
for i in range(90):
    x,y=(R.uniform(-.215,.055),-.218+R.gauss(0,.006)) if i<50 else (R.uniform(-.2,.2),R.uniform(-.25,.05));s=R.uniform(.0003,.0010);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=s,location=(x,y,.0006+s*.6));bpy.context.object.data.materials.append(ku);bpy.context.object.scale=(1,R.uniform(.6,1),.7);bpy.context.object.rotation_euler=(0,0,R.uniform(0,6))
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k65f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.06')),f=10)
