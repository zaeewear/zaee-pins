"""Kullanıcının kendi videolarıyla. Önce cek.py ile b/ hazırlanır. python3 ben.py <ny klasörü> <logo> kare t1,t2,.. | parca i n   : 1080x1920, 30 fps, 15,6 sn, döngülü
Işık gibi yanan kelimeler modellerin ARKASINDA durur; her kelimede sahne değişir."""
import cv2,numpy as np,sys,os,subprocess
from PIL import Image,ImageDraw,ImageFont
NY,LOGO,MOD=sys.argv[1:4]; W,H,F,SURE=1080,1920,30,15.6; M=90; CW,CH=W+2*M,H+2*M
PIN=NY+'/m/pinyon.ttf'; INT='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
B=lambda a,s: cv2.GaussianBlur(a,(0,0),s)
def BB(a,s): # büyük bulanıklık, küçük ölçekte
    k=max(1,int(s/5)); b=cv2.resize(a,(a.shape[1]//k,a.shape[0]//k),interpolation=3); return cv2.resize(B(b,s/k),(a.shape[1],a.shape[0]),interpolation=1)
kl=lambda x:np.clip(x,0,1); sm=lambda t,a,b:(lambda x:x*x*(3-2*x))(float(kl((t-a)/(b-a))))
Y,X=np.mgrid[0:CH,0:CW].astype(np.float32); X-=M+W/2; Y-=M
GR=np.random.default_rng(3).normal(0,1,(CH//1,CW//1)).astype(np.float32); DOKU=BB(GR,40)*26+BB(GR,8)*4
def yazi(t,px,cx,y,ad=INT,iz=-.045,zemin=None):
    """maske; y = taban çizgisi. zemin=(üst y, üst genişlik oranı) ise yere yatırılır"""
    f=ImageFont.truetype(ad,px*2); im=Image.new('L',(CW*2,CH*2)); d=ImageDraw.Draw(im)
    if ad==PIN: d.text(((cx+M+W/2)*2,(y+M)*2),t,font=f,fill=255,anchor='ms',stroke_width=max(1,px//55),stroke_fill=255)
    else:
        w=[f.getlength(c)+iz*px*2 for c in t]; x=(cx+M+W/2)*2-(sum(w)-iz*px*2)/2
        for c,q in zip(t,w): d.text((x,(y+M)*2),c,font=f,fill=255,anchor='ls'); x+=q
    a=np.asarray(im.resize((CW,CH),Image.LANCZOS),np.float32)/255
    if zemin:
        ys,xs=np.where(a>.1); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); m=(x0+x1)/2; u,r=zemin; h=(x1-x0)/2
        a=cv2.warpPerspective(a,cv2.getPerspectiveTransform(np.float32([[x0,y0],[x1,y0],[x1,y1],[x0,y1]]),np.float32([[m-h*r,u+M],[m+h*r,u+M],[m+h*1.12,y+M],[m-h*1.12,y+M]])),(CW,CH),flags=cv2.INTER_AREA)
    return a
def yerlestir(a,w,cx,y):
    """görüntüyü genişlik w olacak biçimde tuvale koy (cx merkez, y üst)"""
    s=w/a.shape[1]; A=np.float32([[s,0,cx+M+W/2-w/2],[0,s,y+M]])
    if s<.6: k=s*1.0; a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); A[0,0]=A[1,1]=1
    return A,a
def oku(k,w,cx,y):
    c=cv2.imread(f'{NY}/k/{k}.png',-1).astype(np.float32)/255; A,c=yerlestir(c,w,cx,y); al=c[...,3:]
    c=cv2.warpAffine(np.dstack([c[...,:3]*al,al]),A,(CW,CH),flags=cv2.INTER_LINEAR); return c[...,:3],kl(c[...,3:])
class Foto:
    def __init__(s,k,w,cx,y,g=.5,ton=(1,1,1),gs=.95,ust=160,alt=160,metin=(),vin=.55,ustal=0):
        p=cv2.imread(f'{NY}/k/{k}.jpg').astype(np.float32)/255; h=p.shape[0]*w/p.shape[1]
        s.fg,s.al=oku(k,w,cx,y); q=cv2.imread(f'{NY}/k/{k}.png',-1)[...,3]; k8=4; sq=cv2.resize(p,None,fx=1/k8,fy=1/k8,interpolation=3); mq=cv2.dilate((cv2.resize(q,(sq.shape[1],sq.shape[0]))>12).astype(np.uint8)*255,np.ones((7,7)))
        ip=cv2.inpaint((kl(sq)*255).astype(np.uint8),mq,5,cv2.INPAINT_TELEA).astype(np.float32)/255; ip=cv2.resize(ip,(p.shape[1],p.shape[0]),interpolation=3); mm=B(cv2.resize(mq,(p.shape[1],p.shape[0])).astype(np.float32)/255,3)[...,None]; p=p*(1-mm)+ip*mm
        A,p=yerlestir(p,w,cx,y); b=cv2.warpAffine(p,A,(CW,CH),borderMode=cv2.BORDER_REPLICATE); ic=kl(np.minimum((Y-y)/60,(y+h-Y)/60))[...,None]; b=b*ic+BB(b,60)*(1-ic)
        b=b*g*np.array(ton[::-1],np.float32); s.f=kl(np.minimum((Y-(y-ust))/(ust+120),((y+h)-Y)/240))[...,None]; s.f=s.f*s.f*(3-2*s.f) if y>-60 or y+h<H+60 else np.ones_like(s.f)
        s.bg=b*(s.f*.94+.06); s.fg=s.fg*gs*s.f; s.al=s.al*(s.f if y+h<H+60 else 1)
        if ustal: s.al=s.al*(kl((Y-y-4)/210)**1.5)[...,None]; s.fg=s.fg*(kl((Y-y-4)/210)**1.5)[...,None]
        s.metin=metin; s.vin=vin; s.yans=0; s.wrap=1.
class Sahne:
    def __init__(s,k,w,cx,ayak,C,metin,gs=.8,ton=.16,uf=None,golge=True,alt_kes=None):
        q=cv2.imread(f'{NY}/k/{k}.png',-1); ys=np.where(q[...,3].max(1)>128)[0]; r=w/q.shape[1]; y=ayak-ys.max()*r
        s.fg,s.al=oku(k,w,cx,y); uf=uf or ayak-150; C=np.array(C[::-1],np.float32)
        d=np.exp(-((X/620)**2+((Y-uf+620)/760)**2)); koni=np.exp(-(X/(110+np.maximum(Y+100,0)*.20))**2)*np.exp(-np.maximum(Y,0)/900)
        duv=.03+.20*d+.34*koni; zem=.02+.62*np.exp(-((X/560)**2+((Y-ayak+30)/170)**2)); u=kl((Y-uf)/26)[...,None]
        b=(duv[...,None]*(1-u)+zem[...,None]*u)*(1+DOKU[...,None]*.05)*C*.62
        if golge:
            a=s.al[...,0]; g=cv2.warpAffine(a,np.float32([[1,0,0],[0,.10,(ayak+M)*.90+4]]),(CW,CH)); g=BB(g,16)*.75+B(g,6)*.25; b*=1-.85*kl(g*1.25)[...,None]
        s.bg=b; top=kl(1.05-(Y-(ayak-1250))/2600)[...,None]; s.fg=s.fg*gs*top*(1-ton+ton*C/C.max()*1.25); s.metin=metin; s.vin=.35; s.yans=uf; s.wrap=1.5; s.f=None
TC={}
def maske(m):
    k=id(m) if not isinstance(m,tuple) else repr(m)
    if k not in TC: TC[k]=yazi(*m[0],**m[1]) if isinstance(m,tuple) else m
    return TC[k]
def warp(a,z,dx=0,dy=0,cy=1000):
    c=(M+W/2,M+cy); return cv2.warpAffine(a,np.float32([[z,0,c[0]-z*c[0]-M+dx],[0,z,c[1]-z*c[1]-M+dy]]),(W,H),flags=cv2.INTER_LINEAR)
ONB={}
def ciz(n,u,t):
    """n. sahne, sahne içi süre u, film saati t"""
    S=SAHNE[n]()if n not in ONB else ONB[n]; ONB[n]=S
    if len(ONB)>2: ONB.pop(next(k for k in ONB if k!=n))
    if isinstance(S,Video): S.kare_(u)
    v=0 if n==0 else .06*np.exp(-u/.05); zs=zb=1+.02*u+v*.6; zt=1+.035*u+v*.8
    T=np.zeros((CH,CW),np.float32); C=np.zeros((CH,CW,3),np.float32); on=None
    for m in S.metin:
        t0,t1=m['t']; 
        if not t0-1e-4<=t<t1-1e-4: continue
        q=(t-t0)*F; par=1 if (n==0 or m.get('sabit')) else [.38,.72][int(q+.01)] if q<1.99 else 1.
        if m.get('yan'): par=[.75,.15,.9,.35][int(q+.01)] if q<3.99 else 1.
        a=maske(m['m'])*par
        r=np.array(m.get('c',(1,1,1))[::-1],np.float32); r=r if q>1.99 or 'c0' not in m else np.array(m['c0'][::-1],np.float32)
        if m.get('on'): on=a if on is None else np.maximum(on,a); onc=r
        C=np.where((a>T)[...,None],r,C); T=np.maximum(T,a)
    im=S.bg
    if T.max()>0:
        L=T[...,None]*C; is_=BB(L,26)*.5+BB(L,110)*.75+BB(L,300)*.9; im=im*(1+1.15*is_)+is_*.05
        if S.yans:
            f=int(S.yans+M); R=np.zeros_like(L); h=min(CH-f,f); R[f:f+h]=L[f-h:f][::-1]; im=im+BB(R,14)*.30*np.exp(-np.maximum(Y-S.yans,0)/190)[...,None]
        sg=warp(im.astype(np.float32),zb); Tw=warp(T,zt)[...,None]; Cw=warp(C,zt); doku=kl(.80+1.1*cv2.cvtColor(sg,cv2.COLOR_BGR2GRAY))[...,None]; im=sg*(1-Tw)+Cw*doku*Tw*1.0
    else: is_=np.zeros_like(S.bg); im=warp(im.astype(np.float32),zb)
    fg,al=warp(S.fg,zs),warp(S.al[...,0],zs)[...,None]
    ken=al*kl(1-B(al[...,0],11))[...,None]; im=im*(1-al)+fg*(1+.5*warp(is_,zt))+ken*warp(is_,zt)*.62*S.wrap
    if on is not None: o=warp(on,zt)[...,None]; im=im*(1-o)+onc*o*.97
    if hasattr(S,'ek'): im=S.ek(im,t,zb)
    hal=BB(np.maximum(im-.62,0),16)*.55+BB(np.maximum(im-.62,0),60)*.45; im=1-(1-kl(im))*(1-kl(hal))
    r=np.hypot((X[M:M+H,M:M+W])/W*1.05,(Y[M:M+H,M:M+W]-960)/H*1.15); return im*(1-S.vin*kl(r-.28)**1.3*1.6)[...,None]
class Dukkan:
    """Gerçek ZAEE tabelası: önce sönük, 6.6'da yanar"""
    def __init__(s):
        p=cv2.imread(f'{NY}/k/209.jpg').astype(np.float32)/255; w=1560; A,p=yerlestir(p,w,-182,330); b=cv2.warpAffine(p,A,(CW,CH),borderMode=cv2.BORDER_REPLICATE)
        ic=kl((Y-300)/60)[...,None]; b=b*ic+BB(b,60)*(1-ic); f=kl((Y+40)/420)*kl((1620-Y)/330); f=(f*f*(3-2*f))[...,None]
        g=b.min(2); m=kl((g-.50)/.22)*((Y>300+300)&(Y<300+900)&(abs(X)<530)); s.tab=m; yay=cv2.dilate(B(m,1),np.ones((9,9))); s.kap=BB(yay,5); s.b=b; s.f=f; s.bg=b*.34*f; s.sig=b*m[...,None]
        s.fg=np.zeros((CH,CW,3),np.float32); s.al=np.zeros((CH,CW,1),np.float32); s.vin=.5; s.yans=0; s.wrap=0
        k=dict(sabit=0); s.metin=[dict(t=(6.,6.12),m=(('the',150,-268,450),{})),dict(t=(6.12,6.25),m=(('the year',150,-88,450),{})),dict(t=(6.25,9),m=(('the year of',150,0,450),{})),dict(t=(7.,9),m=(('zaeegiyim.com.tr',46,0,1330),dict(ad=INT.replace('Bold','SemiBold'),iz=-.01)))]
        s.on=s.bg*(1-.0)+0; L=s.sig*1.0; i=BB(L,18)*.9+BB(L,70)*1.3+BB(L,240)*1.8; s.yan=b*.42*f*(1+3.2*i)+i*.10; s.yan=s.yan*(1-s.kap[...,None]*0)+kl(s.sig*1.7); s.son=s.bg*(1-.86*s.kap[...,None])
        s.bg=s.son
    def ek(s,im,t,z):
        q=(t-6.6)*F
        if q<-.01: return im
        g=[.75,.15,.9,.35][int(q+.01)] if q<3.99 else 1.; return im+np.maximum(warp(s.yan,z)-warp(s.bg,z),0)*g
def me(*a,**k): return (a,k)
def w_(t0,t1,m,**k): return dict(t=(t0,t1),m=m,**k)
class Video:
    """b/<ad>_rgb + _a; yakınlaştırma z, kaydırma dx,dy"""
    def __init__(s,ad,metin=(),g=.55,gs=1.,z=1.,dx=0,dy=0,ton=(1,1,1),vin=.5,ust=0,wrap=.6,logo=None,hiz=1.,ayna=0):
        def rd(n,pf,c): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{NY}/b/{ad}_{n}.mkv','-f','rawvideo','-pix_fmt',pf,'-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W,c)
        s.v,s.a=rd('rgb','bgr24',3),rd('a','gray',1)
        if ayna: s.v,s.a=s.v[:,:,::-1],s.a[:,:,::-1]
        s.A=np.float32([[z,0,M+W/2-z*W/2+dx],[0,z,M+H/2-z*H/2+dy]]); s.metin=list(metin); s.g=g*np.array(ton[::-1],np.float32); s.gs=gs; s.vin=vin; s.yans=0; s.wrap=wrap; s.hiz=hiz
        s.y0=M+H/2-z*H/2+dy; s.y1=s.y0+z*H; s.kare_(0)
        if logo:
            lw,ly,t0=logo; l=np.asarray(Image.open(LOGO).convert('RGB').convert('L').resize((lw*2,lw*2*253//1000),Image.LANCZOS),np.float32)/255; l=1-l if l[0,0]>.5 else l
            s.lg=np.zeros((CH,CW),np.float32); x=M+W//2-lw//2; l=cv2.resize(l,(lw,lw*253//1000),interpolation=cv2.INTER_AREA); s.lg[ly+M:ly+M+l.shape[0],x:x+lw]=l; s.metin.append(dict(t=(t0,99),m=s.lg,yan=1))
    def kare_(s,u):
        i=min(int(u*F*s.hiz+.01),len(s.v)-1); f=cv2.warpAffine(np.ascontiguousarray(s.v[i]).astype(np.float32)/255,s.A,(CW,CH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); a=cv2.warpAffine(np.ascontiguousarray(s.a[i]).astype(np.float32)/255,s.A,(CW,CH),borderMode=cv2.BORDER_REPLICATE)
        a=kl((a-.06)/.88); k=np.ones((CH,CW),np.float32)
        if s.y0>5: q=kl((Y+M-s.y0)/60)[...,None]; f=f*q+BB(f,60)*(1-q); k=kl((Y+M+60)/(s.y0+120)); k=k*k*(3-2*k)
        s.bg=f*s.g*k[...,None]; s.fg=f*a[...,None]*s.gs; s.al=a[...,None]
def me(*a,**k): return (a,k)
def w_(t0,t1,m,**k): return dict(t=(t0,t1),m=m,**k)
ZS=[0,1.12,2.10,3.10,4.06,4.85,5.35,5.95,6.65,7.20,7.80,8.87,9.80,10.75,11.70,12.45,13.45]
KR=dict(c=(1,.42,.36),c0=(1,.2,.15)); MV=dict(c=(.62,.90,1)); TR=dict(c=(1,.84,.58),c0=(.95,.45,.2))
SAHNE=[
 lambda:Video('a1',[w_(0,.37,me('new',520,0,430)),w_(.37,.63,me('year',470,0,400)),w_(.63,.87,me('new',520,0,430)),w_(.87,1.12,me('me',560,0,440))],g=.62),
 lambda:Video('a2',[w_(1.12,1.6,me('be',520,0,640)),w_(1.6,2.1,me('be',330,0,440)),w_(1.6,2.1,me('Different',305,-30,1480,ad=PIN),on=1)],g=.62),
 lambda:Video('a3',[w_(2.1,2.47,me('no',620,0,560)),w_(2.47,2.73,me('days',470,0,560)),w_(2.73,3.1,me('off',560,0,560))],g=.5),
 lambda:Video('a4',g=.95,z=1.4,dy=384,vin=.4),
 lambda:Video('a5',[w_(4.06,4.24,me('new',540,0,560)),w_(4.24,4.45,me('new year',262,0,560)),w_(4.45,4.6,me('new',540,0,560)),w_(4.6,4.85,me('me',620,0,560))],g=.6,gs=1.35),
 lambda:Video('a6',[w_(4.85,5.1,me('more',440,0,560)),w_(5.1,5.35,me('work',440,0,560))],g=.55),
 lambda:Video('a7',[w_(5.35,5.6,me('less',500,0,560)),w_(5.6,5.95,me('talk',500,0,560))],g=.5),
 lambda:Video('a8',[w_(5.95,6.25,me('made',400,0,1420),on=1),w_(6.25,6.65,me('by us',370,0,1420),on=1)],g=.8,gs=.95),
 lambda:Video('a9',g=.72,z=1.7,dy=272),
 lambda:Video('b1',g=.8,gs=.9),
 lambda:Video('b2',[w_(7.8,8.17,me('same',420,0,640)),w_(8.17,8.43,me('grind',400,0,640)),w_(8.43,8.67,me('new',540,0,640),**MV),w_(8.67,8.87,me('level',440,0,640),**MV)],g=.45,z=1.3,dx=60,dy=-60),
 lambda:Video('b3',[w_(8.87,9.3,me('stay',520,0,440)),w_(9.3,9.8,me('stay',520,0,440)),w_(9.3,9.8,me('Different',305,-30,1560,ad=PIN),on=1)],g=.7),
 lambda:Video('b4',[w_(9.8,10.2,me('keep',470,0,520)),w_(10.2,10.75,me('moving',300,0,500))],g=.3,gs=.95,z=1.45,dy=432),
 lambda:Video('b5',g=.55,gs=.82,ayna=1),
 lambda:Video('b6',[w_(11.7,12.,me('no',560,0,520)),w_(12.,12.45,me('limits',400,0,520))],g=.6),
 lambda:Video('b7',[w_(12.45,12.7,me('this',500,0,600),**TR),w_(12.7,12.95,me('is',560,0,600),**TR),w_(12.95,13.2,me('our',520,0,600),**TR),w_(13.2,13.45,me('year',500,0,560),**TR)],g=.62,gs=1.35),
 lambda:Video('b8',[w_(13.55,13.7,me('the',150,-268,410)),w_(13.7,13.85,me('the year',150,-88,410)),w_(13.85,99,me('the year of',150,0,410))],g=.5,logo=(860,505,14.2))]
def kare(t):
    n=max(i for i,z in enumerate(ZS) if z<=t+1e-4); im=ciz(n,t-ZS[n],t); g=sm(t,15.05,15.55)
    if g>0: im=im*(1-g)+ciz(0,0,0)*g
    r=np.random.default_rng(int(round(t*F))+7).normal(0,1,(H,W,1)).astype(np.float32); im=kl(im)+r*.011; return (kl(im)*255+.5).astype(np.uint8)
if MOD=='kare':
    I=[]
    for t in map(float,sys.argv[4].split(',')): a=cv2.resize(kare(t),(360,640),interpolation=3); cv2.putText(a,f'{t:.2f}',(6,18),0,.5,(0,255,255),1); I.append(a)
    n=8
    while len(I)%n: I.append(I[0]*0)
    cv2.imwrite(NY+'/on.jpg',np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,92])
elif MOD=='parca':
    i,n=int(sys.argv[4]),int(sys.argv[5]); T=int(SURE*F); a,b=T*i//n,T*(i+1)//n
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -qp 8 -preset veryfast -pix_fmt yuv444p {NY}/p{i}.mkv'.split(),stdin=subprocess.PIPE)
    for j in range(a,b): p.stdin.write(kare(j/F).tobytes())
    p.stdin.close(); p.wait()
