import os,sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
from scipy.spatial import cKDTree
N=int(os.environ.get('GEN',2000));M=int(os.environ.get('YUK',2000));FD=os.environ.get('FD',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../fontlar/'))
Y,X=np.mgrid[:M,:N].astype('f4')
def hx(h):h=h.lstrip('#');return np.array([int(h[i:i+2],16) for i in(0,2,4)],'f4')/255
def bg(c):return np.ones((M,N,3),'f4')*hx(c)
def rng(s):return np.random.default_rng(s)
def noise(sc,s=0,o=4):
    r=rng(s);Q=max(N,M);z=np.zeros((Q,Q),'f4');a=1
    for k in range(o):
        n=max(3,int(Q/sc*2**k)+3);z+=a*cv2.resize(r.normal(0,1,(min(n,Q),min(n,Q))).astype('f4'),(Q,Q),interpolation=cv2.INTER_CUBIC);a*=.5
    z=z[:M,:N];return z/z.std()
def glyph(s,font,size=600,track=0):
    F=ImageFont.truetype(FD+font+'.ttf',size);im=Image.new('L',(int(size*len(s)*1.6)+size*2,size*3));d=ImageDraw.Draw(im);x=size
    if track is None:d.text((x,size),s,font=F,fill=255)
    else:
        for i,c in enumerate(s):d.text((x,size),c,font=F,fill=255);x+=F.getlength(c)+track*size
    a=np.asarray(im);ys,xs=np.where(a>20);return a[ys.min():ys.max()+1,xs.min():xs.max()+1]
def place(g,x0,y0,x1,y1,fit=False,rot=0):
    w,h=x1-x0,y1-y0;gh,gw=g.shape
    if fit:
        k=min(w/gw,h/gh);nw,nh=int(gw*k),int(gh*k);x0+=(w-nw)//2;y0+=(h-nh)//2;w,h=nw,nh
    w,h=int(w),int(h);r=cv2.resize(g,(w,h),interpolation=cv2.INTER_AREA if gw>w else cv2.INTER_CUBIC);m=np.zeros((M,N),'u1')
    x0,y0=int(x0),int(y0);X0,Y0=max(x0,0),max(y0,0);X1,Y1=min(x0+w,N),min(y0+h,M);m[Y0:Y1,X0:X1]=r[Y0-y0:Y1-y0,X0-x0:X1-x0]
    if rot:m=cv2.warpAffine(m,cv2.getRotationMatrix2D((x0+w/2,y0+h/2),rot,1),(N,M),flags=cv2.INTER_CUBIC)
    return m.astype('f4')/255
def T(s,font,x0,y0,x1,y1,track=0,fit=False,rot=0):return place(glyph(s,font,600,track),x0,y0,x1,y1,fit,rot)
def sdf(m):b=m>.5;return (edt(b)-edt(~b)).astype('f4')          # içeride +
def aa(d,w=1.2):return np.clip(d/w+.5,0,1)
def mix(a,c,m):
    c=hx(c) if isinstance(c,str) else c
    return a*(1-m[...,None])+c*m[...,None]
def remap(m,mx,my):return cv2.remap(m.astype('f4'),mx.astype('f4'),my.astype('f4'),cv2.INTER_LINEAR)
def light(h,az=-45,el=45,k=1.):
    gy,gx=np.gradient(h*k);n=np.stack([-gx,-gy,np.ones_like(gx)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)
    a,e=np.radians(az),np.radians(el);L=np.array([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)]);return np.clip((n*L).sum(-1),0,1),n
def shadow(m,dx,dy,b):return gf(np.roll(m,(dy,dx),(0,1)),b)
def bez(p,n=80):
    p=np.array(p,float);t=np.linspace(0,1,n)[:,None]
    if len(p)==2:return p[0]*(1-t)+p[1]*t
    if len(p)==3:return (1-t)**2*p[0]+2*t*(1-t)*p[1]+t*t*p[2]
    return (1-t)**3*p[0]+3*t*(1-t)**2*p[1]+3*t*t*(1-t)*p[2]+t**3*p[3]
def poly(m,p):cv2.fillPoly(m,[np.round(np.asarray(p)*16).astype(np.int32)],255,shift=4,lineType=cv2.LINE_AA)
def blade(m,p,w,peak=.4,sharp=1.,n=120):
    c=bez(p,n);d=np.gradient(c,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;t=np.linspace(0,1,n)
    W=np.where(t<peak,t/peak,(1-t)/(1-peak));W=np.sin(W*np.pi/2)**sharp*w/2;Nn=np.c_[-d[:,1],d[:,0]]
    poly(m,np.r_[c+Nn*W[:,None],(c-Nn*W[:,None])[::-1]])
def satin(m,col,ang=60,pitch=9,seed=0,h=16):
    """saten nakış: iplik yönü, kabarıklık, tel tel ton"""
    a=np.radians(ang);u=X*np.cos(a)+Y*np.sin(a)+noise(260,seed,2)*3;i=np.floor(u/pitch);f=u/pitch-i
    d=sdf(m);H=np.sqrt(np.clip(1-(1-np.clip(d/h,0,1))**2,0,1));r=rng(seed).uniform(.86,1.1,8000);v=r[(i.astype(int))%8000]
    l,_=light(gf(H,1.5)*h,k=1.3);thr=.62+.5*np.sin(np.pi*f)**.7;s=thr*v*(.35+.95*l);sp=np.clip(l-.78,0,1)*2.2*np.sin(np.pi*f)
    e=noise(14,seed+5,1)*.8;return np.clip(hx(col)*s[...,None]+sp[...,None]*.5,0,1),aa(d+e,2)
def cloth(c,seed=0,s=7,k=.10):
    w=np.sin((X+Y)*2*np.pi/(s*2))*.6+np.sin((X-Y*.2)*2*np.pi/s)*.4;return np.clip(bg(c)*(1+k*w+.05*noise(9,seed,2)+.03*noise(400,seed+1,3))[...,None],0,1)
def envelope(g,top,bot,x0,x1,wob=None):
    """harf görselini üst/alt eğri arasına doldurur"""
    gh,gw=g.shape;xs=X+(wob if wob is not None else 0);u=(xs-x0)/(x1-x0);t,b=top(u),bot(u);v=(Y-t)/(b-t+1e-6)
    m=cv2.remap(g.astype('f4')/255,(u*(gw-1)).astype('f4'),(v*(gh-1)).astype('f4'),cv2.INTER_LINEAR,borderValue=0);return m
def row(s,font,gap=26,w=300,h=700,ws=None):
    """her harf eşit yükseklikte ayrı ayrı esnetilir"""
    P=[];
    for i,c in enumerate(s):
        g=glyph(c,font);P+= [cv2.resize(g,(int(w*(ws or {}).get(c,1)),h),interpolation=cv2.INTER_AREA),np.zeros((h,gap),'u1')]
    return np.concatenate(P[:-1],1)
def save(im,n,grain=.012):
    im=cv2.resize(np.clip(im,0,1).astype('f4'),(1000,1000),interpolation=cv2.INTER_AREA)
    im=im+rng(9).normal(0,grain,(1000,1000,1)) if grain else im
    Image.fromarray((np.clip(im,0,1)*255).astype('u1')).save(f'kare/{n}.png')
def run(g):
    from multiprocessing import Pool
    import re
    w=[k for k in g if re.match(r't\d\d',k)];a=sys.argv[1:]
    if a:w=[k for k in w if k[1:3] in a]
    with Pool(min(4,len(w))) as p:
        for k,r in [(k,p.apply_async(g[k])) for k in w]:
            try:r.get();print(k,'ok')
            except Exception as e:print(k,'HATA',repr(e))
