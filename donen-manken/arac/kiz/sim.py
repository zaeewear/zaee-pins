import bpy,numpy as np,json,sys,math,time
from mathutils import Vector
import sys as _s;_s.path.insert(0,'.');import garm as G
what=sys.argv[-1];FR=8 if what=='pants' else 1.5;h=float(__import__('os').environ.get('H','.014'))
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
P=np.load('body.npy').astype(float);d=json.load(open('body.json'));J=d['J']
def obj(n,V,F):
    m=bpy.data.meshes.new(n);m.from_pydata([tuple(v) for v in V],[],[list(dict.fromkeys(f)) for f in F]);m.validate();o=bpy.data.objects.new(n,m);sc.collection.objects.link(o);return o
def normals(V,F):
    N=np.zeros_like(V)
    for f in F:
        n=np.cross(V[f[2]]-V[f[0]],V[f[-1]]-V[f[1]]) if len(f)==4 else np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])
        N[f]+=n
    return N/np.maximum(np.linalg.norm(N,axis=1),1e-9)[:,None]
def collider(o,th=.004):
    md=o.modifiers.new('c','COLLISION');o.collision.thickness_outer=th;o.collision.thickness_inner=.05;o.collision.cloth_friction=FR;o.collision.damping=.6
def keyshape(o,Ks,frames):
    o.shape_key_add(name='B')
    kb=[]
    for i,K in enumerate(Ks[1:]):
        s=o.shape_key_add(name=f'k{i}');s.data.foreach_set('co',np.asarray(K,'f4').ravel());kb.append(s)
    for i,s in enumerate(kb):
        i+=1
        for fr,v in ((frames[i-1],0),(frames[i],1))+(((frames[i+1],0),) if i+1<len(frames) else ()):
            s.value=v;s.keyframe_insert('value',frame=fr)
    return o
def cloth(o,q=10,mass=.35,bend=2.5,self=True,pin=None,shrink=None,smax=0,tens=25):
    md=o.modifiers.new('cl','CLOTH');s=md.settings;s.quality=q;s.mass=mass;s.air_damping=2
    s.tension_stiffness=s.compression_stiffness=tens;s.shear_stiffness=8;s.bending_stiffness=bend;s.tension_damping=s.compression_damping=8;s.shear_damping=8;s.bending_damping=1
    if pin: s.vertex_group_mass=pin;s.pin_stiffness=1
    if shrink: s.vertex_group_shrink=shrink;s.shrink_min=0;s.shrink_max=smax
    c=md.collision_settings;c.collision_quality=4;c.distance_min=.004;c.use_self_collision=self;c.self_distance_min=.004;c.self_friction=5
    return md
def run(o,end):
    sc.frame_start=1;sc.frame_end=end
    md=[m for m in o.modifiers if m.type=='CLOTH'][0];md.point_cache.frame_start=1;md.point_cache.frame_end=end
    t=time.time()
    for f in range(1,end+1):
        sc.frame_set(f)
        if f%10==0:
            V=out(o);np.save(what+'_ara.npy',V);print(f,round(time.time()-t),'s z',V[:,2].min().round(3),V[:,2].max().round(3),'x',np.abs(V[:,0]).max().round(3),flush=True)
    return out(o)
def out(o):
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;V=np.zeros(len(e.vertices)*3,'f4');e.vertices.foreach_get('co',V);return V.reshape(-1,3)
def weld(V,F,m):
    F=[[int(m[a]) for a in f] for f in F];F=[f for f in F if len(set(f))==len(f)];u=np.unique(np.concatenate(F));r=-np.ones(len(V),int);r[u]=np.arange(len(u));return u,[[int(r[a]) for a in f] for f in F]
def vg(o,n,w):
    g=o.vertex_groups.new(name=n)
    for i in np.where(w>0)[0]: g.add([int(i)],float(w[i]),'REPLACE')
    return n
mir=lambda L:[(-x,z) for x,z in L]
N=[normals(p,d['F']) for p in P]
wr=[np.array(J[k]['wrist.L']) for k in range(6)]
hand=np.zeros(len(P[0]))
for s in 'LR':
    w0=np.array(J[0]['wrist.'+s]);e0=np.array(J[0]['lowerarm01.'+s]);u=(w0-e0)/np.linalg.norm(w0-e0)
    hand=np.maximum(hand,((P[0]-w0)@u>-.01)*(np.sign(P[0][:,0])==np.sign(w0[0]))*(np.abs(P[0][:,0])>.35))
def shr(k,a): return P[k]-N[k]*a*(1-hand)[:,None]
armv=np.abs(P[0][:,0])>.30
if what=='pants':
  g=obj('floor',[(-3,-3,0),(3,-3,0),(3,3,0),(-3,3,0)],[[0,1,2,3]]);collider(g)
sh=np.load('shoe.npz',allow_pickle=True)
if what=='pants':
    keep=[f for f in d['F'] if not any(armv[f])]
    zt=1.2; up=.13
    b=obj('body',shr(5,.035),keep);keyshape(b,[shr(5,.035),P[5]],[1,30]);collider(b)
    s=obj('shoe',sh['V'],sh['F'].tolist());collider(s)
    side=[(.235,1.27),(.300,1.15),(.335,1.02),(.365,.75),(.388,.45),(.398,.025)]
    ins=[(0,.880),(.008,.83),(.010,.7),(.012,.4),(.014,.025)]
    S=G.rs(G.smooth(side,6),h);I=G.rs(G.smooth(ins,6),h)
    hem=G.rs([I[-1],S[-1]],h);wa=G.rs([(-.235,1.27),(.235,1.27)],h)
    # sag taraf (x>0) S asagi, hem iceri, I yukari ; sonra sol
    outl=S[:-1]+hem[::-1][:-1]+I[::-1]+mir(I)[1:-1]+mir(hem)[:-1]+mir(S)[::-1][:-1]+wa[:-1]
    X,F,pat,side_,m=G.pillow(outl,outl,[S,I,mir(S),mir(I)],.115,h,innerF=[],innerB=[],yc=lambda P:.0*P[:,0]+.0)
    # bel: govdeye buzgu
    z=pat[:,1];wm=np.clip((z-1.12)/.13,0,1)
    u,F=weld(X,F,m);X=X[u];pat=pat[u];side_=side_[u]
    o=obj('pants',X,F)
    pin=(pat[:,1]>1.255).astype(float)
    # bel halkasi hedef: elips .165x.125
    T=X.copy();ang=np.arctan2(X[:,1],X[:,0]*.7);k=pin>0
    T[k,0]=.188*np.cos(ang[k]);T[k,1]=.140*np.sin(ang[k])+.0;T[k,2]-=up
    iw=np.zeros(len(X));xi=np.interp(pat[:,1],[.025,.4,.7,.86,.915],[.014,.012,.010,.007,0]);dd=np.abs(np.abs(pat[:,0])-xi)
    q=(dd<.045)&(pat[:,1]>.10)&(pat[:,1]<.90);iw[q]=.75*(1-dd[q]/.045)**.5*np.clip((pat[q,1]-.10)/.12,0,1)*np.clip((.90-pat[q,1])/.06,0,1)
    ph=np.clip(dd[q]/.075,0,1.2);T[q,0]=np.sign(pat[q,0])*(.007+.075*(1-np.cos(ph)));T[q,1]=np.where(side_[q]==0,-1,1)*.075*np.sin(ph);T[q,2]-=up
    zs=[.025,.45,.75,1.02,1.15,1.27];ds=np.interp(pat[:,1],zs,[.398,.388,.365,.335,.300,.235])-np.abs(pat[:,0]);wz=pat[:,1]-up
    q=(ds<.03)&(wz>.08)&(wz<1.06);iw[q]=.16*(1-ds[q].clip(0)/.03)**.5*np.clip((wz[q]-.08)/.12,0,1)*np.clip((1.06-wz[q])/.25,0,1)
    ph=ds[q].clip(0)/.08;T[q,0]=np.sign(pat[q,0])*(np.interp(wz[q],[.105,.22,.36,.57,.78,.92,1.06],[.262,.285,.289,.280,.263,.247,.215])-.08*(1-np.cos(ph)));T[q,1]=np.where(side_[q]==0,-1,1)*.08*np.sin(ph);T[q,2]=X[q,2]-up
    pin=np.maximum(pin,iw)
    keyshape(o,[X,T],[8,45]);cloth(o,pin=vg(o,'pin',pin),bend=1.6,mass=.32)
    V=run(o,130);np.savez('pants.npz',V=V,F=np.array(F),pat=pat,side=side_)
else:
    PZ=np.load('pants.npz')
    fr=[1,25,45,60,75,90,105]
    def slim(k):
        j=J[k];z=P[k][:,2];w=np.zeros(len(z))
        zz=np.clip((z-1.45)/.12,0,1)*np.clip((np.abs(P[0][:,0])-.10)/.08,0,1)*.018
        ar=np.clip((np.abs(P[0][:,0])-.24)/.05,0,1)*np.clip((.50-np.abs(P[0][:,0]))/.08,0,1)*.016
        return P[k]-N[k]*np.maximum(zz,ar)[:,None]
    hd=np.array(d['head']);kf=[f for f in d['F'] if P[0][f][:,2].min()>.88 and hand[f].max()==0 and hd[f].max()<.6]
    b=obj('body',shr(0,.03),kf);keyshape(b,[shr(0,.03)]+[slim(k) for k in range(6)],fr);collider(b)
    hc=np.load('head.npz');collider(obj('head',hc['V'],hc['F'].tolist()))
    pV=PZ['V'].copy();p=obj('pants',pV,[f for f in PZ['F'].tolist() if pV[f][:,2].min()>.72])
    kn=normals(pV.astype(float),PZ['F'].tolist());t=np.clip((pV[:,2]-.8)/.1,0,1)[:,None]
    collider(p,.005)
    w=wr[0];S0=np.array(J[0]['upperarm01.L']);D=np.array([w[0]-S0[0],w[2]-S0[2]]);AL=np.linalg.norm(D);U=D/AL;Nn=np.array([-U[1],U[0]]);
    if Nn[1]<0:Nn=-Nn
    c0=np.array([S0[0],S0[2]]);ax=lambda t,s:tuple(c0+U*t+Nn*s)
    Lc=AL+.055;json.dump(dict(U=U.tolist(),c0=c0.tolist(),Lc=Lc),open('kal.json','w'))  # kol boyu, manset sonu
    neck=(.112,1.80)
    top=[neck,(.20,1.757),ax(.03,.118),ax(.16,.128),ax(.32,.134),ax(Lc-.13,.130),ax(Lc-.075,.066),ax(Lc,.056)]
    bot=[ax(Lc,-.056),ax(Lc-.075,-.066),ax(Lc-.13,-.142),ax(.37,-.138),ax(.29,-.135),(.369,1.265),(.366,1.20),(.362,1.17),(.322,1.135),(.308,1.065)]
    TT=G.rs(G.smooth(top,5),h);BB=G.rs(G.smooth(bot,5),h);cu=G.rs([top[-1],bot[0]],h);hm=G.rs([bot[-1],(-bot[-1][0],bot[-1][1])],h)
    def nk(dz):
        t=np.linspace(-1,1,31);return [(.112*x,1.80-dz*math.sqrt(max(0,1-abs(x)**2.4))) for x in t]
    nF=nk(.080);nB=nk(.035)
    def outl(n): return TT[:-1]+cu[:-1]+BB[:-1]+hm[:-1]+mir(BB)[::-1][:-1]+mir(cu)[::-1][:-1]+mir(TT)[::-1][:-1]+n[:-1]
    pk=[(-.195,1.142),(-.215,1.215),(-.15,1.38),(.15,1.38),(.215,1.215),(.195,1.142),(-.195,1.142)]
    ywr=w[1];yc=lambda Q:np.interp(np.abs(Q[:,0]),[.2,.3,w[0]],[0,S0[1]*.6,ywr])
    X,F,pat,side_,m=G.pillow(outl(nF),outl(nB),[TT,BB,mir(TT),mir(BB)],.10,h,innerF=[pk],yc=yc)
    # kapuson: yaka halkasi
    def find(p,sd):
        i=np.argmin(np.linalg.norm(pat-np.array(p),axis=1)+10*(side_!=sd));return int(i)
    fr_=[find(p,0) for p in nF];ba=[find(p,1) for p in nB]
    mid=15;loop=fr_[mid::-1]+ba[1:-1]+fr_[:mid-1:-1]   # on orta -> x<0 -> arka -> x>0 -> on orta
    n=len(loop);rows=24;L0=X[loop];idx=[loop];HV=[];Hp=[]
    base=len(X);sst=lambda a:np.clip(a,0,1)**2*(3-2*np.clip(a,0,1))
    a=np.linspace(-1,1,n)
    for r in range(1,rows+1):
        t=r/rows;th=np.abs(a);te=np.interp(t,[0,.12,.35,.7,1],[180,160,133,124,120]);th=np.radians(th**.95*te)
        wd=.158*(1-t**3)**.5;dp=np.interp(t,[0,.3,.7,1],[.15,.175,.175,.15]);yy=np.interp(t,[0,.3,1],[0,-.028+.045,-.06+.054])
        x=np.sign(a)*wd*np.sin(th);y=yy+dp*np.cos(th);z=1.765+.315*t-.10*t**3*((np.cos(th)+1)/2)**1.6-.012*t**3*((1-np.cos(th))/1.5)**2
        Q=np.stack([x,y,z],1);bl=sst(t/.16);Q=L0*(1-bl)+Q*bl+np.array([0,0,0])
        if bl<1: Q[:,2]=L0[:,2]*(1-bl)+z*bl
        idx.append(list(range(base+len(HV),base+len(HV)+n)));HV+=Q.tolist();Hp+=[(aa,t) for aa in a]
    X=np.vstack([X,HV]);pat=np.vstack([pat,Hp]);side_=np.r_[side_,np.full(len(HV),2.)];m=np.r_[m,np.arange(base,len(X))]
    for i in range(n//2): m[idx[-1][n-1-i]]=idx[-1][i]
    HF=[]
    for r in range(rows):
        for i in range(n-1):
            q=[idx[r][i],idx[r][i+1],idx[r+1][i+1],idx[r+1][i]]
            HF+= [[q[0],q[2],q[1]],[q[0],q[3],q[2]]]
    nf=len(F);F=F+HF
    u,F=weld(X,F,m);X=X[u];pat=pat[u];side_=side_[u]
    o=obj('hoodie',X,F);import bmesh;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data)
    F=[list(q.vertices) for q in o.data.polygons]
    body=side_<2;ra=(pat[:,0]*np.sign(pat[:,0]));al=(np.stack([np.abs(pat[:,0]),pat[:,1]],1)-c0)@U
    sk=np.where(body&(al>Lc-.078)&(np.abs(pat[:,0])>.4),1.,0);sk=np.where(body&(pat[:,1]<1.135)&(np.abs(pat[:,0])<.4),.16,sk)
    X0=np.array([v.co[:] for v in o.data.vertices]);cf=body&(al>Lc-.078)&(np.abs(pat[:,0])>.4)
    KS=[X0]
    for k in range(6):
        Tk=X0.copy()
        for sd,sg in (('L',1),('R',-1)):
            i=np.where(cf&(np.sign(pat[:,0])==sg))[0];U3=np.array([U[0]*sg,0,U[1]]);N3=np.array([Nn[0]*sg,0,Nn[1]]);Y3=np.array([0,1.,0])
            c=X0[i].mean(0);r=X0[i]-c;th=np.arctan2(r@Y3,r@N3)
            wk=np.array(J[k]['wrist.'+sd]);ek=np.array(J[k]['lowerarm02.'+sd]);a=(wk-ek)/np.linalg.norm(wk-ek);e1=N3-(N3@a)*a;e1/=np.linalg.norm(e1);e2=Y3-(Y3@a)*a-(Y3@e1)*e1;e2/=np.linalg.norm(e2)
            tt=al[i]-Lc+.012      # manset sonu bilekte
            h=np.clip(-tt/.065,0,1);rr=.039+.006*h
            Tk[i]=wk+a*tt[:,None]+rr[:,None]*(np.cos(th)[:,None]*e1*1.0+np.sin(th)[:,None]*e2*1.0)
        KS.append(Tk)
    keyshape(o,KS,fr);sk=np.where(cf,0,sk)
    pw=np.where(cf,1.,0)+np.where(side_==2,np.clip((pat[:,1]-.4)/.35,0,1)*.35,0)
    cloth(o,bend=14,mass=.42,shrink=vg(o,'s',sk),smax=.34,pin=vg(o,'pin',pw))
    np.savez('hoodie0.npz',V=X,F=np.array(F),pat=pat,side=side_)
    V=run(o,int(__import__('os').environ.get('END','165')));np.savez('hoodie.npz',V=V,F=np.array(F),pat=pat,side=side_,U=U,c0=c0,Lc=Lc)
