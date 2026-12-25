import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
CW,CH=720,900
WIDE=True;KN=.6;FL=.8;ALIM=19
WALL=np.array([160,143,127.])/255   # sicak tas
def load(k):
    i=cv2.imread(f'src/{k}.webp')[:,:,::-1].astype('f4')/255; m=cv2.imread(f'm/{k}.png',0).astype('f4')/255
    return i,m
def crop(a,x0,y0,w,cw=CW,ch=CH):
    H,W=a.shape[:2];pw=w*W;ph=pw*ch/cw
    M=np.array([[cw/pw,0,-x0*W*cw/pw],[0,ch/ph,-y0*H*ch/ph]],'f4')
    s=pw/cw
    if s>1.2: a=cv2.GaussianBlur(a,(0,0),0.42*s)
    return cv2.warpAffine(a,M,(cw,ch),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
def lum(i): return i@np.array([.2126,.7152,.0722],'f4')
def trouser(i,m,close=False):
    lab=cv2.cvtColor(np.clip(i,0,1).astype('f4'),cv2.COLOR_RGB2LAB);b=cv2.GaussianBlur(lab,(0,0),3)
    L,a,B=b[...,0],b[...,1],b[...,2];c=np.hypot(a,B)
    if close: t=np.clip((62-L)/8,0,1)*np.clip((ALIM-a)/3,0,1)*np.clip((ALIM+8-c)/4,0,1)*(m>.5)
    else: t=np.clip((44-L)/8,0,1)*np.clip((20-c)/5,0,1)*(m>.5)
    t=cv2.morphologyEx(t.astype('f4'),cv2.MORPH_OPEN,np.ones((9,9)));t=cv2.morphologyEx(t,cv2.MORPH_CLOSE,np.ones((21,21)))
    n_,lb,st,_=cv2.connectedComponentsWithStats((t>.35).astype('u1'))
    if n_>1:
        big=st[1:,4].max();keep=np.isin(lb,[q for q in range(1,n_) if st[q,4]>.12*big]).astype('f4')
        t=t*cv2.dilate(keep,np.ones((5,5)))
    return cv2.GaussianBlur(t,(0,0),2)*m, lab
# hedef kumas rengi: tum karelerin ortasi (Lab)
TGT=np.array([19.0,6.2,6.6])
def cloth(i,m,mix=.75,moire=False,con=1.0,only=None):
    t,lab=trouser(i,m,moire)
    if only is not None: t=t*only
    med=np.array([np.median(lab[...,c][t>.8]) for c in range(3)]);print('  kumas Lab',med.round(1))
    n=lab.copy()
    goal=med+(TGT-med)*mix
    n[...,0]=np.maximum((lab[...,0]-med[0])*con*(goal[0]/med[0])**.5+goal[0],0+lab[...,0]*.6)
    if moire:
        w=cv2.GaussianBlur(t,(0,0),30)+1e-3
        for c in(1,2): n[...,c]=cv2.GaussianBlur(n[...,c]*t,(0,0),30)/w
        med2=[np.median(n[...,c][t>.8]) for c in(1,2)]
        for c in(1,2): n[...,c]=n[...,c]*.4+med2[c-1]*.6
        for c in(1,2): n[...,c]+=goal[c]-med2[c-1]
    else:
        for c in(1,2): n[...,c]+=goal[c]-med[c]
    lab2=lab+(n-lab)*t[...,None]
    return np.clip(cv2.cvtColor(lab2.astype('f4'),cv2.COLOR_LAB2RGB),0,1),t
def skin(i,m,t):
    lab=cv2.cvtColor(i.astype('f4'),cv2.COLOR_RGB2LAB)
    w=m*(1-t)*np.clip((lab[...,1]-14)/10,0,1);w=cv2.GaussianBlur(w,(0,0),2)
    lab[...,1]-=w*(lab[...,1]-14)*.45; return np.clip(cv2.cvtColor(lab,cv2.COLOR_LAB2RGB),0,1)
def backdrop(i,m,ref=None):
    # gercek fonun isigini/golgesini koruyup rengini sicak tasa cevirir
    y=lum(i); bgw=(m<.05).astype('f4')
    if ref is None: ref=np.percentile(y[bgw>0],70) if bgw.sum()>500 else .85
    blur=cv2.GaussianBlur(y*bgw,(0,0),14)/(cv2.GaussianBlur(bgw,(0,0),14)+1e-3)
    ratio=np.where(bgw>0,blur*.55+y*.45,y)/ref
    ratio=np.clip(ratio,0,1.12)**FL
    new=ratio[...,None]*WALL
    # kenar: mask carpani, hale yok
    fac=new/np.maximum(i,.02)
    a=m[...,None]; soft=i*(1-(1-a))+0
    mul=i*(a+(1-a)*np.minimum(fac,1.3))
    return np.where(m[...,None]<.02,new,np.minimum(mul,1))
def knit(i,m,t): # beyazlari yumusat
    y=lum(i);w=m*(1-t if KN<.6 else 1)*np.clip((y-KN)/.25,0,1)*(np.clip((9-np.abs(cv2.cvtColor(i.astype('f4'),cv2.COLOR_RGB2LAB)[...,1]))/3,0,1) if KN<.6 else 1)
    return i*(1-w[...,None]*np.array([.045,.085,.118]))
def studio(k,box,cw=CW,ch=CH,mix=.75,moire=False,ref=None,con=1.0):
    global ALIM;ALIM=32 if k=='14' else 19
    print(k);I,M=load(k);i=np.clip(crop(I,*box,cw,ch),0,1);m=np.clip(crop(M,*box,cw,ch),0,1)
    m=np.clip((cv2.erode(m,np.ones((3,3)))-.25)/.7,0,1);    i,t=cloth(i,m,mix,moire,con);i=skin(i,m,t);i=knit(i,m,t);return backdrop(i,m,ref),m
def sharpen(i,a=.35,s=1.1):
    y=lum(i);d=np.clip(y-cv2.GaussianBlur(y,(0,0),s),-.05,.05);return np.clip(i+a*d[...,None],0,1)
def outdoor(k,box):
    print(k);I,M=load(k);i=np.clip(crop(I,*box),0,1);m=np.clip(crop(M,*box),0,1)
    y0=cv2.getTrackbarPos if 0 else None
    H=np.linspace(0,1,CH)[:,None]
    i,t=cloth(i,m,.6,only=(H>.45).astype('f4'))
    lab=cv2.cvtColor(i.astype('f4'),cv2.COLOR_RGB2LAB)
    # mavi golgeyi notrle, fonu sicak tasa al
    b=(1-m); lab[...,1]=lab[...,1]*(1-b*.85)+b*2.6; lab[...,2]=lab[...,2]*(1-b*.9)+b*8.6
    lab[...,0]=lab[...,0]*(1-b)+b*((lab[...,0]-60)*.72+60)
    w=m*np.clip((lab[...,0]-28)/10,0,1)*np.clip((2-lab[...,2])/3,0,1);w=cv2.GaussianBlur(w.astype('f4'),(0,0),1.5)
    lab[...,2]=lab[...,2]*(1-w)+w*4.5;lab[...,1]=lab[...,1]*(1-w)+w*.6;lab[...,0]-=w*2
    return np.clip(cv2.cvtColor(lab,cv2.COLOR_LAB2RGB),0,1)
def build(P):
    C=np.zeros((CH*3,CW*3,3),'f4')
    def put(r,c,i): C[r*CH:(r+1)*CH,c*CW:(c+1)*CW]=i[:CH,:CW]
    put(0,0,studio('08',P['tl'],mix=.8)[0])
    put(0,1,outdoor('15',P['tc']))
    put(0,2,studio('14',P['tr'],mix=.55,moire=True)[0])
    # orta sira: tek set, fonlar birbirine gecer
    ov=120;row=np.zeros((CH,CW*3,3),'f4');wt=np.zeros((CH,CW*3,1),'f4')
    for c,k,key in((0,'12','ml'),(1,'09','c'),(2,'13','mr')):
        x0,y0,w=P[key];ex=ov/2/CW*w
        i,_=studio(k,(x0-ex,y0,w+2*ex),CW+ov,CH,mix=.8)
        r=np.ones(CW+ov,'f4');q=np.linspace(0,1,ov);q=q*q*(3-2*q)
        if c>0:r[:ov]=q
        if c<2:r[-ov:]=1-q
        a=c*CW-ov//2;s=max(0,-a);e=min(CW+ov,CW*3-a)
        row[:,a+s:a+e]+=i[:,s:e]*r[None,s:e,None];wt[:,a+s:a+e]+=r[None,s:e,None]
    C[CH:2*CH]=row/wt
    put(2,0,studio('10',P['bl'],mix=.62,moire=True,con=1.12)[0])
    put(2,1,studio('11',P['bc'],mix=.8)[0])
    put(2,2,studio(P['brk'],P['br'],mix=.55,moire=True,con=1.15)[0])
    C=sharpen(C)
    # ortak ton egrisi + hafif film greni
    C=C+.018*np.sin((C-.5)*2*np.pi)*1.0
    g=cv2.GaussianBlur(np.random.default_rng(7).normal(0,1,C.shape[:2]).astype('f4'),(0,0),.9)
    return np.clip(C+g[...,None]*.011,0,1)
P=dict(tl=(.27,.075,.45),tc=(.11,.15,.84),tr=(.385,.095,.43),ml=(-.03,0,1.12),c=(-.063,0,1.12),mr=(-.055,0,1.12),
       bl=(.03,.13,.76),bc=(.04,.085,1.02),br=(.03,.42,.42),brk='14')
if __name__=='__main__':
    C=build(P);np.save('C.npy',C.astype('f2'))
    Image.fromarray((C*255+.5).astype('u1')).save('base.png');Image.open('base.png').resize((1080,1350),Image.LANCZOS).save('base.jpg',quality=93)
