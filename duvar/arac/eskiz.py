# Ürün fotoğrafından elle çizilmiş gibi eskiz: kurşun kalem çizgisi + tarama, keçeli kalem boyama. Gerçek ürün pikseli hiç değişmez.
import numpy as np,cv2,math
def gur(s,sh,sg):
    r=np.random.default_rng(s);h,w=sh;k=max(1,int(sg/3));n=r.normal(0,1,(h//k+3,w//k+3)).astype('f4');n=cv2.GaussianBlur(n,(0,0),max(.6,sg/k));n=cv2.resize(n,(w+2*k,h+2*k),interpolation=cv2.INTER_CUBIC)[:h,:w];return (n-n.mean())/n.std()
def eg(a,s,sg,am,kenar=0):
    # elin titremesi: görüntüyü hafif dalgalandır
    h,w=a.shape[:2];y,x=np.mgrid[:h,:w].astype('f4');return cv2.remap(a,x+gur(s,(h,w),sg)*am,y+gur(s+1,(h,w),sg)*am,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=kenar)
def urunmaske(a,esik=12,golge=62):
    # beyaz zemindeki ürün: kenardan akıtıp zemini bul
    h,w=a.shape[:2];b=cv2.GaussianBlur(a,(0,0),1.2).astype('f4');bg=np.median(b[:20].reshape(-1,3),0);d=np.abs(b-bg).max(2);sat=b.max(2)-b.min(2);fg=np.uint8((d>esik)&((sat>5.5)|(d>golge)))
    fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((max(3,w//260|1),)*2,np.uint8));n,l,st,_=cv2.connectedComponentsWithStats(fg);fg=np.uint8(l==1+st[1:,4].argmax())
    inv=np.uint8(fg==0);n,l,st,_=cv2.connectedComponentsWithStats(inv);
    for i in range(1,n):
        if st[i,4]<h*w*.0004:fg[l==i]=1
    return np.uint8(cv2.GaussianBlur(fg.astype('f4'),(0,0),4)>.5)
def bolge(a,m,k=4,seed=2):
    # baskın renk bölgeleri
    b=cv2.bilateralFilter(a,0,28,9);lab=cv2.cvtColor(b,cv2.COLOR_RGB2LAB).astype('f4');lab[...,0]*=.7;P=lab[m>0];cv2.setRNGSeed(seed)
    _,_,c=cv2.kmeans(P[::max(1,len(P)//40000)],k,None,(3,40,.2),4,cv2.KMEANS_PP_CENTERS);d=((lab[:,:,None]-c[None,None])**2).sum(3) if a.shape[0]*a.shape[1]<9e6 else np.stack([((lab-q)**2).sum(2) for q in c],2)
    L=d.argmin(2).astype(np.uint8);L=cv2.medianBlur(cv2.medianBlur(L,21),31);L[m==0]=255;R=[tuple(np.median(a[L==i],0)) if (L==i).any() else (0,0,0) for i in range(k)];return L,R
def tarama(ton,aci,esik,ara,s,boy=(90,260),kal=(1,3),ink=.6):
    # ton>esik olan yerlere yan yana kalem çizgileri
    h,w=ton.shape;D=int(math.hypot(h,w))+4;M=cv2.getRotationMatrix2D((w/2,h/2),aci,1);M[0,2]+=D/2-w/2;M[1,2]+=D/2-h/2;t=cv2.warpAffine(ton,M,(D,D));O=np.zeros((D,D),'f4');r=np.random.default_rng(s);y=0.
    while y<D-12:
        y+=ara*r.uniform(.55,1.5);iy=int(y)
        if iy>=D-12:break
        on=(t[iy]>esik).astype(np.int8);e=np.flatnonzero(np.diff(np.r_[0,on,0]))
        for a,b in zip(e[::2],e[1::2]):
            x=a-r.uniform(0,10)
            while x<b-6:
                L=r.uniform(*boy);x2=min(b+r.uniform(-8,12),x+L);n=max(2,int((x2-x)/14));xs=np.linspace(x,x2,n);sl=r.normal(0,.010);bow=r.normal(0,2.);u=np.linspace(0,1,n);ys=y+sl*(xs-x)+bow*np.sin(u*np.pi);p=ink*r.uniform(.55,1.1);q=(np.stack([xs,ys],1)*8).astype(np.int32)
                th=int(r.integers(kal[0],kal[1]+1))
                for i in range(n-1):
                    v=p*(1-.55*u[i]**2);cv2.line(O,tuple(map(int,q[i])),tuple(map(int,q[i+1])),float(v),th,cv2.LINE_AA,3)
                x=x2+r.uniform(-14,16)
    return cv2.warpAffine(O,cv2.invertAffineTransform(M),(w,h),flags=cv2.INTER_LINEAR)
def kalem(a,m,L,s=1,tone=1.,ters=False,taban=0.):
    # 0..1 grafit koyuluğu
    h,w=m.shape;g=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype('f4')/255
    sil=cv2.morphologyEx(np.uint8(m>0)*255,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)).astype('f4')/255
    ic=np.zeros((h,w),'f4')
    for i in np.unique(L):
        if i==255:continue
        ic=np.maximum(ic,cv2.morphologyEx(np.uint8(cv2.GaussianBlur((L==i).astype('f4'),(0,0),7)>.5)*255,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)).astype('f4')/255)
    # dikiş, kıvrım: iki ölçekte çizgi yakalama
    lo=np.log(g+.05);dx=np.zeros_like(g)
    for sg,k in((2.2,9.),(5.,7.)):
        q=cv2.GaussianBlur(lo,(0,0),sg)-cv2.GaussianBlur(lo,(0,0),sg*1.7);dx=np.maximum(dx,np.clip(-q*k-.22,0,1))
    dx*=cv2.erode(m,np.ones((9,9),np.uint8))
    H=np.zeros((h,w),'f4');z=gur(s+50,(h,w),90)*.18
    for j,(sg,am,k) in enumerate(((160,3.0,.95),(120,5.,.6),(220,7.,.35))):
        c=cv2.GaussianBlur(sil,(0,0),1.7 if j==0 else 1.2)*(3.2 if j==0 else 2.4);e=cv2.GaussianBlur(ic,(0,0),1.3)*2.4*(.9 if j<2 else 0);H=np.maximum(H,eg(np.clip(np.maximum(c,e),0,1),s+j*9,sg,am)*k*np.clip(.86+z,.3,1.1))
    H=np.maximum(H,eg(cv2.GaussianBlur(dx,(0,0),.9),s+77,150,3.)*.62)
    # ton: yumuşak gölge + bölge koyuluğu
    f=cv2.GaussianBlur(g,(0,0),7);t=np.where(m>0,(np.clip((f-taban)/(1-taban),0,1) if ters else 1-f),0).astype('f4')*tone
    T=np.zeros((h,w),'f4')
    for aci,es,ara,ink in((52,.42,11,.40),(58,.66,10,.42),(20,.80,13,.36),(-38,.88,15,.30)):T=1-(1-T)*(1-tarama(t,aci,es,ara,s+int(es*100),ink=ink))
    D=1-(1-H)*(1-T*.88);grain=gur(s+5,(h,w),1.1)*.16+gur(s+6,(h,w),2.4)*.10;gk=grain*(1-.65*np.clip(H*1.4,0,1));return np.clip(D*(1+gk*1.4)-np.clip(gk,0,1)*.22*(D>.02),0,1)
def keceli(m,L,R,s=1,ac=.10,en=74):
    # bölgeleri keçeli kalemle boya: fırça şeritleri, üst üste binen koyu yerler, kenarda boşluk
    h,w=m.shape;C=np.ones((h,w,3),'f4')
    for i,c in enumerate(R):
        q=(L==i).astype('f4')
        if q.sum()<400:continue
        q=eg(cv2.GaussianBlur(q,(0,0),2.5),s+i*7,130,6.);k=np.clip((q-.45)*8,0,1);y,x=np.mgrid[:h,:w].astype('f4');ac_=math.radians(64+i*9);v=(x*math.cos(ac_)+y*math.sin(ac_))+gur(s+i,(h,w),200)*9;b=v/en;f=b-np.floor(b);bi=np.floor(b).astype(int);rr=np.random.default_rng(s+i).normal(0,1,4000)[(bi%4000)]
        ust=np.clip(1-np.minimum(f,1-f)*en/7,0,1);u=(-x*math.sin(ac_)+y*math.cos(ac_));cz=cv2.GaussianBlur(np.random.default_rng(s).normal(0,1,(h,w)).astype('f4'),(0,0),1.6);cz/=cz.std()
        # kısa beyaz kaçaklar
        gap=(rr>1.15)&(f>.80);k=k*(1-.75*gap*np.clip(gur(s+i+3,(h,w),60)*1.5,0,1))
        col=np.array(c,'f4')/255;col=col+(1-col)*ac;d=(1+.055*rr+.11*ust+.03*cz+.05*gur(s+i+9,(h,w),50));C*=(1-k[...,None])+k[...,None]*np.power(np.clip(col,.02,1),d[...,None])
    return np.clip(C,0,1)

def pastel(m,L,R,s=1,yog=.9,en=40):
    # siyah kâğıda tebeşir/pastel: kâğıt dokusunda tutunan toz boya, (renk, örtme)
    h,w=m.shape;C=np.zeros((h,w,3),'f4');A=np.zeros((h,w),'f4');y,x=np.mgrid[:h,:w].astype('f4')
    for i,c in enumerate(R):
        q=(L==i).astype('f4')
        if q.sum()<400:continue
        k=np.clip((eg(cv2.GaussianBlur(q,(0,0),2.5),s+i*7,120,6.)-.45)*6,0,1);a=math.radians(58+i*12);v=(x*math.cos(a)+y*math.sin(a))+gur(s+i,(h,w),180)*10;b=v/en;r=np.random.default_rng(s+i).normal(0,1,4000)[np.floor(b).astype(int)%4000];f=np.abs(b-np.floor(b)-.5)*2
        g=gur(s+i+20,(h,w),1.5)*.6+gur(s+i+21,(h,w),3.2)*.5;ba=yog+.10*r-.32*np.clip(f-.72,0,1)/.28+.12*gur(s+i+5,(h,w),90);o=np.clip(ba+.20*g-.12,0,1)*k
        C=C*(1-k[...,None])+np.array(c,'f4')/255*k[...,None];A=np.maximum(A,o)
    return C,A
