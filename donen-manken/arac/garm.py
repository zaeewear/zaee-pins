"""kalip -> 3B kumas (iki yuz, dikisler kaynakli)"""
import numpy as np
from mathutils.geometry import delaunay_2d_cdt
from mathutils import Vector
def rs(poly,h):
    out=[]
    for a,b in zip(poly[:-1],poly[1:]):
        a=np.array(a,float);b=np.array(b,float);n=max(1,int(round(np.linalg.norm(b-a)/h)))
        out+= [tuple(a+(b-a)*i/n) for i in range(n)]
    return out+[tuple(poly[-1])]
def smooth(pts,n=12):
    """catmull-rom"""
    p=np.array(pts,float);p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]);o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False):
            a,b,c,d=p[i-1:i+3];o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return [tuple(q) for q in o]+[tuple(p[-2])]
def inside(P,poly):
    x,y=P[:,0],P[:,1];r=np.zeros(len(P),bool);q=np.array(poly)
    for a,b in zip(q,np.roll(q,-1,0)):
        c=((a[1]>y)!=(b[1]>y));
        with np.errstate(all='ignore'): r^=c&(x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])
    return r
def dist(P,lines):
    d=np.full(len(P),1e9)
    for L in lines:
        L=np.array(L,float)
        for a,b in zip(L[:-1],L[1:]):
            ab=b-a;t=np.clip(((P-a)@ab)/max(ab@ab,1e-12),0,1);d=np.minimum(d,np.linalg.norm(P-a-t[:,None]*ab,axis=1))
    return d
def tri(outline,h,inner=()):
    """outline: kapali, ornekli liste; inner: ic cizgiler"""
    B=np.array(outline);q=[tuple(p) for p in outline];E=[(i,(i+1)%len(q)) for i in range(len(q))]
    for L in inner:
        L=rs(L,h);s=len(q);q+=L;E+=[(s+i,s+i+1) for i in range(len(L)-1)]
    lo,hi=B.min(0),B.max(0);g=[]
    for j,z in enumerate(np.arange(lo[1],hi[1],h*.866)):
        for x in np.arange(lo[0]-h,hi[0]+h,h): g.append((x+(j%2)*h/2,z))
    g=np.array(g);g=g[inside(g,outline)];g=g[dist(g,[list(outline)+[outline[0]]]+[rs(L,h) for L in inner])>h*.55]
    q+=[tuple(p) for p in g]
    v,_,f,ov,_,_=delaunay_2d_cdt([Vector(p) for p in q],E,[],0,1e-6)
    V=np.array([tuple(p) for p in v]);f=[list(t) for t in f];c=np.array([V[t].mean(0) for t in f]);k=inside(c,outline)
    return V,[t for t,kk in zip(f,k) if kk]
def pillow(front,back,seams,k,h,innerF=(),innerB=(),yc=lambda P:0*P[:,0]):
    """front/back cevre (sol+sag), seams: iki yuzun kaynastigi cizgiler. doner: V,F,pat(x,z),side"""
    VF,FF=tri(front,h,innerF);VB,FB=tri(back,h,innerB)
    dF=dist(VF,seams);dB=dist(VB,seams)
    X=np.zeros((len(VF)+len(VB),3));P=np.vstack([VF,VB]);side=np.r_[np.zeros(len(VF)),np.ones(len(VB))]
    X[:,0]=P[:,0];X[:,2]=P[:,1];y=np.sqrt(np.r_[dF,dB]*k);X[:,1]=np.where(side==0,-y,y)+yc(P)
    # kaynak
    key={};m=np.arange(len(P))
    for i in np.where(dF<1e-5)[0]: key[tuple(np.round(VF[i],4))]=i
    for i in np.where(dB<1e-5)[0]:
        t=tuple(np.round(VB[i],4))
        if t in key: m[len(VF)+i]=key[t]
        else: print('eslesmedi',t)
    F=[list(t) for t in FF]+[[len(VF)+a for a in reversed(t)] for t in FB]
    return X,F,P,side,m
