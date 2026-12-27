import sys
import cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFilter
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import binary_fill_holes,gaussian_filter1d
N='/tmp/claude-0/s/897023815289/scratchpad/n/'
G=lambda a,s: cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
def load(n,k):
    im=np.asarray(Image.open(N+n+'.png')); a=im[...,3]
    c=cv2.morphologyEx(a,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))
    inn=cv2.erode((c>200).astype('u1'),np.ones((5,5))); a=np.where(inn>0,np.maximum(a,c),a)
    return im[...,:3].astype(np.float32),np.clip((a.astype(np.float32)-70)/150,0,1)
def poly(sh,pts,b=1.3):
    m=Image.new('L',(sh[1],sh[0]),0); ImageDraw.Draw(m).polygon([tuple(p) for p in pts],fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(b)),np.float32)/255
def T(p,x0,y0,oy,k): return [(x0+x/k,y0+(y-oy)/k) for x,y in p]
def smooth(p):
    f=PchipInterpolator([q[0] for q in p],[q[1] for q in p]); xs=np.linspace(p[0][0],p[-1][0],200); return [(x,float(f(x))) for x in xs]
def shirt(n,neck,hem,body,sag,drop,arc,sc):
    """yalnız geometri düzeltme + ışık dengeleme; baskı ve kumaş gerçek fotoğraftan"""
    rgb,a=load(n,31); H,W=a.shape; nk=[(x,y+drop*sc) for x,y in smooth(neck)]
    m=poly((H,W),[(0,H),(0,nk[0][1]-2)]+nk+[(W,nk[-1][1]-2),(W,H)])*np.clip((G(poly((H,W),[(0,0),(0,hem[0][1])]+hem+[(W,hem[-1][1]),(W,0)]),7*sc)-.52)*5*sc+.5,0,1)
    al=a*m; al=np.clip((G(al,1.2)-.45)/.45,0,1)
    g=rgb.mean(-1)
    pr=np.clip((g-95)/60,0,1); kk=int(17*sc)|1; th=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(kk,kk)))
    area=G(cv2.dilate(((g>125)&(al>.5)).astype('u1'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(45*sc)|1,)*2)).astype(np.float32),6*sc)
    pr=np.maximum(pr,np.clip((th-11)/22,0,1)*area); near=cv2.dilate((g>85).astype('u1'),np.ones((9,9)))>0; near|=cv2.dilate((pr>.2).astype('u1'),np.ones((5,5)))>0; dark=(cv2.erode((al>.95).astype('u1'),np.ones((9,9)))>0)&~near
    # toz noktaları
    w=dark.astype(np.float32); s1=22*sc; low=G(g*w,s1)/np.maximum(G(w,s1),1e-3); big=G(g*w,170*sc)/np.maximum(G(w,170*sc),1e-3)
    det=g-low; det=np.where(dark,np.clip(det,-16,7),np.clip(det,-10,400)); det=np.where((al<.97)&(pr<.05),np.clip(det,-4,3),det)
    base=np.median(g[dark]); lit=big*0+base+ (low-base)*.80           # büyük lekeleri yumuşat, hacim kalsın
    out=lit+det*1.1
    nx0,nx1=nk[0][0],nk[-1][0]; nb=max(y for _,y in nk); yy0,xx0=np.mgrid[0:H,0:W]
    zone=((xx0>nx0-25*sc)&(xx0<nx1+25*sc)&(yy0<nb+45*sc)).astype(np.float32); pr=pr*(1-zone)
    zs=G(((xx0>nx0-150*sc)&(xx0<nx1+60*sc)&(yy0<nb+190*sc)).astype(np.float32),45*sc); out=out+np.clip(base-low,0,30)*.62*zs
    out=np.where(zone>0,np.minimum(out,base+20),out)
    cn,lab,stt,_=cv2.connectedComponentsWithStats(((g>low+14)&(al>.9)&(sag>0)).astype('u1')); small=np.isin(lab,[i for i in range(1,cn) if stt[i,4]<70*sc and max(stt[i,2],stt[i,3])<16*sc])
    sm=G(cv2.dilate(small.astype('u1'),np.ones((7,7))),1.2); far=1-(cv2.dilate(((g>95)&~small&(al>.5)).astype('u1'),np.ones((71,71)))>0); inb=(xx0>body[0][0]+70*sc)&(xx0<body[-1][0]-70*sc); far=np.where(inb|(yy0>nb+100*sc),far,0); sm=np.clip(sm*1.5,0,1)*far; pr=pr*(1-sm); out=out*(1-sm)+lit*sm
    k=np.clip(pr,0,1); out=out*(1-k)+np.clip(g*1.06,0,246)*k
    f=np.clip(out/255,0,1); f=np.where(pr<.5,(f**.90)*.93+.004,f)       # siyahı aç
    out=f*255; out=out+ (out-G(out,1.6))*.55
    rgb=np.dstack([out*1.0,out*1.0,out*1.012])
    if sag:
        x0,y0=nk[0]; x1,y1=nk[-1]; xs=np.linspace(x0,x1,200); t=(xs-x0)/(x1-x0); top=(1-t)*y0+t*y1+sag*sc*4*t*(1-t)
        b=poly((H,W),list(zip(xs,top))+[(x,y+7*sc) for x,y in nk[::-1]]); yy=np.arange(H)[:,None]; tf=np.interp(np.arange(W),xs,top)[None]
        d=np.clip((yy-tf)/(40*sc),0,1); col=(46-14*d+3*np.sin(np.arange(W)[None]*1.6/sc)*(d<.95)).astype(np.float32)
        o=al+b*(1-al); rgb=(rgb*al[...,None]+col[...,None]*(b*(1-al))[...,None])/np.maximum(o,1e-3)[...,None]; al=o
    # etek ucunu düzle
    bx=np.array([p[0] for p in body]); by=np.array([p[1] for p in body]); X=np.arange(W); hy=np.interp(X,bx,gaussian_filter1d(by,1) if len(by)>40 else by)
    u=(X-(bx[0]+bx[-1])/2)/((bx[-1]-bx[0])/2); ty=by.mean()+arc*sc*(.33-u**2); e=np.clip((1-np.abs(u))/.10,0,1); e=e*e*(3-2*e)
    s=gaussian_filter1d((ty-hy)*e*(np.abs(u)<1),4*sc); Y=np.arange(H)[:,None]; w=np.clip((Y-(hy[None]-650*sc))/(650*sc),0,1); w=w*w*(3-2*w)
    my=(Y-s[None]*w).astype(np.float32)
    # simetri ekseni
    A0=cv2.remap(al,np.repeat(X[None].astype(np.float32),H,0),my,cv2.INTER_LINEAR); on=A0>.5; rows=np.where(on.sum(1)>20)[0]
    L=np.array([on[r].argmax() for r in rows]); R=np.array([W-on[r][::-1].argmax() for r in rows]); cen=(L+R)/2.
    y_ok=int(max(nk[0][1],nk[-1][1])+14*sc); i=np.searchsorted(rows,y_ok); cen[:i]=cen[i]
    lastok=np.searchsorted(rows,min(hem[1][1],hem[-2][1])-12*sc); cen[lastok:]=cen[lastok-1]
    cen=gaussian_filter1d(cen,14*sc); C=np.interp(np.arange(H),rows,cen); c=float(np.median(cen))
    mx=(X[None]+(C-c)[:,None]).astype(np.float32); my2=cv2.remap(my,mx,np.repeat(Y.astype(np.float32),W,1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    rgb=cv2.remap(rgb.astype(np.float32),mx,my2,cv2.INTER_LANCZOS4); al=cv2.remap(al.astype(np.float32),mx,my2,cv2.INTER_LINEAR)
    ncx=(nk[0][0]+nk[-1][0])/2-(C[y_ok]-c)
    return np.clip(rgb,0,255),np.clip(al,0,1),dict(c=c,ncx=ncx,ntop=min(nk[0][1],nk[-1][1]),nk=[(x-(C[int(y)]-c),y) for x,y in nk])
def P(rgb,a): return Image.fromarray(np.dstack([np.clip(rgb,0,255),np.clip(a,0,1)*255]).astype('u1'))
on_hem=[(10,884),(20,885),(75,907),(150,916),(225,914),(293,901),(299,850),(296,740),(300,713),(340,712),(410,720),(470,731),(550,740),(650,728),(740,720),(800,718),(850,706),(920,701),(975,706),(1010,733),(1060,746),(1125,749),(1144,735),(1138,770),(1130,850),(1137,866),(1200,888),(1280,900),(1360,896),(1450,882)]
ar_hem=[(95,1784),(125,1786),(170,1787),(210,1767),(235,1744),(268,1737),(310,1770),(360,1803),(430,1838),(520,1860),(600,1866),(720,1864),(830,1860),(920,1850),(1000,1836),(1080,1818),(1150,1791),(1220,1743),(1280,1688),(1296,1678),(1310,1760),(1318,1785),(1370,1799),(1415,1790)]
dz_hem=[(5,661),(60,657),(130,651),(201,641),(203,600),(190,515),(215,510),(270,510),(330,521),(400,521),(460,515),(520,507),(570,497),(620,497),(660,512),(720,519),(790,523),(775,560),(768,610),(840,623),(900,628),(976,637)]
da_hem=[(5,1648),(20,1650),(50,1648),(90,1630),(125,1622),(127,1577),(140,1582),(200,1602),(270,1614),(350,1617),(430,1615),(500,1609),(570,1600),(650,1580),(700,1559),(745,1542),(755,1570),(770,1622),(800,1635),(860,1637),(885,1622)]
def sh_on():
    h=T(on_hem,340,2250,599,1.136); return shirt('on',T([(325,165),(345,215),(390,265),(460,315),(560,352),(660,371),(760,373),(880,357),(980,335),(1080,297),(1150,258),(1200,215),(1222,172)],740,680,0,2.679),h,h[8:23],22,5,16,1)
def sh_ar():
    h=T(ar_hem,260,1680,1618,1.531); return shirt('arka',T([(205,1360),(265,1367),(320,1389),(400,1416),(500,1434),(620,1438),(740,1430),(880,1414),(980,1395),(1060,1378),(1135,1366)],540,480,1063,3.409),h,h[5:20],0,2,30,.74)
def sh_dz():
    h=T(dz_hem,770,1650,403.6,1.052); return shirt('duz',T([(300,88),(310,115),(335,145),(380,168),(440,184),(520,191),(600,188),(680,173),(740,155),(790,125),(828,97)],1000,580,0,2.198),h,h[6:17],16,4,14,.72)
def sh_da():
    h=T(da_hem,700,1500,1338,.942); return shirt('duzarka',T([(100,878),(135,877),(170,886),(220,894),(280,897),(340,893),(400,884),(450,873),(480,873)],900,480,737,1.413),h,h[5:16],0,2,24,.74)
def head(front,sz=760):
    """soyut, yüzsüz mat manken başı: kullanıcı modeli değil, sıfırdan geometri"""
    r=np.linspace(-1.9,1.9,sz); x,y=np.meshgrid(r,r); z=np.full_like(x,2.2); hit=np.zeros_like(x,bool)
    def sd(x,y,z):
        yy=y+.55; t=np.clip((yy+1)/2,0,1); wx=.74-.13*t**2.2; wz=.90-.18*t**1.6; zz=z-(.10 if front else -.10)*(t-.3)
        k=np.sqrt((x/wx)**2+yy**2+(zz/wz)**2); d1=(k-1)*np.minimum(wx,.7)
        rad=.43+.06*np.clip((y-.55),0,2)**2; zc=z+(.12 if front else -.12); d2=np.maximum(np.sqrt(x**2+zc**2)-rad,-(y+.1))*.8
        h=np.clip(.5+.5*(d2-d1)/.10,0,1); return d2*(1-h)+d1*h-.10*h*(1-h)
    for _ in range(90):
        d=sd(x,y,z); z=np.where(hit,z,z-d*.75); hit|=np.abs(d)<.0015
    miss=z<-1.6; e=.004
    n=np.stack([sd(x+e,y,z)-sd(x-e,y,z),sd(x,y+e,z)-sd(x,y-e,z),sd(x,y,z+e)-sd(x,y,z-e)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
    def li(v,wrap):
        v=np.array(v)/np.linalg.norm(v); return np.clip((n@v+wrap)/(1+wrap),0,1)
    L=.52*li((-.6,-.6,.75),.45)+.24*li((.7,-.3,.6),.5)+.20*li((0,-1,.25),.6)+.10
    ao=1-.30*np.exp(-((y-.60)/.24)**2)*(np.abs(x)<.6); ao=G(ao,sz/60)
    c=np.clip(205*L*ao+2,0,235); a=(~miss).astype(np.float32); a=G(a,1.1)*(1); a=np.clip((a-.5)*2.2+.2,0,1)*(a>.4)
    c=c+np.random.default_rng(1).normal(0,1.0,c.shape)
    return np.dstack([c*1.0,c*.992,c*.98]),a
def jeans(n,ymax_skin):
    rgb,a=load(n,1); H,W=a.shape; b=a>.3
    f=binary_fill_holes(cv2.morphologyEx(b.astype('u1'),cv2.MORPH_CLOSE,np.ones((5,5)))); f[int(H*.3):int(H*.86)]=b[int(H*.3):int(H*.86)]
    a=np.maximum(a,G(cv2.erode(f.astype('u1'),np.ones((3,3))),.8)*f); a=np.clip((G(a,.8)-.4)/.5,0,1)
    q=int(H*.93); a[q:]=np.minimum(a[q:],cv2.morphologyEx(a[q-60:],cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,41)))[60:])
    sk=np.zeros((H,W),np.float32)
    if n=='buzarka':
        f0,fa=load('buz',1); R=lambda c,m:np.array([c[500:1200][m[500:1200]>.95].mean(0)])
        gain=R(f0,fa)/R(rgb,a); sh=(np.arange(H)[:,None]<1395)[...,None]; tag=((rgb[...,0]-rgb[...,2])>25)[...,None]; rgb=np.where(sh&~tag,rgb*(1+(gain-1)*.8),rgb)
    if ymax_skin:
        d=rgb[...,0]-rgb[...,2]; sk=(d>12).astype(np.float32); sk[ymax_skin:]=0; sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((5,5))); sk=cv2.morphologyEx(sk,cv2.MORPH_CLOSE,np.ones((13,13)));  sk=G(sk,1)
        l=rgb.mean(-1); m=np.median(l[sk>.9]); t=np.clip(150+(G(l,1.3)-m)*.80,40,215); g=np.dstack([t,t*.992,t*.98]); rgb=rgb*(1-sk[...,None])+g*sk[...,None]
    rgb=rgb+(rgb-np.dstack([G(rgb[...,i],1.2) for i in range(3)]))*.35
    return rgb,a,sk
def over(B,A,rgb,a):
    o=a+A*(1-a); B=(rgb*a[...,None]+B*(A*(1-a))[...,None])/np.maximum(o,1e-4)[...,None]; return B,o
def aff(rgb,a,s,tx,ty,W,H):
    M=np.float32([[s,0,tx],[0,s,ty]]); return cv2.warpAffine(rgb.astype(np.float32),M,(W,H),flags=cv2.INTER_CUBIC),np.clip(cv2.warpAffine(a.astype(np.float32),M,(W,H),flags=cv2.INTER_LINEAR),0,1)
def figure(sh,jn,front,crotch,cy,scale,hs,hy):
    rgb,al,i=sh; H,W=al.shape; H2=max(H+60,4620 if H>2500 and W<2200 else 3500); pad=lambda q:np.pad(q,((0,H2-H),(0,0))+((0,0),)*(q.ndim-2))
    rgb,al=pad(rgb),pad(al); jr,ja,sk=jeans(jn,430 if front else 0); cx=i['c']
    jr2,ja2=aff(jr,ja,scale,cx-crotch[0]*scale,cy-crotch[1]*scale,W,H2)
    # kol ve bel üstünü gizle: yalnızca gömleğin kapattığı yerin altı görünsün
    inside=np.zeros((H2,W),np.float32); cols=np.where((al>.5).any(0))[0]
    for c in cols: inside[H2-1-(al[::-1,c]>.5).argmax()-6:,c]=1
    ja2=ja2*np.where(np.arange(W)[None]<cols[0]+3,0,1)*np.where(np.arange(W)[None]>cols[-1]-3,0,1)*inside if False else ja2
    lo=int(max(H2-1-(al[::-1,c]>.5).argmax() for c in cols)); keep=np.maximum(inside,(np.arange(H2)[:,None]>lo-4).astype(np.float32)*np.ones((1,W),np.float32)); ja2=ja2*G(keep,1.0)
    # gömleğin kota düşen yumuşak gölgesi
    sd=np.roll(al,int(16),0); sd=G(sd,11)*.55; jr2=jr2*(1-sd[...,None]*.9)
    B,A=jr2,ja2
    hr,ha=head(front); s=hs/760; hr,ha=aff(hr,ha,s,i['ncx']-hs/2,hy-hs/2,W,H2)
    nk=i['nk']; 
    if front:  # boyun yakanın içinde: ön yaka çizgisinin üstünde görünür
        m=poly((H2,W),[(0,0),(0,nk[0][1]-3)]+[(nk[0][0]+6,nk[0][1])]+[(x,y) for x,y in nk[6:-6]]+[(nk[-1][0]-6,nk[-1][1]),(W,nk[-1][1]-3),(W,0)],1.0); B,A=over(B,A,rgb,al)
        cs=G(np.roll(m,int(-9),0),8); hr=hr*(.62+.38*cs[...,None]); B,A=over(B,A,hr,ha*m)
    else:
        B,A=over(B,A,hr,ha); B,A=over(B,A,rgb,al)
    im=P(B,A); return im.crop(Image.fromarray((A>.3).astype('u1')*255).getbbox())

cr=lambda t:P(t[0],t[1]).crop(Image.fromarray((t[1]>.3).astype('u1')*255).getbbox())
def job(k):
    cv2.setNumThreads(1)
    if k=='on': o={'on':cr(sh_on())}
    if k=='ar': o={'ar':cr(sh_ar())}
    if k=='F': d=sh_dz(); o={'F1':figure(d,'gri',True,(520,480),2087,1.244,745,488),'F2':figure(d,'buz',True,(514,469),2087,1.265,745,488)}
    if k=='F2n': o={'F2':figure(sh_on(),'buz',True,(514,469),2803,1.734,1021,555)}
    if k=='F3': o={'F3':figure(sh_ar(),'buzarka',False,(524,496),2112,1.225,757,402)}
    for n,q in o.items(): q.save(N+'x_'+n+'.png',compress_level=1)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p: p.map(job,sys.argv[1:] or ['on','ar','F','F3'])
