from masa import *
import cv2
from scipy.ndimage import map_coordinates
random.seed(448);R=random.Random(48);rng=np.random.default_rng(48)
duvar('concrete_wall_006',1.3,(.62,.1),.5,.95,.5,kab=.06)
PW=.446;PH=PW*1760/3700;e=kagit('k48',.000,.188,PW,PH,1.3,.0010,(.0,.0,.0,.006),.0005)
M=np.load('tex/k48.npy');h0,w0=M.shape;GW=.292;GH=GW*h0/w0;BX,BY,RO=-.072,-.122,-2.2
yaz=cv2.GaussianBlur((M==2).astype('f4'),(0,0),7);yaz=(yaz>.5).astype('u1');ic=np.pad((M>0).astype('u1'),2);De=cv2.distanceTransform(ic,cv2.DIST_L2,5)[2:-2,2:-2]*GW/w0
D1=cv2.distanceTransform(yaz,cv2.DIST_L2,5)*GW/w0;D0=cv2.distanceTransform(1-yaz,cv2.DIST_L2,5)*GW/w0;SD=cv2.GaussianBlur((D1-D0).astype('f4'),(0,0),3);gy,gx=np.gradient(SD);ey,ex=np.gradient(cv2.GaussianBlur(De.astype('f4'),(0,0),4))
def yun(n,c):
    m,nt,b=mat(n);nn=noisen(nt,700,3);nt.links.new(mixc(nt,nn,tuple(x*.78 for x in c),tuple(min(1,x*1.14) for x in c)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.45;b.inputs['Sheen Roughness'].default_value=.4;b.inputs['Specular IOR Level'].default_value=.12;return m
PEM=[yun('p%d'%i,c) for i,c in enumerate(((.78,.090,.225),(.72,.075,.200),(.84,.115,.260)))];BEY=[yun('w%d'%i,c) for i,c in enumerate(((.82,.80,.77),(.76,.74,.71),(.87,.855,.83)))]
# --- kesik uçlu tüy demeti
def tuft(n,m,seed):
    q=random.Random(seed);V=[];F=[];k=5
    for t in range(30):
        a=q.uniform(0,6.283);rr=.00125*math.sqrt(q.random());bx,by=rr*.35*math.cos(a),rr*.35*math.sin(a);tx,ty=rr*1.2*math.cos(a)+q.gauss(0,.00022),rr*1.2*math.sin(a)+q.gauss(0,.00022);H=1+q.uniform(-.07,.045);r=.000215;i0=len(V);S=4
        for s in range(S+1):
            u=s/S;cx=bx+(tx-bx)*u**1.6+.00012*math.sin(u*7+t);cy=by+(ty-by)*u**1.6+.00012*math.cos(u*6+2*t);r1=r*(1.0 if s<S else .86)
            V+=[(cx+r1*math.cos(6.283*i/k),cy+r1*math.sin(6.283*i/k),.0095*H*u) for i in range(k)]
        F+=[(i0+s*k+i,i0+s*k+(i+1)%k,i0+(s+1)*k+(i+1)%k,i0+(s+1)*k+i) for s in range(S) for i in range(k)]+[tuple(i0+S*k+i for i in range(k))]
    me=bpy.data.meshes.new(n);me.from_pydata(V,[],F);me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(F));me.update();return me
TP=[tuft('tp%d%d'%(i,j),PEM[i],i*10+j) for i in range(3) for j in range(4)];TB=[tuft('tb%d%d'%(i,j),BEY[i],100+i*10+j) for i in range(3) for j in range(4)]
bas=set(sc.objects);sp=.00180;ny=int(GH/(sp*.866))+2;nx=int(GW/sp)+2;say=0;al1=lambda A,x,y:A[min(h0-1,max(0,int(y))),min(w0-1,max(0,int(x)))]
ton=cv2.GaussianBlur(rng.normal(0,1,(60,60)).astype('f4'),(0,0),4);ton/=ton.std()
for j in range(ny):
    for i in range(nx):
        x=-GW/2+(i+(j%2)*.5)*sp+R.gauss(0,.00020);y=-GH/2+j*sp*.866+R.gauss(0,.00020);u=(x/GW+.5)*w0;v=(.5-y/GH)*h0
        if not(0<=u<w0 and 0<=v<h0) or al1(De,u,v)<.0011:continue
        sd=al1(SD,u,v);w_=sd>0;d=abs(sd)
        # harf kenarları makasla oyulmuş: sınırda tüy kısalır
        oy=min(1,.60+.40*(d/.0040)**.6);kn=min(1,.72+.28*(al1(De,u,v)/.0050)**.6);hz=(1.22 if w_ else .92)*oy*kn*(1+.012*R.gauss(0,1))
        lx=ly=0
        if d<.0035:s=(1 if w_ else -1)*(1-d/.0035)*.16;g=math.hypot(al1(gx,u,v),al1(gy,u,v))+1e-9;lx-=0;lx+=al1(gx,u,v)/g*s;ly-=al1(gy,u,v)/g*s
        de=al1(De,u,v)
        if de<.006:g=math.hypot(al1(ex,u,v),al1(ey,u,v))+1e-9;s=-(1-de/.006)*.42;lx+=al1(ex,u,v)/g*s;ly-=al1(ey,u,v)/g*s
        lx+=.05*ton[int(v/h0*59),int(u/w0*59)]+R.gauss(0,.045);ly+=.05*ton[int(u/w0*59),int(v/h0*59)]+R.gauss(0,.045)
        o=bpy.data.objects.new('t',R.choice(TB if w_ else TP));o.location=(x,y,.0012);o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector((lx,ly,1)).to_track_quat('Z','Y')@__import__('mathutils').Quaternion((0,0,1),R.uniform(0,6.283));o.scale=(1,1,hz);sc.collection.objects.link(o);say+=1
print('tüy',say)
# tüylerin arasını dolduran iplik kütlesi: delikler siyah görünmesin
gx_=np.linspace(-GW/2,GW/2,420);gy_=np.linspace(-GH/2,GH/2,380);XX,YY=np.meshgrid(gx_,gy_);uu=np.clip((XX/GW+.5)*w0,0,w0-1).astype(int);vv=np.clip((.5-YY/GH)*h0,0,h0-1).astype(int);dd=De[vv,uu];ss=SD[vv,uu]
hh=np.where(ss>0,1.22,.92)*np.minimum(1,.60+.40*(np.abs(ss)/.004)**.6)*np.minimum(1,.72+.28*(dd/.005)**.6)*.0095*.80+rng.normal(0,.00025,ss.shape);II=np.arange(XX.size).reshape(XX.shape);ok=dd>.0016;q=ok[:-1,:-1]&ok[1:,1:]&ok[:-1,1:]&ok[1:,:-1];FF=np.stack([II[:-1,:-1],II[:-1,1:],II[1:,1:],II[1:,:-1]],-1)[q];mi=(ss[:-1,:-1][q]>0).astype(int)
do=obj('dolgu',np.c_[XX.ravel(),YY.ravel(),hh.ravel()+.0012].tolist(),FF.tolist(),PEM[1]);do.data.materials.append(BEY[1]);do.data.polygons.foreach_set('material_index',mi)
# taban bezi
cs=max(cv2.findContours((M>0).astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)[::6,0];V=[((u/w0-.5)*GW,(.5-v/h0)*GH,.0013) for u,v in cs];n=len(V);V+=[(x,y,0) for x,y,_ in V];obj('taban',V,[tuple(range(n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],yun('tb',(.40,.05,.13)),smooth=False)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],BX,BY,.0006,RO)
# --- yumaklar, makas, kırpıntılar
yarn(.142,-.002,.027,(.80,.095,.235),0,.0016,[(.142,-.028,.004),(.120,-.045,0),(.128,-.066,0),(.110,-.078,0),(.100,-.066,0)],3)
yarn(.202,-.044,.027,(.80,.78,.75),0,.0016,[(.202,-.071,.004),(.212,-.090,0),(.194,-.104,0),(.176,-.098,0),(.160,-.106,0)],8)
makas(.150,-.196,68,.0004,20,.115,(.012,.012,.013))
for q in range(330):
    a=R.uniform(0,6.283)
    if R.random()<.55:x,y=R.gauss(.135,.030),R.gauss(-.165,.040)
    else:x,y=BX+(GW/2+.004+abs(R.gauss(0,.012)))*math.cos(a),BY+(GH/2+.004+abs(R.gauss(0,.012)))*math.sin(a)
    if x>.245 or x<-.25 or y>.055 or y<-.30:continue
    u=((x-BX)/GW+.5)*w0;v=(.5-(y-BY)/GH)*h0
    if 0<=u<w0 and 0<=v<h0 and M[int(v),int(u)]:continue
    m=R.choice(PEM if R.random()<.6 else BEY);L=R.uniform(.002,.0055);b_=R.gauss(0,.0012);strand([(x,y,.0009),(x+L*.5*math.cos(a)-b_*math.sin(a),y+L*.5*math.sin(a)+b_*math.cos(a),.0009+R.uniform(0,.0010)),(x+L*math.cos(a),y+L*math.sin(a),.0009)],.00030,m)
area((-.95,.70,.55),(0,0,0),.40,.6,26,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.6,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k48f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
