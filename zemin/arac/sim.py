import bpy,numpy as np,sys,time,math
from mesh import build,sleeve
sp=float(sys.argv[1]);frames=int(sys.argv[2]);out=sys.argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
RX,RY=1.06,1.05
def ss(x):x=np.clip(x,0,1);return x*x*(3-2*x)
G=[('u22',(.20,.19),-15,.012,(( 'L',[(.1,.5,-8)],0),('R',[(.12,.55,16),(.5,.8,-26)],0))),
   ('u84',(-.20,-.13),13,.085,(('L',[(.10,.5,-38),(.45,.8,-62)],.16),('R',[(.06,.95,44)],.12)))]
sh={'u22':((215,500),(130,1165)),'u84':((245,500),(150,1135))}
Vp=[];Vr=[];F=[];UV=[];M=[];off=0
for gi,(n,pos,rot,z0,arms) in enumerate(G):
    V,T,d,nb,cl=build(n,sp); X=V.copy(); lift=np.zeros(len(V)); 
    for side,b,h in arms:
        X2,t=sleeve(X if False else V,cl,side,*sh[n],b); k=t>0; X[k]=X2[k]; lift[k]=h*ss((t[k]-.12)/.35)
    th=.0015+.011*np.sqrt(np.clip(d/60,0,1))*(d>0)
    def place(P):
        q=np.c_[(P[:,0]-500)/1000,(680-P[:,1])/1000];a=math.radians(rot)
        return np.c_[q[:,0]*math.cos(a)-q[:,1]*math.sin(a)+pos[0],q[:,0]*math.sin(a)+q[:,1]*math.cos(a)+pos[1]]
    N=len(V); back=np.r_[np.arange(nb),np.arange(N,N+N-nb)]
    p=place(X);r=place((V-[500,680])*[RX,RY]+[500,680]);rg=np.random.default_rng(gi+3)
    ph=rg.uniform(0,6.3,(9,));kx=rg.uniform(-26,26,(9,2));sw=sum(np.sin(p@kx[i]+ph[i]) for i in range(9))/9
    zf=z0+lift+.012*(sw-sw.min())*np.clip(d/40,0,1)
    Vp.append(np.r_[np.c_[p,zf+th],np.c_[p,zf-th][nb:]]);Vr.append(np.r_[np.c_[r,z0+th],np.c_[r,z0-th][nb:]])
    Tb=T[(T>=nb).any(1)];f=np.r_[T,back[Tb][:,::-1]]+off;F.append(f);M+= [gi]*len(f);uv=np.r_[V,V[nb:]];UV.append(np.c_[uv[:,0]/1000,1-uv[:,1]/1400]);NB=globals().setdefault("NB",[]);NB.append((off,nb,N));off+=2*N-nb
Vp=np.concatenate(Vp);Vr=np.concatenate(Vr);F=np.concatenate(F);UV=np.concatenate(UV)
print('nokta',len(Vp),'yuz',len(F),flush=True)
me=bpy.data.meshes.new('k');me.from_pydata(Vp.tolist(),[],F.tolist());o=bpy.data.objects.new('k',me);sc.collection.objects.link(o)
o.shape_key_add(name='Basis');k=o.shape_key_add(name='rest');k.data.foreach_set('co',Vr.ravel());k.value=0
bpy.ops.mesh.primitive_plane_add(size=6);fl=bpy.context.object;fl.modifiers.new('c','COLLISION');fl.collision.thickness_outer=.004;fl.collision.cloth_friction=25
bpy.context.view_layer.objects.active=o
c=o.modifiers.new('cl','CLOTH');s=c.settings;q=c.collision_settings
s.quality=8;s.mass=.35*sp/12*.25;s.air_damping=2.5
s.tension_stiffness=s.compression_stiffness=70;s.shear_stiffness=35;s.bending_stiffness=.9
s.tension_damping=s.compression_damping=15;s.shear_damping=10;s.bending_damping=1
s.rest_shape_key=me.shape_keys.key_blocks['rest']
s.use_pressure=True;s.uniform_pressure_force=.10
q.distance_min=.004;q.use_self_collision=True;q.self_distance_min=.0025;q.self_friction=12;q.collision_quality=3
c.point_cache.frame_end=frames;sc.frame_end=frames
t=time.time()
for f in range(1,frames+1):
    sc.frame_set(f)
    if f%10==0: print(f,round(time.time()-t),flush=True)
ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());co=np.empty(len(Vp)*3);ev.data.vertices.foreach_get('co',co)
co=co.reshape(-1,3);print(co.min(0),co.max(0));np.savez(out,co=co,p0=Vp,F=F,UV=UV,M=np.array(M),nb=np.array(NB))
