# Sokak serisi motoru: siyah zemin, tek güçlü yazı. 2400x3000 çizilir, 2000x2500 kaydedilir.
import os,sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
from scipy.spatial import cKDTree
import scipy.sparse as sp,scipy.sparse.linalg as sl
W,H=2400,3000;D0=os.path.dirname(os.path.abspath(__file__));Y,X=np.mgrid[0:H,0:W].astype('f4')
def hx(c):c=c.lstrip('#');return np.array([int(c[i:i+2],16)/255 for i in(0,2,4)],'f4')
def fnt(f,s):
    for d in('../fontlar/','../fontlar/katalog/'):
        p=os.path.join(D0,d,f+'.ttf')
        if os.path.exists(p):return ImageFont.truetype(p,s)
    raise FileNotFoundError(f)
def noise(sc,seed=0,oc=1,ax=1.):
    """birim sapmalı gürültü; ax>1: dikeyde uzun"""
    r=np.random.default_rng(seed);o=np.zeros((H,W),'f4');a=1.
    for k in range(oc):
        h,w=max(2,int(H/(sc*ax))+3),max(2,int(W/sc)+3);o+=a*cv2.resize(r.normal(0,1,(h,w)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC);a*=.5;sc=max(1.5,sc/2)
    return (o-o.mean())/o.std()
def sm(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def text(s,f,size=900,track=0,raw=False):
    F=fnt(f,size);w=int(F.getlength(s)+size*4+abs(track)*size*len(s));im=Image.new('L',(w,size*4));d=ImageDraw.Draw(im);x=size*1.5
    if not track:d.text((x,size*1.2),s,font=F,fill=255)
    else:
        for c in s:d.text((x,size*1.2),c,font=F,fill=255);x+=F.getlength(c)+track*size
    a=np.asarray(im);ys,xs=np.where(a>8);return a[ys.min():ys.max()+1,xs.min():xs.max()+1]
def put(g,cx,cy,w,h=None,rot=0,m=None):
    """g glifini merkeze, w genişlikte yerleştir"""
    gh,gw=g.shape;k=w/gw;ky=(h/gh) if h else k;c,s=np.cos(np.radians(rot)),np.sin(np.radians(rot))
    A=np.array([[c*k,-s*ky,0],[s*k,c*ky,0]],'f4');A[:,2]=[cx-A[0,0]*gw/2-A[0,1]*gh/2,cy-A[1,0]*gw/2-A[1,1]*gh/2]
    o=cv2.warpAffine(g,A,(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC).astype('f4')/255
    return o if m is None else np.maximum(m,o)
def bez(P,n=160):
    P=np.array(P,'f8');t=np.linspace(0,1,n)[:,None]
    if len(P)==3:return (1-t)**2*P[0]+2*t*(1-t)*P[1]+t**2*P[2]
    if len(P)==4:return (1-t)**3*P[0]+3*t*(1-t)**2*P[1]+3*t*t*(1-t)*P[2]+t**3*P[3]
def spline(P,n=60):
    from scipy.interpolate import CubicSpline
    P=np.array(P,'f8');u=np.r_[0,np.cumsum(np.sqrt(np.hypot(*np.diff(P,axis=0).T)))];return CubicSpline(u,P)(np.linspace(0,u[-1],n*len(P)))
def blade(C,w,m=None,prof=None):
    """eğri boyunca değişen kalınlık; prof(t) 0..1"""
    C=np.asarray(C,'f8');n=len(C);t=np.linspace(0,1,n);r=w/2*(prof(t) if prof else np.sin(np.pi*t)**.8);T=np.gradient(C,axis=0);T/=np.hypot(*T.T)[:,None]+1e-9;Nn=np.c_[-T[:,1],T[:,0]]
    a=np.zeros((H,W),'u1')
    for i in range(n-1):
        q=np.array([C[i]+Nn[i]*r[i],C[i+1]+Nn[i+1]*r[i+1],C[i+1]-Nn[i+1]*r[i+1],C[i]-Nn[i]*r[i]]);cv2.fillConvexPoly(a,np.round(q*16).astype(np.int32),255,cv2.LINE_AA,4)
        if r[i]>1.5:cv2.circle(a,tuple(int(v) for v in np.round(C[i]*16)),int(r[i]*16),255,-1,cv2.LINE_AA,4)
    a=a/255.;return a.astype('f4') if m is None else np.maximum(m,a.astype('f4'))
def sdf(m):b=m>.5;return (edt(b)-edt(~b)).astype('f4')+np.where(b,-.5,.5)*0
def aa(x,w=1.5):return np.clip(x/w+.5,0,1)
def grow(m,r):return aa(sdf(m)+r)
def warp(m,fx,fy):return cv2.remap(m.astype('f4'),fx.astype('f4'),fy.astype('f4'),cv2.INTER_CUBIC).clip(0,1)
def inflate(m,k=.5):
    """Poisson şişirme: zar gibi pürüzsüz hacim"""
    s=3;b=cv2.resize(m,(W//s,H//s),interpolation=cv2.INTER_AREA)>.5;ys,xs=np.where(b);n=len(ys);I=-np.ones(b.shape,int);I[ys,xs]=np.arange(n);P=np.pad(I,1,constant_values=-1);R=[];C=[]
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
        q=P[ys+1+dy,xs+1+dx];g=q>=0;R.append(np.arange(n)[g]);C.append(q[g])
    R=np.concatenate(R);C=np.concatenate(C);A=sp.csc_matrix((-np.ones(len(R)),(R,C)),(n,n))+4*sp.eye(n,format='csc');u=sl.spsolve(A,np.ones(n));o=np.zeros(b.shape,'f4');o[ys,xs]=u*s*s*4
    o=cv2.resize(o,(W,H),interpolation=cv2.INTER_CUBIC).clip(0);d=np.clip(sdf(m),0,None);return np.sqrt(o*np.clip(d/8,0,1)**.5)
def normal(h,k=1.):
    gy,gx=np.gradient(h*k);n=np.stack([-gx,-gy,np.ones_like(h)],-1);return n/np.linalg.norm(n,axis=-1,keepdims=True)
def chrome(n,seed=0,wob=.10,rot=0.):
    """stüdyo yansıması: koyu oda, ufuk çizgisi, şerit ışıklar"""
    nx,ny,nz=n[...,0],n[...,1],n[...,2];rx=2*nz*nx;ry=2*nz*ny;rz=2*nz*nz-1
    a=np.radians(rot);rx,ry=rx*np.cos(a)-ry*np.sin(a),rx*np.sin(a)+ry*np.cos(a)
    v=-ry+.30*rx+wob*np.sin(rx*5+1.3)+wob*.6*np.sin(rx*11+X/330)+.05*np.sin(Y/260);u=rx+.08*np.sin(ry*7)
    sky=np.interp(v,[-1.1,-.85,-.55,-.32,-.18,-.05,.0,.03,.12,.30,.42,.55,.62,.80,.92,1.1],[.10,.55,.16,.06,.03,.02,.03,.95,.80,.42,.22,.12,.88,1.0,.30,.08])
    st=np.exp(-((u-.52)/.07)**2)*.8+np.exp(-((u+.66)/.10)**2)*.7+np.exp(-((u+.22)/.025)**2)*.35
    e=np.clip(sky+st*(.35+.65*(rz>-.2)),0,1.25);return e
def spec(n,l,p):l=np.array(l,'f4');l/=np.linalg.norm(l);hv=l+np.array([0,0,1],'f4');hv/=np.linalg.norm(hv);return np.clip(n@hv,0,1)**p
def over(im,c,a):return im*(1-a[...,None])+c*a[...,None]
def black(seed=0,base='#0B0B0C',tex=.10,glow=0):
    n=noise(2,seed)*.5+noise(5,seed+1)*.4+noise(60,seed+2,3)*.5;return np.clip(hx(base)*(1+tex*n)[...,None],0,1)
def worn(seed=0,k=0.,ax=5.,sc=7):
    """1: boya duruyor, 0: dökülmüş. dikey lifli aşınma, k arttıkça çok"""
    big=noise(230,seed,3);f=noise(sc,seed+1,3,ax)*.75+noise(3,seed+2,1,ax*1.4)*.4+noise(26,seed+5,2,2)*.35;return aa((1.95-k-f-big*.62)*3.2,1.)
def vor(sc,seed,wob=1.):
    r=np.random.default_rng(seed);n=int(W*H/sc**2);q=r.uniform((-sc,-sc),(W+sc,H+sc),(n,2));wx=(noise(sc*.55,seed+3,3)*.10+noise(sc*2,seed+4)*.12)*sc*wob;wy=(noise(sc*.55,seed+5,3)*.10+noise(sc*2,seed+6)*.12)*sc*wob
    D,I=cKDTree(q).query(np.c_[(X+wx).ravel(),(Y+wy).ravel()],2,workers=4);g=q[I[:,0]]-q[I[:,1]];return ((D[:,1]**2-D[:,0]**2)/(2*np.hypot(*g.T)+1e-6)).reshape(H,W).astype('f4'),I[:,0].reshape(H,W)
def crackp(seed=0,k=1.):
    """çatlamış serigrafi: (kalan boya 0..1, ışık çarpanı)"""
    a,i=vor(74,seed);b,j=vor(27,seed+20);z=noise(260,seed+9,3);w1=(1.5+1.5*z+.9*noise(40,seed+7,2)).clip(-1,6)*k;w2=(.3+1.25*z+.7*noise(30,seed+8,2)).clip(-1,3)*k;o=aa(a-w1,1.6)*aa(b-w2,1.6)
    r=np.random.default_rng(seed+4);fl=r.random(j.max()+1)[j];o*=1-aa((fl<np.clip(.05*z+.012,0,.12))*2.-1)
    h=np.minimum(np.clip(a,0,9),9)*.55+np.minimum(np.clip(b,0,5),5)*.5;h=gf(h*o,1.);gy,gx=np.gradient(h);return o,np.clip(1+(-gx*.6-gy*.8)*-.55*-1+.04*noise(3,seed+11)+(r.random(j.max()+1)[j]-.5)*.13,.35,1.5)
def save(im,n,gr=.018,vg=.0):
    im=np.clip(im,0,1);im=im+np.random.default_rng(1).normal(0,gr,(H,W,1)).astype('f4')*(.35+im.mean(-1,keepdims=True)*.65);o=os.environ.get('CIK','./');os.makedirs(o,exist_ok=True)
    a=cv2.resize(np.clip(im,0,1),(2000,2500),interpolation=cv2.INTER_AREA);Image.fromarray((a*255+.5).astype('u1')).save(f'{o}/{n}.jpg',quality=94,subsampling=0)
