# yuzsuz bas: dis yuzeyden isinla ornekle, yumusat
import bpy,numpy as np,json
from mathutils.bvhtree import BVHTree
from mathutils import Vector
P=np.load('body.npy')[5].astype(float);d=json.load(open('body.json'));hd=np.array(d['head']);F=[f for f in d['F'] if min(hd[f])>.02]
t=BVHTree.FromPolygons([Vector(p) for p in P],F);q=P[hd>.9];c=np.array([0,(q[:,1].min()+q[:,1].max())/2+.01,q[:,2].min()*.35+q[:,2].max()*.65]);n=72;m=48
R=np.zeros((m,n))
D=lambda i,j:np.array([np.sin(np.pi*(i+.5)/m)*np.cos(2*np.pi*j/n),np.sin(np.pi*(i+.5)/m)*np.sin(2*np.pi*j/n),np.cos(np.pi*(i+.5)/m)])
for i in range(m):
    for j in range(n):
        v=D(i,j);h=t.ray_cast(Vector(c+v*.5),Vector(-v),.5);R[i,j]=.5-h[3] if h[0] else np.nan
for i in range(m):
    r=R[i];b=np.isnan(r);R[i]=R[i-1] if b.all() else np.where(b,np.nanmean(r),r)
R=np.minimum(R,.2)
for _ in range(26):
    up=np.vstack([np.roll(R[:1],n//2,1),R[:-1]]);dn=np.vstack([R[1:],np.roll(R[-1:],n//2,1)]);R=.4*R+.15*(up+dn+np.roll(R,1,1)+np.roll(R,-1,1))
V=[c+D(i,j)*R[i,j] for i in range(m) for j in range(n)];F=[[i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n] for i in range(m-1) for j in range(n)]
F+=[list(range(n)),[(m-1)*n+j for j in range(n)][::-1]]
F=[f for f in F]
V=np.array(V);V=np.vstack([V,V[:n].mean(0),V[(m-1)*n:m*n].mean(0)]);a=len(V)-2
Q=F[:-2]+[[a,j,(j+1)%n,(j+1)%n] for j in range(n)]+[[a+1,(m-1)*n+(j+1)%n,(m-1)*n+j,(m-1)*n+j] for j in range(n)]
np.savez('head.npz',V=V,F=np.array(Q));print(c,V.min(0),V.max(0))
