import sys,glob,os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, label
from concurrent.futures import ProcessPoolExecutor
S=sys.argv[1]; W,H=1920,2400
def comp(k):
    im=np.asarray(Image.open(f'{S}/cut/{k}.png')).astype(np.float32)/255
    a=im[...,3].copy()
    a[a<.04]=0
    l,n=label(a>.3); 
    if n:
        sz=np.bincount(l.ravel()); sz[0]=0; big=np.isin(l,np.where(sz>.02*sz.max())[0]); a*=(gf(big.astype(np.float32),6)>.02)
    ys,xs=np.where(a>.5); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    p=12; y0=max(0,y0-p);x0=max(0,x0-p);y1=min(a.shape[0],y1+p);x1=min(a.shape[1],x1+p)
    cut=np.dstack([im[...,:3],a])[y0:y1,x0:x1]
    s=min(1.5,2110/cut.shape[0],1700/cut.shape[1])
    if s!=1:
        pm=cut.copy(); pm[...,:3]*=pm[...,3:]
        ch=[np.asarray(Image.fromarray(pm[...,c]).resize((round(cut.shape[1]*s),round(cut.shape[0]*s)),Image.LANCZOS)) for c in range(4)]
        pm=np.dstack(ch).clip(0,1)
    else: pm=cut.copy(); pm[...,:3]*=pm[...,3:]
    h,w=pm.shape[:2]; X=(W-w)//2; Y=H-150-h
    # fon: kesintisiz beyaz stüdyo fonu
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    bg=.972-.022*np.clip((yy-H*.72)/(H*.28),0,1)**1.3-.018*(((xx-W*.45)/W)**2+((yy-H*.4)/H)**2)*2
    A=np.zeros((H,W),np.float32); A[Y:Y+h,X:X+w]=pm[...,3]
    # her sütunun yere değen noktası
    M=A>.5; bot=np.where(M.any(0),H-1-M[::-1].argmax(0),0); base=bot.max()
    c=np.zeros_like(A)
    for x in np.where(bot>base-.075*h)[0]: c[max(0,bot[x]-14):bot[x]+5,x]=1
    sh=.55*gf(c,(5,7))+.55*gf(c,(16,30))+.9*gf(c,(38,110))
    bg=bg*(1-np.clip(sh,0,.62))
    rng=np.random.default_rng(1); bg=bg+rng.normal(0,.0025,bg.shape)
    out=np.dstack([bg,bg*.998,bg*.993])
    P=np.zeros((H,W,3),np.float32); P[Y:Y+h,X:X+w]=pm[...,:3]
    out=out*(1-A[...,None])+P
    Image.fromarray((out.clip(0,1)*255+.5).astype('uint8')).save(f'{S}/out/{k}.jpg',quality=95,subsampling=0)
    return k,round(s,3)
if __name__=='__main__':
    ks=[os.path.basename(f)[:-4] for f in sorted(glob.glob(S+'/cut/*.png'))]
    if len(sys.argv)>2: ks=sys.argv[2].split(',')
    with ProcessPoolExecutor(3) as e: print(list(e.map(comp,ks)))
    t=[Image.open(f'{S}/out/{k}.jpg').resize((480,600),Image.LANCZOS) for k in ks]
    n=(len(t)+3)//4; W2=Image.new('RGB',(4*480,n*600))
    for i,x in enumerate(t): W2.paste(x,(i%4*480,i//4*600))
    W2.save(S+'/img/out.jpg',quality=90)
