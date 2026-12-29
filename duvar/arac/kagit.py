# Tasarımcı kâğıdı düzeni: eskiz -> keçeli -> gerçek ürün, el yazısı notlar, oklar
from eskiz import *
import json,io,os,subprocess
from PIL import Image,ImageDraw,ImageFont
J=json.load(open('web/J2.json'));PP=np.array([246,243,235],'f4')/255;GR=np.array([50,50,57],'f4')/255
def al(s,i):
    f=f'prodb/{s[:90]}-{i}.png'
    if not os.path.exists(f):
        r=subprocess.run(['curl','-sL','--max-time','60',f'https://cdn.myikas.com/images/{J[s][i]}/image_3840.webp'],capture_output=True).stdout;Image.open(io.BytesIO(r)).convert('RGB').save(f)
    return np.array(Image.open(f))
def hazir(s,i,w,k=3,seed=1,p=.03,**q):
    a=al(s,i);m=urunmaske(a,**q);ys,xs=np.where(m);e=int(p*(xs.max()-xs.min()));y0,y1,x0,x1=max(0,ys.min()-e),ys.max()+e,max(0,xs.min()-e),xs.max()+e;a=a[y0:y1,x0:x1];m=m[y0:y1,x0:x1]
    f=w/a.shape[1];a=cv2.resize(a,(w,round(a.shape[0]*f)),interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_LANCZOS4);m=np.uint8(cv2.resize(m.astype('f4'),(a.shape[1],a.shape[0]))>.5);L,R=bolge(a,m,k);return a,m,L,R
class Kagit:
    def __init__(z,w,h,seed=1,pp=PP):
        z.w,z.h=w,h;z.K=np.zeros((h,w),'f4');z.C=np.ones((h,w,3),'f4');z.F=np.zeros((h,w,4),'f4');z.s=seed;z.pp=pp
    def koy(z,K,C,x,y):
        h,w=K.shape;z.K[y:y+h,x:x+w]=1-(1-z.K[y:y+h,x:x+w])*(1-K)
        if C is not None:z.C[y:y+h,x:x+w]*=C
    def gecis(z,a,m,L,R,x,y,b1=.34,b2=.66,eg_=.10,seed=1):
        # soldan sağa: kurşun kalem, keçeli, gerçek ürün; geçiş fırça izi gibi
        h,w=m.shape;K=kalem(a,m,L,seed);C=keceli(m,L,R,seed);Y,X=np.mgrid[:h,:w].astype('f4');u=X/w+eg_*(Y/h-.5)
        def kenar(b,sd):
            r=np.random.default_rng(sd);v=(Y+X*.42)/34;q=r.normal(0,1,3000)[np.floor(v).astype(int)%3000]*.020+gur(sd,(h,w),240)*.006;return np.clip((u-b-q)*w/3,0,1)
        c=kenar(b1,seed+3);f=kenar(b2,seed+8);fm=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),np.uint8)).astype('f4'),(0,0),1.2)*f
        z.koy(K*(1-.0*f),1-(1-C)*c[...,None],x,y);z.F[y:y+h,x:x+w]=np.dstack([a.astype('f4')/255,fm])
    def yazi(z,t,x,y,boy,font='Caveat.ttf',rot=0,kal=600,koyu=.86,ank='la',renk=None):
        f=ImageFont.truetype('fonts/'+font,boy)
        if kal and font=='Caveat.ttf':f.set_variation_by_axes([kal])
        im=Image.new('L',(z.w,z.h),0);d=ImageDraw.Draw(im);d.multiline_text((x,y),t,font=f,fill=255,anchor=ank if '\n' not in t else 'la',spacing=boy*.02);im=im.rotate(rot,Image.BICUBIC,center=(x,y));q=np.array(im).astype('f4')/255
        q=eg(q,z.s+x%97,50,1.6);g=gur(z.s+3,q.shape,1.2)*.13+gur(z.s+4,q.shape,40)*.06;q=np.clip(q*(koyu+g),0,1)
        if renk is None:z.K=1-(1-z.K)*(1-q)
        else:z.C*=(1-q[...,None])+q[...,None]*np.array(renk,'f4')/255
    def cizgi(z,P,kal=4,koyu=.75,ok=False,tek=1,seed=0):
        # Bezier benzeri el çizgisi
        P=np.array(P,'f4');t=np.linspace(0,1,60)[:,None]
        if len(P)==2:Q=P[0]*(1-t)+P[1]*t
        elif len(P)==3:Q=P[0]*(1-t)**2+2*P[1]*t*(1-t)+P[2]*t*t
        else:Q=P[0]*(1-t)**3+3*P[1]*t*(1-t)**2+3*P[2]*t*t*(1-t)+P[3]*t**3
        r=np.random.default_rng(z.s+int(P.sum())%9999);O=np.zeros((z.h,z.w),'f4')
        for j in range(tek):
            q=Q+np.stack([np.interp(t[:,0],np.linspace(0,1,7),r.normal(0,2.2,7)) for _ in(0,1)],1)
            for i in range(59):cv2.line(O,tuple(int(v*8) for v in q[i]),tuple(int(v*8) for v in q[i+1]),float(koyu*(1-.25*abs(i/59-.4))),kal,cv2.LINE_AA,3)
        if ok:
            d=Q[-1]-Q[-7];d/=np.linalg.norm(d)
            for a in(150,-152):
                c,s=math.cos(math.radians(a)),math.sin(math.radians(a));e=Q[-1]+np.array([d[0]*c-d[1]*s,d[0]*s+d[1]*c])*r.uniform(38,50);cv2.line(O,tuple(int(v*8) for v in Q[-1]),tuple(int(v*8) for v in e),float(koyu),kal,cv2.LINE_AA,3)
        g=gur(z.s+9,O.shape,1.2)*.15;z.K=1-(1-z.K)*(1-np.clip(O*(1+g),0,1))
    def boya(z,x,y,w,h,renk,seed=1,etiket=None):
        # keçeli kalem renk denemesi
        p=60;m=np.zeros((h+2*p,w+2*p),np.uint8);r=np.random.default_rng(seed);n=max(3,h//46);
        for i in range(n):
            yy=int(p+(i+.5)*h/n);cv2.line(m,(p+int(r.uniform(-20,24)),yy+int(r.integers(-4,5))),(p+w+int(r.uniform(-30,26)),yy-int(r.integers(4,16))),1,int(h/n*1.12))
        L=np.where(m>0,0,255).astype(np.uint8);C=keceli(m,L,[tuple(renk)],seed,ac=.02,en=h/n);z.C[y-p:y+h+p,x-p:x+w+p]*=C
    def logo(z,im,x,y,w,koyu=.9):
        l=im.convert('L');q=1-np.array(l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)).astype('f4')/255;h=q.shape[0];g=gur(5,q.shape,1.2)*.08;z.K[y:y+h,x:x+w]=np.maximum(z.K[y:y+h,x:x+w],np.clip(q*(koyu+g),0,1))
    def leke(z,n=5):
        # silgi izi, grafit bulaşığı
        s=np.clip(gur(z.s+30,(z.h,z.w),260)-.9,0,1)*.05+np.clip(gur(z.s+31,(z.h,z.w),40)-1.6,0,1)*.03;z.K=1-(1-z.K)*(1-s)
    def bas(z):
        k=z.K[...,None]*.92;g=gur(z.s+40,(z.h,z.w),1.0)[...,None]*.006+gur(z.s+41,(z.h,z.w),300)[...,None]*.006;c=z.pp*(1+g)*z.C*(1-k)+GR*k;f=z.F[...,3:];return np.uint8(255*np.clip(c*(1-f)+z.F[...,:3]*f,0,1)+.5),np.uint8(255*np.dstack([z.F[...,:3],z.F[...,3]]).clip(0,1)+.5)

class KaraKagit(Kagit):
    # siyah kâğıt: beyaz kalem, pastel renk
    def __init__(z,w,h,seed=1,pp=(.105,.105,.115)):
        super().__init__(w,h,seed,np.array(pp,'f4'));z.P=np.zeros((h,w,3),'f4');z.A=np.zeros((h,w),'f4')
    def ortu(z,C,A,x,y):
        h,w=A.shape;s=np.s_[y:y+h,x:x+w];z.P[s]=z.P[s]*(1-A[...,None])+C*A[...,None];z.A[s]=1-(1-z.A[s])*(1-A)
    def gecis(z,a,m,L,R,x,y,b1=.34,b2=.66,eg_=.10,seed=1,taban=.35,ton=.8):
        h,w=m.shape;K=kalem(a,m,L,seed,tone=ton,ters=True,taban=taban);C,A=pastel(m,L,R,seed);Y,X=np.mgrid[:h,:w].astype('f4');u=X/w+eg_*(Y/h-.5)
        def kenar(b,sd):
            r=np.random.default_rng(sd);v=(Y+X*.42)/30;q=r.normal(0,1,3000)[np.floor(v).astype(int)%3000]*.022+gur(sd,(h,w),240)*.006;return np.clip((u-b-q)*w/3,0,1)
        c=kenar(b1,seed+3);f=kenar(b2,seed+8);fm=cv2.GaussianBlur(cv2.erode(m,np.ones((13,13),np.uint8)).astype('f4'),(0,0),1.6)*f
        z.koy(K*(1-c*.75),None,x,y);z.ortu(C,A*c,x,y);z.F[y:y+h,x:x+w]=np.dstack([a.astype('f4')/255,fm]);return c,f
    def boya(z,x,y,w,h,renk,seed=1):
        p=50;m=np.zeros((h+2*p,w+2*p),np.uint8);r=np.random.default_rng(seed);n=max(3,h//40)
        for i in range(n):
            yy=int(p+(i+.5)*h/n);cv2.line(m,(p+int(r.uniform(-20,24)),yy),(p+w+int(r.uniform(-30,26)),yy-int(r.integers(4,16))),1,int(h/n*1.15))
        C,A=pastel(m,np.where(m>0,0,255).astype(np.uint8),[tuple(renk)],seed);z.ortu(C,A,x-p,y-p)
    def bas(z):
        g=gur(z.s+40,(z.h,z.w),1.1)[...,None]*.007+gur(z.s+42,(z.h,z.w),2.6)[...,None]*.005;s=np.clip(gur(z.s+31,(z.h,z.w),200)-.7,0,1)[...,None]*.030*min(1,(z.pp.mean()/.105)**2);c=z.pp+g+s;A=z.A[...,None];c=c*(1-A)+z.P;k=z.K[...,None]*.90;c=c*(1-k)+np.array([.93,.92,.89],'f4')*k;f=z.F[...,3:]
        return np.uint8(255*np.clip(c*(1-f)+z.F[...,:3]*f,0,1)+.5),np.uint8(255*z.F.clip(0,1)+.5)
