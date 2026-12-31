import numpy as np, json, math
V=[];F=[];g=None
for l in open('mh/base.obj'):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('g '): g=l.split()[1]
    elif l.startswith('f ') and g=='body': F.append([int(p.split('/')[0])-1 for p in l.split()[1:]])
V=np.array(V)
for t,w in (('caucasian-male-young.target',1),('universal-male-young-averagemuscle-averageweight.target',1),('male-young-averagemuscle-averageweight-maxheight.target',.35),('male-young-averagemuscle-averageweight-idealproportions.target',.8)):
    for l in open('mh/'+t):
        if l[0]=='#' or not l.strip(): continue
        p=l.split(); V[int(p[0])]+=w*np.array([float(x) for x in p[1:4]])
V=np.stack([V[:,0],-V[:,2],V[:,1]],1)/10
used=np.unique(np.concatenate([np.array(f) for f in F])); V[:,2]-=V[used,2].min()
d=json.load(open('mh/default.mhskel')); W=json.load(open('mh/default_weights.mhw'))['weights']
J={k:V[i].mean(0) for k,i in d['joints'].items()}
B=d['bones']; H={b:J[B[b]['head']] for b in B}; T={b:J[B[b]['tail']] for b in B}
def rot(ax,a):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
wsum=np.zeros(len(V))
for b in W:
    for v,w in W[b]: wsum[v]+=w
SP={}
def pose(arm,elbow,curl=13):
    L={};L['spine03']=rot([1,0,0],math.radians(-4));L['neck01']=rot([1,0,0],math.radians(-7));L['head']=rot([1,0,0],math.radians(10))
    for s,sg in(('L',1),('R',-1)):
        L['clavicle.'+s]=rot([0,0,1],math.radians(9)*sg)@rot([0,1,0],math.radians(6)*sg)
        v=T['lowerarm02.'+s]-H['upperarm01.'+s]; cur=math.degrees(math.atan2(abs(v[0]),-v[2]))
        L['upperarm01.'+s]=rot([0,1,0],math.radians(cur-arm)*sg)
        L['lowerarm01.'+s]=rot([1,0,0],math.radians(43-elbow))
        L['lowerarm02.'+s]=rot(T['lowerarm02.'+s]-H['lowerarm02.'+s],math.radians(TW)*sg)
        L['upperleg01.'+s]=rot([0,1,0],math.radians(1.3)*sg);L['foot.'+s]=rot([0,0,1],math.radians(9)*sg)
        nz=lambda v:v/np.linalg.norm(v)
        def al(a,b,k):
            a,b=nz(a),nz(b);x=np.cross(a,b);n=np.linalg.norm(x);return rot(x,math.asin(min(1,n))*k) if n>1e-5 else np.eye(3)
        fd={f:T[f'finger{f}-3.{s}']-H[f'finger{f}-1.{s}'] for f in range(1,6)}
        fore=T['lowerarm02.'+s]-H['lowerarm01.'+s];L['wrist.'+s]=al(H['finger3-1.'+s]-H['wrist.'+s],fore,.75)
        L['finger1-1.'+s]=al(fd[1],fd[3],.62)
        for f in (2,4,5): SP[f'finger{f}-1.{s}']=al(fd[f],fd[3],.9)
        for f in range(2,6):
            for k in range(1,4):
                b=f'finger{f}-{k}.{s}'
                if b in B: L[b]=('curl',curl*(.7+.1*f)*(.8 if k==1 else 1),s)
    M={}
    def mat(b):
        if b in M:return M[b]
        P=mat(B[b]['parent']) if B[b]['parent'] else (np.eye(3),np.zeros(3))
        if b in L:
            r=L[b]
            if isinstance(r,tuple):
                s=r[2]; ax=H['finger2-1.'+s]-H['finger5-1.'+s]   # across the palm
                fd=T[f'finger3-3.{s}']-H[f'finger3-1.{s}']
                n=np.cross(fd,ax); 
                r=rot(ax,math.radians(r[1])*(1 if s=='L' else -1)*CS)
                r=r@SP.get(b,np.eye(3))
            h=H[b]; M[b]=(P[0]@r, P[0]@(h-r@h)+P[1])
        else: M[b]=P
        return M[b]
    out=np.zeros_like(V)
    for b in W:
        if b not in B: continue
        R,t=mat(b); i=np.array([x[0] for x in W[b]]);w=np.array([x[1] for x in W[b]])
        np.add.at(out,i,w[:,None]*(V[i]@R.T+t))
    m=wsum>0; out[m]/=wsum[m,None]; out[~m]=V[~m]
    return out, {k:mat(k)[0]@H[k]+mat(k)[1] for k in B}
CS=-1;TW=-14
arms=[68,59,50,41,31,20]
K=[];JJ=[]
for a in arms:
    o,j=pose(a,2+(45-a)*.12); K.append(o);JJ.append(j)
idx=-np.ones(len(V),int); idx[used]=np.arange(len(used))
P=np.array([k[used] for k in K]).astype('f4')
f4=[[int(idx[i]) for i in f] for f in F]
head=np.zeros(len(V))
HB=[b for b in B if b=='head']
def under(b):
    while b: 
        if b=='head':return True
        b=B[b]['parent']
    return False
for b in W:
    if b in B and under(b):
        for v,w in W[b]: head[v]+=w
json.dump(dict(F=f4,head=head[used].tolist(),J=[{k:v.tolist() for k,v in j.items()} for j in JJ]),open('body.json','w'))
P[:,:,2]-=P[0][:,2].min();np.save('body.npy',P)
j=JJ[0]
print('height',P[0][:,2].max(),{k:np.round(j[k],3).tolist() for k in('upperarm01.L','lowerarm01.L','wrist.L','head','neck01','upperleg01.L','lowerleg01.L','foot.L','spine05')})
print('chest', [ (round(z,2),np.round(np.ptp(P[0][(abs(P[0][:,2]-z)<.015)&(abs(P[0][:,0])<.22)],axis=0),3).tolist()) for z in (.9,1.0,1.1,1.2,1.3,1.4)])
