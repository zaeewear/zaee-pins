# Katalog altyapısı: kumaş, nakış, baskı, yazı. 1600x2000
import os,sys
os.environ.setdefault('GEN','1600');os.environ.setdefault('YUK','2000')
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../araclar'))
import lib
from lib import *
from scipy.ndimage import map_coordinates
FF=[lib.FD,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../fontlar/katalog/')]
def fpath(f):
    for d in FF:
        if os.path.exists(d+f+'.ttf'):return d+f+'.ttf'
    raise FileNotFoundError(f)
def glyph(s,font,size=600,track=0,wght=None):
    F=ImageFont.truetype(fpath(font),size)
    if wght:
        try:F.set_variation_by_axes([wght] if not isinstance(wght,(list,tuple)) else list(wght))
        except Exception:pass
    L=int(F.getlength(s)+abs(track or 0)*size*len(s)+size*3);im=Image.new('L',(L,size*4));d=ImageDraw.Draw(im);x=size*1.4
    if track is None:d.text((x,size*1.3),s,font=F,fill=255)
    else:
        for c in s:d.text((x,size*1.3),c,font=F,fill=255);x+=F.getlength(c)+track*size
    a=np.asarray(im);ys,xs=np.where(a>20);return a[ys.min():ys.max()+1,xs.min():xs.max()+1]
def tx(s,font,x0,y0,x1,y1,track=0,fit=True,rot=0,wght=None,size=600):return place(glyph(s,font,size,track,wght),x0,y0,x1,y1,fit,rot)
def each(s,font,gap=20,w=300,h=700,ws=None):
    P=[]
    for i,c in enumerate(s):P+=[cv2.resize(glyph(c,font),(int(w*(ws or {}).get(c,1)),h),interpolation=cv2.INTER_AREA),np.zeros((h,gap),'u1')]
    return np.concatenate(P[:-1],1)
def arch(g,x0,x1,top,bot):return envelope(g,top,bot,x0,x1)
def circ(s,font,cx,cy,r,h,a0,a1,inside=False,track=0,ry=1.):
    """yazıyı yaya oturt; a derece, 0=üst, saat yönü. inside: alt yay, okunur"""
    g=glyph(s,font,400,track).astype('f4')/255;gh,gw=g.shape;a=np.degrees(np.arctan2(X-cx,-(Y-cy)/ry));R=np.hypot(X-cx,(Y-cy)/ry)
    if inside:a=np.degrees(np.arctan2(-(X-cx),(Y-cy)/ry));a=-a;u=1-(a-a0)/(a1-a0) if False else (a*-1-a0)/(a1-a0);u=(np.degrees(np.arctan2(X-cx,(Y-cy)/ry))-a0)/(a1-a0);v=(R-(r-h/2))/h
    else:u=(a-a0)/(a1-a0);v=1-(R-(r-h/2))/h
    return cv2.remap(g,(u*(gw-1)).astype('f4'),(v*(gh-1)).astype('f4'),cv2.INTER_LINEAR,borderValue=0)
def pg(P,hole=None):
    m=np.zeros((M,N),'u1');cv2.fillPoly(m,[np.round(np.array(p,float)*16).astype(np.int32) for p in ([P] if not hole else [P]+hole)],255,cv2.LINE_AA,4);return m/255.
def ln(P,w,close=False):
    m=np.zeros((M,N),'u1');cv2.polylines(m,[np.round(np.array(P,float)*16).astype(np.int32)],close,255,max(1,int(round(w))),cv2.LINE_AA,4);return m/255.
def disk(cx,cy,r,ry=None):ry=ry or r;return aa((1-np.hypot((X-cx)/r,(Y-cy)/ry))*min(r,ry))
def rect(x0,y0,x1,y1,r=0):
    qx=np.abs(X-(x0+x1)/2)-(x1-x0)/2+r;qy=np.abs(Y-(y0+y1)/2)-(y1-y0)/2+r
    return aa(-(np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r))
def rotm(m,a,cx=None,cy=None,s=1.):return cv2.warpAffine(m.astype('f4'),cv2.getRotationMatrix2D((cx or N/2,cy or M/2),a,s),(N,M),flags=cv2.INTER_CUBIC).clip(0,1)
def grow(m,w):return aa(sdf(m)+w)
def band(m,a,b):d=sdf(m);return aa(d-a)*aa(b-d)
def drop(m,dx,dy,n=None):
    n=n or int(max(abs(dx),abs(dy)));o=m.copy()
    for i in range(1,n+1):o=np.maximum(o,np.roll(m,(int(round(dy*i/n)),int(round(dx*i/n))),(0,1)))
    return o
def arc(m,q=1.):
    """d: kenara uzaklık (+ iç), s: en yakın kenar noktasının yay uzunluğu (q'nun katına uyarlı)"""
    b=(m>.5);cs,_=cv2.findContours(b.astype('u1'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);sm=np.zeros((M,N),'f4');e=np.ones((M,N),bool);off=0
    for c in cs:
        c=c[:,0];f=c.astype('f4')
        if len(c)>30:f=np.c_[gf(f[:,0],3,mode='wrap'),gf(f[:,1],3,mode='wrap')]
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[f,f[:1]],axis=0).T))];k=max(1,round(L[-1]/q))*q/max(L[-1],1e-6);sm[c[:,1],c[:,0]]=L[:-1]*k+off;e[c[:,1],c[:,0]]=False;off+=round(L[-1]*k/q)*q+q*7
    D,(iy,ix)=edt(e,return_indices=True);return np.where(b,D,-D).astype('f4'),sm[iy,ix]
# ---- kumaşlar
def ground(k,c,seed=0,fold=.0):
    C=hx(c);n=noise(3,seed,1);w=noise(500,seed+1,3);t=1+.03*w
    if k=='jersey':
        p=7.;u=X/p;i=np.floor(u);f=u-i-.5;v=((Y+np.abs(f)*p*1.1)/8.)%1;t=t*(.86+.16*np.sin(np.pi*v)-.10*(np.abs(f)>.40)+.03*n)
    elif k=='twill':u=((X+Y*1.0)/9.)%1;t=t*(.84+.20*np.sin(np.pi*u)**.7+.035*n)*(1+.03*np.sin(X*2*np.pi/3.5))
    elif k=='denim':
        r=rng(seed);a=r.normal(0,1,N);b=r.normal(0,1,M);u=((X*1.0-Y*.9)/7.)%1;wt=(u<.34)*1.;wt=gf(wt,.7);t=t*(.80+.10*a[None,:]*.7+.05*n);C=hx(c);o=C*t[...,None]+(hx('#C9D0D6')*.55*(wt*(.7+.18*b[:,None]+.12*n))[...,None]);return np.clip(o*(1+.10*noise(260,seed+5,3))[...,None],0,1)
    elif k=='canvas':
        p=9.;x=X/p+.05*noise(120,seed,2);y=Y/p+.05*noise(120,seed+3,2);i,j=np.floor(x),np.floor(y);u,v=x-i,y-j;o=(i+j)%2<.5;h=np.where(o,np.sin(np.pi*u)**.6,np.sin(np.pi*v)**.6);r=rng(seed);a=r.normal(0,1,4000);t=t*(.74+.28*h+.05*np.where(o,a[i.astype(int)],a[j.astype(int)+2000]))
    elif k=='fleece':t=t*(1+.07*noise(5,seed,2)+.04*noise(12,seed+2,2)+.015*noise(40,seed+3,2))*.92
    elif k=='felt':t=t*(1+.05*n+.035*noise(8,seed+2,2)+.012*noise(30,seed+3,2))*.95
    elif k=='cord':
        p=30.;u=((X+2*noise(300,seed,2))/p)%1;h=np.sin(np.pi*u)**.55;t=t*(.30+.80*h)*(1+.10*noise(4,seed,2)*h)
    elif k=='velvet':t=t*(.90+.13*gf(noise(260,seed+4,2),14)+.05*n)
    elif k=='mesh':
        p=26.;x=X/p;y=Y/(p*.62);j=np.floor(y);x=x+(j%2)*.5;u=x-np.floor(x)-.5;v=y-j-.5;h=np.hypot(u*1.15,v*.9);t=t*(1-.62*aa((.27-h)*p,3)+.10*aa((.40-h)*p,6)+.03*n)
    elif k=='nylon':
        p=5.;t=t*(.93+.05*np.sin(X*2*np.pi/p)*np.sin(Y*2*np.pi/p));g=80.;t=t*(1+.16*((X%g<4)|(Y%g<4)));f=gf(noise(420,seed+7,2),16);l,_=light(f*22,-40,50);t=t*(.55+.64*l)
    elif k=='paper':t=t*(1+.018*n+.02*noise(22,seed+3,3))
    elif k=='leather':
        r=rng(seed);q=r.uniform((0,0),(N,M),(26000,2));D,_=cKDTree(q).query(np.c_[X.ravel(),Y.ravel()],2,workers=4);h=np.clip((D[:,1]-D[:,0]).reshape(M,N)/5,0,1);l,_=light(gf(h,1.)*3.4,-42,48);t=t*(.32+.92*l)
    elif k=='towel':
        r=rng(seed);q=r.uniform((0,0),(N,M),(60000,2));D,I=cKDTree(q).query(np.c_[X.ravel(),Y.ravel()],1,workers=4);h=np.exp(-(D.reshape(M,N)/4.6)**2);l,_=light(gf(h,.8)*7,-42,48);t=t*(.40+.82*l)*r.normal(1,.05,60000)[I].reshape(M,N)
    elif k=='waffle':
        g=34.;u,v=np.abs((X/g)%1-.5)*2,np.abs((Y/g)%1-.5)*2;h=np.maximum(u,v)**3;l,_=light(gf(h,2)*13,-42,48);t=t*(.35+.85*l)*(1+.05*np.sin(X*2)+.04*n)
    elif k=='satin':
        f=gf(noise(760,seed+2,1),40);l,_=light(f*95,-42,42);t=t*(.36+1.05*l**1.6)*(1+.02*np.sin(X*2*np.pi/4)+.012*n)
    if fold:
        l,_=light(gf(noise(520,seed+9,2),24)*fold,-42,50);t=t*(.42+.76*l)
    return np.clip(C*t[...,None],0,1)
def lay(im,c,a,sh=0,z=6):
    """gölgeyle üst üste koy; sh 0-1"""
    if sh:im=im*(1-(sh*.75*shadow(a,int(z*.8),int(z*1.3),z)+sh*.45*shadow(a,1,2,2))*(1-a*0))[...,None].clip(0,1)
    return mix(im,c if not isinstance(c,str) else hx(c)*np.ones((M,N,1),'f4'),a)
def shade(c,h,k=1.,amb=.34,dif=.92,sp=0.,pw=30):
    l,n=light(h,-42,46,k);C=hx(c) if isinstance(c,str) else c;o=C*(amb+dif*l)[...,None]
    if sp:
        v=np.array([np.sin(np.radians(-42))*.42,-np.cos(np.radians(-42))*.42,.8]);v/=np.linalg.norm(v);o=o+(np.clip((n*v).sum(-1),0,1)**pw*sp)[...,None]
    return np.clip(o,0,1)
# ---- nakış
def satin2(m,c,p=5.,w=None,h=9,seed=0,sheen=.42):
    """iplikler kenara dik; dönen ışıkla gerçek saten parlaklığı"""
    d,s=arc(m,p);r=rng(seed);e=noise(5,seed,1)*.7;a=aa(d+e,1.6);w=w or max(4.,np.percentile(d[d>0],96) if (d>0).any() else 9.)
    gd=gf(np.where(d>0,d,0),2.2);gy,gx=np.gradient(gd);an=np.arctan2(gy,gx);i=np.floor(s/p);f=s/p-i;v=r.normal(1,.065,20011)[i.astype(int)%20011]
    q=np.clip(d/w,0,1);H=np.sqrt(np.clip(1-(1-q)**2,0,1));l,_=light(gf(H,1.4)*h,-42,46);an_=np.cos(2*(an-np.radians(48)))*.5+.5
    t=(.50+.50*np.sin(np.pi*f)**.7)*v*(.30+.70*l+.36*an_);C=hx(c) if isinstance(c,str) else c
    return np.clip(C*t[...,None]+(sheen*an_**3*np.sin(np.pi*f)*l)[...,None]*(.5+.5*C),0,1),a
def tatami(m,c,ang=20,p=4.6,L=46,seed=0):
    """dolgu nakış: tuğla dizili kısa dikişler"""
    a=np.radians(ang);x=X+noise(160,seed,2)*2;y=Y+noise(160,seed+1,2)*2;u=x*np.cos(a)+y*np.sin(a);v=-x*np.sin(a)+y*np.cos(a);j=np.floor(v/p);f=v/p-j;o=(j%4)*.25+rng(seed).uniform(-.04,.04,9000)[j.astype(int)%9000];k=u/L+o;g=k-np.floor(k)
    r=rng(seed+3).normal(1,.06,9973)[(j.astype(int)*31+np.floor(k).astype(int)*17)%9973];e=np.clip(np.minimum(g,1-g)*L/4,0,1);t=(.55+.48*np.sin(np.pi*f)**.7)*r*(.66+.34*e);d=sdf(m);l,_=light(gf(np.sqrt(np.clip(d/7,0,1)),1.5)*6);C=hx(c) if isinstance(c,str) else c
    return np.clip(C*(t*(.40+.88*l))[...,None],0,1),aa(d+noise(5,seed,1)*.8,1.6)
def chain(m,c,p=15.,L=19.,seed=0,rows=99):
    """zincir işi: kenarı izleyen halka sıraları"""
    d,s=arc(m,L);j=np.floor(d/p);v=d/p-j-.5;k=s/L+j*.37;i=np.floor(k);u=k-i;w=.40*np.sin(np.pi*np.clip(u*.88+.12,0,1))**.6+.03;q=np.abs(np.abs(v)-w*.62);H=np.sqrt(np.clip(1-(q/.21)**2,0,1))
    r=rng(seed).normal(1,.05,9973)[(i.astype(int)*13+j.astype(int)*71)%9973];tw=.90+.10*np.sin((k*3+np.abs(v)*2.4)*2*np.pi);C=hx(c) if isinstance(c,str) else c
    l,_=light(H*6,-42,46);a=aa(d,1.5)*(j<rows);t=(.26+.86*l)*(.42+.62*H)*tw*r;return np.clip(C*t[...,None],0,1),a
def merrow(m,w,c,p=7.,seed=0):
    """overlok kenar"""
    d,s=arc(m,p);z=s/p+d/w*.55;i=np.floor(z);f=z-i;b=aa(d+3)*aa(w-d);H=np.sqrt(np.clip(1-((d-w/2)/(w/2+2))**2,0,1));l,_=light(H*w*.55+np.sin(np.pi*f)*1.6,-42,46);C=hx(c)
    return np.clip(C*((.24+.92*l)*(.60+.42*np.sin(np.pi*f)**.6)*rng(seed).normal(1,.05,9973)[i.astype(int)%9973])[...,None],0,1),b
def run_(im,m,off,c,L=24,G=11,w=5.,sh=.7):
    """makine dikişi, kenardan off kadar içeride"""
    d,s=arc(m,L+G);o=(s%(L+G));x=np.clip(np.maximum(-o,o-L),0,None);q=np.hypot(d-off,x)/(w/2);a=aa((1-q)*w/2,1.2);im=im*(1-.38*np.exp(-((d-off)/(w*1.2))**2)*(1-a))[...,None];tw=.86+.16*np.sin((o+(d-off)*1.6)*2*np.pi/6.)
    return lay(im,np.clip(hx(c)*((.55+.55*np.sqrt(np.clip(1-q**2,0,1)))*tw)[...,None],0,1),a,sh,3)
def chenille(m,c,seed=0,p=13.,puff=26):
    r=rng(seed);d=sdf(m);n=int(N*M/(p*p*.62));q=r.uniform((0,0),(N,M),(n,2));ys,xs=np.where(d>-10);D,I=cKDTree(q).query(np.c_[xs,ys]+np.c_[noise(20,seed+1,2)[ys,xs],noise(20,seed+2,2)[ys,xs]]*2.4,1,workers=4);H=np.zeros((M,N),'f4');T_=np.ones((M,N),'f4');H[ys,xs]=np.exp(-(D/(p*.52))**2);T_[ys,xs]=r.normal(1,.06,n)[I]
    dx=X-0;an=np.zeros((M,N),'f4');an[ys,xs]=np.arctan2(ys-q[I,1],xs-q[I,0]);R=np.zeros((M,N),'f4');R[ys,xs]=D;fb=np.sin(R*2.1+an*2)*.5+noise(2.2,seed+5,1)*.38
    P=np.sqrt(np.clip(1-(1-np.clip(d/puff,0,1))**2,0,1));l,_=light(gf(H,1.1)*7+gf(fb,.6)*.9+P*puff*.75,-42,46);C=hx(c) if isinstance(c,str) else c
    return np.clip(C*(T_*(.36+.84*l)*(.62+.45*gf(H,1))*(1+.10*fb))[...,None],0,1),aa(d+noise(9,seed+8,2)*1.8,2.)
def felt(m,c,h=6,seed=0):
    d=sdf(m);l,_=light(np.sqrt(np.clip(d/h,0,1))*h*.8);return np.clip(ground('felt',c,seed)*(.42+.80*l)[...,None],0,1),aa(d+noise(4,seed,1)*.6)
# ---- baskı
def cells(sc,seed):
    r=rng(seed);q=r.uniform((0,0),(N,M),(int(N*M/sc/sc),2));P=np.c_[(X+noise(sc*.8,seed,2)*sc*.13).ravel(),(Y+noise(sc*.8,seed+1,2)*sc*.13).ravel()];D,_=cKDTree(q).query(P,2,workers=4);return (D[:,1]-D[:,0]).reshape(M,N).astype('f4')
def crack(m,seed=0,sc=36,k=1.):
    a=cells(sc,seed);b=cells(sc*.42,seed+3);w=np.clip(noise(260,seed+6,3)*.6+.6,0,2)*k;return m*aa(a-1.5*w)*np.maximum(aa(b-1.1*w),(w<.9)*1.)
def wear(m,seed=0,k=.5,sc=6,streak=0):
    n=noise(sc,seed,3)+.7*noise(190,seed+1,3)
    if streak:
        z=rng(seed+4).normal(0,1,(M//streak+2,N//3+2)).astype('f4');n=n*.55+1.0*cv2.resize(gf(z,(1.,.6)),(N,M),interpolation=cv2.INTER_CUBIC)*2.0
    return m*aa((np.quantile(n[::9,::9],1-k*.32)-n)*3,1.2)
def ink(im,m,c,t=.96,tex=.05,seed=0):
    """mürekkep: kumaş dokusunu biraz geçirir"""
    lum=im.mean(-1);g=lum/(gf(lum,14)+1e-4);C=hx(c) if isinstance(c,str) else c;return mix(im,np.clip(C*(1+(g-1)*.55+tex*.5*noise(3,seed+2,1))[...,None],0,1),m*t)
def dots(t,p=9.,ang=30):
    a=np.radians(ang);u=(X*np.cos(a)+Y*np.sin(a))/p;w=(-X*np.sin(a)+Y*np.cos(a))/p;q=(np.cos(2*np.pi*u)+np.cos(2*np.pi*w))/4+.5;return np.clip((t-q)*p*.55+.5,0,1)
def lines(t,p=9.,ang=0,wob=None):
    a=np.radians(ang);u=(-X*np.sin(a)+Y*np.cos(a)+(wob if wob is not None else 0))/p;return aa((np.clip(t,0,1)-np.abs(u%1-.5)*2)*p/2)
def puff(im,m,c,h=16,sh=.6,sp=.05,tex=.5,seed=0):
    d=sdf(m);H=np.sqrt(np.clip(1-(1-np.clip(d/h,0,1))**2,0,1))*h*.85+noise(5,seed,2)*tex*.35;return lay(im,shade(c,gf(H,1.2),1,.30,.90,sp,16),aa(d),sh,7)
def foil(im,m,c1,c2,seed=0):
    f=gf(noise(70,seed,4),1.5);l,n=light(f*24,-42,46);b=np.sin(f*2.4+X/330+Y/500)*.5+.5;t=np.clip(b*.75+(l-.6)*1.1,0,1)[...,None];return mix(im,np.clip(hx(c1)*(1-t)+hx(c2)*t+(np.clip(l-.86,0,1)*2.2)[...,None],0,1),m)
def stitchgrid(idx,pal,kind='cross',cw=16,ch=16,seed=0):
    """idx: (satır,sütun) renk numarası; cross | knit | gobelin | tuft"""
    h,w=idx.shape;ox=(N-w*cw)/2;oy=(M-h*ch)/2;x=(X-ox)/cw;y=(Y-oy)/ch
    if kind=='knit':x_=x-np.floor(x)-.5;y=y+np.abs(x_)*.95-.45
    i=np.floor(x).astype(int);j=np.floor(y).astype(int);u,v=x-np.floor(x),y-np.floor(y);ok=(i>=0)&(i<w)&(j>=0)&(j<h);k=idx[j.clip(0,h-1),i.clip(0,w-1)];C=np.array([hx(c) for c in pal])[k];r=rng(seed).normal(1,.05,9973)[(i*37+j*101)%9973]
    if kind=='cross':
        f=lambda q:np.sqrt(np.clip(1-(q/.23)**2,0,1));a,b=f((u-v)*.707),f((u+v-1)*.707);e=(np.maximum(np.abs(u-.5),np.abs(v-.5))<.49);H=np.maximum(a*.72,b)*e;tw=.88+.14*np.sin((np.where(b>0,u-v,u+v))*2*np.pi*3.2);l,_=light(H*5);t=(.24+.88*l)*(.45+.6*H)*tw;A=aa((H-.12)*8)
    elif kind=='knit':
        q=np.abs(np.abs(u-.5)-.24)/.25;H=np.sqrt(np.clip(1-q**2,0,1))*np.sin(np.pi*np.clip(v,0,1))**.28;l,_=light(H*6);t=(.30+.82*l)*(.40+.62*H)*(.93+.08*np.sin((v*2.5+np.abs(u-.5)*4)*2*np.pi));A=np.ones((M,N))
    elif kind=='gobelin':
        H=np.sin(np.pi*v)**.5*(.75+.25*np.sin(np.pi*u));l,_=light(H*4);t=(.34+.80*l)*(.55+.48*H)*(.95+.07*np.sin((u*3+v)*2*np.pi));A=np.ones((M,N))
    else:
        H=np.exp(-((u-.5)**2+(v-.5)**2)*7);l,_=light(gf(H,1)*8+noise(3,seed,1)*.5);t=(.38+.82*l)*(.6+.45*H)*(1+.06*noise(2.5,seed+1,1));A=np.ones((M,N))
    return np.clip(C*(t*r)[...,None],0,1),A*ok
def patch(im,m,c,w=20,edge=None,seed=0,kind='tatami',ang=0,z=9):
    """overlok kenarlı arma tabanı"""
    im=lay(im,c,grow(m,2),.95,z);t,a=tatami(m,c,ang,4.4,40,seed) if kind=='tatami' else felt(m,c,6,seed);im=mix(im,t,a);b,a=merrow(m,w,edge or c,6.5,seed);return mix(im,b,a)
def out(im,n,vg=.10,gr=.007):
    im=im*(1.03-vg*4*(((X-N/2)/N)**2+((Y-M*.48)/M)**2)*.5)[...,None]+rng(7).normal(0,gr,(M,N,1));d=os.environ.get('CIK','/tmp/claude-0/s/162512435947/scratchpad/kk/');os.makedirs(d,exist_ok=True);Image.fromarray((np.clip(im,0,1)*255).astype('u1')).save(f'{d}{n:03d}.jpg',quality=93)
def satin3(m,c,ang=8,p=5.,w=None,h=10,seed=0,sheen=.35):
    """geniş harfler: iplik sabit açıda gövdeyi boydan boya geçer"""
    a=np.radians(ang);x=X+noise(300,seed,2)*3;y=Y+noise(300,seed+1,2)*3;u=(-x*np.sin(a)+y*np.cos(a))/p;i=np.floor(u);f=u-i;d=sdf(m);r=rng(seed);v=r.normal(1,.06,9973)[i.astype(int)%9973];e=r.normal(0,1.1,9973)[i.astype(int)%9973]
    w=w or max(5.,np.percentile(d[d>0],97)*.8);q=np.clip(d/w,0,1);H=gf(np.sqrt(np.clip(1-(1-q)**2,0,1)),2.)*h*1.6;l,n=light(H,-42,46);t=n[...,0]*np.cos(a)+n[...,1]*np.sin(a);sp=np.exp(-((t+.16)/.17)**2)
    C=hx(c) if isinstance(c,str) else c;g=(.52+.48*np.sin(np.pi*f)**.7)*v;return np.clip(C*(g*(.30+.74*l+.22*sp))[...,None]+(sp*sheen*np.sin(np.pi*f)*.8)[...,None]*(.45+.55*C),0,1),aa(d+e,1.5)
def chenille(m,c,seed=0,p=19.,puff=30):
    """kenarı izleyen ilmek sıraları, tüylü"""
    q=9.;d,s=arc(gf(m,3)>.5,q);wx=noise(12,seed+1,2)*1.6;dd=d+wx+2;j=np.floor(dd/p);v=dd/p-j;k=s/q+j*.5+noise(14,seed+2,1)*.35;i=np.floor(k);u=k-i;r=rng(seed);T_=r.normal(1,.07,9973)[(i.astype(int)*13+j.astype(int)*71)%9973]
    R=np.sin(np.pi*v)**.6;L=np.sin(np.pi*u)**.5;fz=noise(2.4,seed+5,2)*.5+noise(5,seed+6,1)*.35;P=np.sqrt(np.clip(1-(1-np.clip(d/puff,0,1))**2,0,1))
    l,_=light(gf(R*6.5+R*L*2.6,.8)+fz*.34+P*13,-42,46);C=hx(c) if isinstance(c,str) else c;return np.clip(C*(T_*(.34+.80*l)*(.50+.52*R)*(.80+.24*L)*(1+.07*fz))[...,None],0,1),aa(sdf(m)+4+fz*1.6+noise(9,seed+8,2)*1.4,2.2)
def foil(im,m,c1,c2,seed=0,k=1.):
    """yaldız: geniş ışık bantları, ince buruşma"""
    f=noise(380,seed,2)*.8+noise(46,seed+1,3)*.10*k;b=np.sin(f*2.2+X/260+Y/420)*.5+.5;t=np.clip(b**1.3,0,1)[...,None];sp=np.exp(-((b-.93)/.07)**2);d=sdf(m);w=noise(3,seed+3,2);o=hx(c1)*(1-t)+hx(c2)*t+(sp*.30)[...,None];return mix(im,np.clip(o*(1+.02*w)[...,None],0,1),m*aa((2.35-w)*3))

D={}
def L(no,ad,tek,zem,hik,kul):
    def w(f):D[no]=dict(no=no,ad=ad,teknik=tek,zemin=zem,hikaye=hik,kullanim=kul,f=f);return f
    return w
def gtx(s,font,w,h,thr=.5,track=0,wght=None):
    g=glyph(s,font,400,track,wght);return (cv2.resize(g,(w,h),interpolation=cv2.INTER_AREA)/255.>thr)
def petal(cx,cy,r,a,w,k=.62):
    t=np.linspace(0,np.pi,40);u=(1-np.cos(t))/2;hw=np.sin(t)**.75*w*(1+.5*(u-k));c,s=np.cos(a),np.sin(a);p=np.r_[np.c_[u*r,hw],np.c_[u*r,-hw][::-1]];return np.c_[cx+p[:,0]*c-p[:,1]*s,cy+p[:,0]*s+p[:,1]*c]
def stroke(P,w0,w1=None,cl=False):
    """değişken kalınlıklı yumuşak çizgi"""
    P=np.array(P,float);k=len(P);t=np.linspace(0,k-1,60*k);from scipy.interpolate import CubicSpline as CS
    c=CS(np.arange(k),P)(t);m=np.zeros((M,N),'u1');w1=w0 if w1 is None else w1;u=t/(k-1);w=(w0+(w1-w0)*u) if not callable(w0) else w0(u)
    for q,r in zip(c,w):cv2.circle(m,(int(q[0]*16),int(q[1]*16)),max(1,int(r*8)),255,-1,cv2.LINE_AA,4)
    return m/255.
def go(mod):
    from multiprocessing import Pool
    w=[int(a) for a in sys.argv[1:]] or sorted(D);global _W
    import traceback
    with Pool(4,maxtasksperchild=6) as p:
        R=[(k,p.apply_async(_one,(k,))) for k in w]
        for k,r in R:
            e=r.get()
            if e:print(k,e)
def _one(k):
    import traceback
    try:out(D[k]['f'](),k)
    except Exception:return traceback.format_exc()[-420:]
def sheet(ks,o,c=5,w=380):
    d='/tmp/claude-0/s/162512435947/scratchpad/kk/';h=w*5//4;r=-(-len(ks)//c);S=Image.new('RGB',(c*(w+8),r*(h+8)))
    for i,k in enumerate(ks):
        f=f'{d}{k:03d}.jpg'
        if os.path.exists(f):S.paste(Image.open(f).resize((w,h),Image.LANCZOS),((i%c)*(w+8),(i//c)*(h+8)))
    S.save(o)
