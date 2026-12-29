import numpy as np,sys,scipy.sparse as sp
from scipy.spatial import cKDTree
d=dict(np.load(sys.argv[1]));co=d['co'].astype(float);F=d['F'];p0=d['p0'];UV=d['UV'];LA=[]
def lap(f,N):
    e=np.r_[f[:,:2],f[:,1:],f[:,[2,0]]];A=sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(N,N)).tocsr();A=((A+A.T)>0).astype(float)
    return sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
for gi,(off,nb,N) in enumerate(d['nb']):
    f=F[((F>=off)&(F<off+N)).all(1)]-off;W=lap(f,N);p=p0[off:off+N];xy=co[off:off+N,:2]-p[:,:2]
    B=sp.lil_matrix((nb,nb));i=np.arange(nb)
    for k in (1,-1):B[i,(i+k)%nb]=.5
    B=B.tocsr()
    for _ in range(int(__import__('os').environ.get('YUM','14'))):
        q=W@xy;q[:nb]=B@xy[:nb];xy=.5*xy+.5*q
    z=co[off:off+N,2:3]
    for _ in range(3):
        for l in (.5,-.47):z=z+l*(W@z-z)
    u=UV[off:off+N];c=(abs(u[:,0]-.5)<.15);M=np.c_[u,np.ones(N)];K=np.linalg.lstsq(M[c],p[c,:2],rcond=None)[0]
    mv=np.hypot(*(p[:,:2]-M@K).T)>.012
    LA.append(dict(f=f,W=W,P=np.c_[p[:,:2]+xy,z],mv=mv,nb=nb,uv=u,g=gi))
def over(up,sel,P2,W,gap):
    P=up
    if not len(P2) or not sel.any(): return
    t=cKDTree(P2[:,:2]);dd,ii=t.query(P[sel,:2],k=4);ok=dd[:,0]<.012
    need=np.zeros(len(P));need[np.where(sel)[0]]=np.where(ok,np.maximum(0,P2[ii,2].max(1)+gap-P[sel,2]),0)
    r=need.copy()
    for _ in range(25): r=np.maximum(need,W@r)*.999
    for _ in range(4): r=.5*r+.5*(W@r)
    P[:,2]+=r;print('kaldirma',(need>0).sum(),need.max())
from poz import POZ
G=POZ[sys.argv[3]]['G'];ust=[d['ust'][o:o+N] for o,nb,N in d['nb']]
# katman sirasi: once alttan uste govdeler, sonra ustten gecen kollar
for j in range(1,len(LA)):
    for i in range(j):
        A,B=LA[i],LA[j]
        over(B['P'],np.ones(len(B['P']),bool),A['P'][~ust[i]],B['W'],.016)
for i in range(len(LA)):
    for j in range(len(LA)):
        if i!=j and i<j and ust[i].any(): over(LA[i]['P'],ust[i],LA[j]['P'][~ust[j]],LA[i]['W'],.010)
import cv2
HH={'z12':[(355,262),(430,255),(500,252),(580,255),(645,262),(625,310),(550,400),(515,422),(485,422),(440,380),(390,310)],
   'u21':[(350,245),(420,235),(500,232),(580,235),(650,245),(645,290),(560,360),(500,395),(470,390),(400,330),(355,285)],
   'u22':[(350,245),(420,235),(500,232),(580,235),(650,245),(645,290),(560,360),(500,395),(470,390),(400,330),(355,285)],
   'u84':[(350,275),(430,255),(500,250),(580,255),(650,280),(640,310),(560,420),(520,445),(480,445),(430,400),(370,320)]}
for L,gg in zip(LA,G):
    if gg[0]=='m51':   # arkadan kapuson: dolgun
        px=np.c_[L['uv'][:,0]*1000,(1-L['uv'][:,1])*1400];c=np.array([(330,225),(410,195),(500,184),(590,195),(668,225),(702,330),(600,430),(502,480),(400,425),(298,330)],np.float32)
        t=np.clip(np.array([cv2.pointPolygonTest(c,(float(x),float(y)),True) for x,y in px])/75,0,1);L['P'][:,2]+=.034*np.sin(t*np.pi/2)
    if gg[0] not in HH: continue
    h=HH[gg[0]]
    px=np.c_[L['uv'][:,0]*1000,(1-L['uv'][:,1])*1400];c=np.array(h,np.float32)
    s=np.array([cv2.pointPolygonTest(c,(float(x),float(y)),True) for x,y in px]);v=np.clip((470-px[:,1])/120,0,1)
    z=L['P'][:,2];rim=.055*np.exp(-(np.minimum(s,0)/42)**2)*v
    t=np.clip(s/38,0,1);t=t*t*(3-2*t);L['P'][:,2]=z+rim*(1-t)-t*.004
V=[];FF=[];U=[];MM=[];o=0
for L in LA:
    P=L['P'];nb=L['nb'];N=len(P);e=P[:nb].copy();t=np.roll(e,-2,0)[:,:2]-np.roll(e,2,0)[:,:2];t/=np.hypot(*t.T)[:,None]+1e-9
    # iceri yon: komsu ic noktalarin ortalamasi
    q=(L['W']@P)[:nb,:2]-e[:,:2];n=np.c_[-t[:,1],t[:,0]];n*=np.sign((n*q).sum(1).mean() if abs((n*q).sum(1).mean())>1e-6 else 1)
    P=P.copy();P[:nb,2]-=.0035
    r1=e.copy();r1[:,:2]+=n*.0008;r1[:,2]-=.008;r2=e.copy();r2[:,:2]+=n*.006;r2[:,2]-=.012
    v=np.r_[P,r1,r2];v[:,2]=np.maximum(v[:,2],.0005);i=np.arange(nb);j=(i+1)%nb
    f0=L['f'];E=np.sort(np.r_[f0[:,:2],f0[:,1:],f0[:,[2,0]]],1);E,c=np.unique(E,axis=0,return_counts=True)
    D={tuple(map(int,x)) for x in E[c==1]}^{tuple(sorted((int(x),(int(x)+1)%nb))) for x in range(nb)}
    ad={}
    for x,y in D: ad.setdefault(x,set()).add(y);ad.setdefault(y,set()).add(x)
    ex=[];KP=globals().setdefault('KP',[]);buyuk=0
    while any(ad.values()):
        x=next(q for q in ad if ad[q]);yol=[x];cur=x
        while ad[cur]:
            y=ad[cur].pop();ad[y].discard(cur)
            if y in yol:
                w=yol[yol.index(y):];yol=yol[:yol.index(y)+1];cur=y
                if 3<=len(w)<=80: ex+=[(w[0],w[m],w[m+1]) for m in range(1,len(w)-1)]
                else: buyuk+=1
            else: yol.append(y);cur=y
    uz=lambda t:max(np.hypot(*(P[t[k],:2]-P[t[k-1],:2])) for k in range(3))
    yer=lambda t:tuple(np.int32((L['uv'][list(t)]*[1000,-1400]+[0,1400]).mean(0)).tolist());print('dolgu',[(round(float(uz(t)),3),yer(t)) for t in ex]);ex=[t for t in ex if uz(t)<.075]
    e3=np.stack([np.hypot(*(P[f0[:,k],:2]-P[f0[:,k-1],:2]).T) for k in range(3)],1).max(1);ince=(f0<nb).all(1)&(e3>.075);print('ince',[(yer(t),round(float(q),3)) for t,q in zip(f0[ince],e3[ince])]);f0=f0[~ince]
    print('kapatilan',len(ex),'buyuk',buyuk);KP.append(P[0]);fl=[f0]+([np.array(ex)] if ex else [])
    for A,Bb in ((0,N),(N,N+nb)): fl+=[np.c_[A+i,Bb+i,Bb+j],np.c_[A+i,Bb+j,A+j]]
    f=np.concatenate(fl)
    V.append(v);FF.append(f+o);U.append(np.r_[L['uv'],L['uv'][:nb],L['uv'][:nb]]);MM+=[L['g']]*len(f);o+=len(v)
for v in V: v[:,2]+=.006
np.savez(sys.argv[2],co=np.concatenate(V),F=np.concatenate(FF),UV=np.concatenate(U),M=np.array(MM),kose=np.array(KP))
