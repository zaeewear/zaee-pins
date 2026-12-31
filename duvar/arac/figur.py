# yüzsüz çizim figürü: beyaz zeminli üst + alt ürün fotoğrafından. konsept 2 (renkli kalem) ve 7 (karakalem)
import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
from functools import lru_cache
def bl(a,s):
    if s<16:return cv2.GaussianBlur(a,(0,0),s)
    k=int(s/6);h,w=a.shape[:2];q=cv2.resize(a,(max(4,w//k),max(4,h//k)),interpolation=cv2.INTER_AREA);return cv2.resize(cv2.GaussianBlur(q,(0,0),s/k),(w,h),interpolation=cv2.INTER_LINEAR)
NF=np.load('n2_F.npy',mmap_mode='r')
FH,FW=3300,1700
def yol(sh_,aci,uz,ince,sd):
    n=np.random.default_rng(sd).normal(0,1,(sh_[0]+300,sh_[1]+300)).astype('f4');n=cv2.GaussianBlur(n,(0,0),sigmaX=ince,sigmaY=uz);R=cv2.getRotationMatrix2D((n.shape[1]/2,n.shape[0]/2),aci,1);n=cv2.warpAffine(n,R,(n.shape[1],n.shape[0]),borderMode=cv2.BORDER_REFLECT)[150:150+sh_[0],150:150+sh_[1]];return n/n.std()
def kesim(s,i,ol,esik=14):
    a=al(s,i)[...,:3];k=ol;a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);bg=np.median(a[:20].reshape(-1,3),0);D=np.abs(a.astype("f4")-bg).max(2);m=(D>esik)|((np.ptp(a.astype("f4"),axis=2)>22)&(D>20));m=cv2.morphologyEx(np.uint8(m),cv2.MORPH_OPEN,np.ones((5,5)));n,l,st,_=cv2.connectedComponentsWithStats(m);m=nd.binary_fill_holes(l==1+st[1:,4].argmax());return a,bl(np.float32(m),2)>.5
def cizgiler(a,m,koyu=1.):
    G=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype('f4')/255;M=m.astype('f4');w=lambda x,s:bl(x*M,s)/(bl(M,s)+1e-3);lo=np.log(G+.05);x=0
    for sg,kk in((1.7,5.),(4,5.)):x=np.maximum(x,np.clip(-(w(lo,sg)-w(lo,sg*1.8))*kk-.12,0,1))
    si=bl(cv2.morphologyEx(np.uint8(m),cv2.MORPH_GRADIENT,np.ones((3,3))).astype('f4'),1.2)*2.2;return np.clip(np.maximum(x*.8,si*.9),0,1)*koyu,w,G
def renkli(a,m,sd,siyah=False):
    x,w,G=cizgiler(a,m);sh=m.shape;n1=yol(sh,14,18,1.1,sd);n2=yol(sh,-26,13,1.2,sd+1);t=gur(sd+2,sh,1.);b=gur(sd+3,sh,60)
    c=a.astype('f4')/255;L=G[...,None];S=np.stack([w(c[...,j],1.1) for j in range(3)],2);gen=np.stack([w(c[...,j],30) for j in range(3)],2);c=gen+(S-gen)*1.25
    if siyah:c=c+.055
    n=.45*n1+.25*n2+.35*t+.25*b;d=np.clip(1.0-.02+.052*n-.10*np.clip(n-1.5,0,1.5),.72,1.06);o=1-(1-c)*d[...,None]
    o=o*(1-.45*x[...,None]);e=cv2.distanceTransform(np.uint8(m),cv2.DIST_L2,5);return np.clip(o*(1-.16*np.exp(-e/16))[...,None],.02,1)
def kursun_(a,m,sd,ton=.40):
    x,w,G=cizgiler(a,m);sh=m.shape;ak=bl(np.float32((G>w(G,60)+.22)&m),1.);gd=np.where(ak>.3,w(G,60),G);lo=np.log(w(gd,2.)+.03);b=w(lo,8)-w(lo,120);b/=np.std(b[m]);b2=w(lo,24)-w(lo,260);b2/=np.std(b2[m]);t=np.clip(ton-.11*np.clip(b,-2.2,2.2)-.05*np.clip(b2,-2,2),.10,.92)*(1-ak*.93);e=cv2.distanceTransform(np.uint8(m),cv2.DIST_L2,5);t=t+.20*np.exp(-e/24)*(1-ak)
    z=.55*yol(sh,-38,20,1.25,sd)+.25*yol(sh,20,16,1.2,sd+1)+.42*gur(sd+2,sh,1.)+.2*gur(sd+3,sh,2.);I=np.clip(t*(1+.36*z)+.04*z*(t>.05),0,1);kn=bl(np.float32(cv2.morphologyEx(np.uint8(ak>.5),cv2.MORPH_GRADIENT,np.ones((3,3)))),.8);I=1-(1-I)*(1-x*.75)*(1-np.clip(kn*.9,0,1));return np.repeat((1-I*.9)[...,None],3,2)
class Figur:
    def __init__(z,sd=1):z.F=np.ones((FH,FW,3),'f4');z.sd=sd
    def bas(z,C,m,x,y,soft=.9):
        a=bl(np.float32(m),soft);y0,x0=max(0,y),max(0,x);y1,x1=min(FH,y+C.shape[0]),min(FW,x+C.shape[1]);a=a[y0-y:y1-y,x0-x:x1-x,None];s=np.s_[y0:y1,x0:x1];z.F[s]=z.F[s]*(1-a)+C[y0-y:y1-y,x0-x:x1-x]*a
    def golge(z,m,x,y,dy=26,s=16,g=.45):
        q=np.zeros((FH,FW),'f4');y0,x0=max(0,y),max(0,x);y1,x1=min(FH,y+m.shape[0]),min(FW,x+m.shape[1]);q[y0:y1,x0:x1]=m[y0-y:y1-y,x0-x:x1-x];q=bl(np.roll(q,dy,0),s);v=(z.F.min(2)<.985);z.F*=(1-g*q*v)[...,None]
    def ayak(z,cx,sag,y,arka=False):
        x0,x1=(980,1192) if sag else (505,738);c=np.array(NF[2830:3190,x0:x1]);m=(c[...,2]<.985);m[:60]&=False;m=cv2.morphologyEx(np.uint8(m),cv2.MORPH_CLOSE,np.ones((15,15)));n,l,st,_=cv2.connectedComponentsWithStats(m);m=nd.binary_fill_holes(l==1+st[1:,4].argmax());g=np.repeat(c.mean(2,keepdims=True),3,2)
        if arka:
            q=np.uint8(g[...,0]*255);ic=cv2.erode(np.uint8(m),np.ones((9,9)));ic[-70:]=0;q=np.where(ic>0,249,q);w_=x1-x0;hh=250;O=np.zeros(q.shape,'f4');xm=int(np.where(m[200])[0].mean())
            for d_ in(-26,26):cv2.line(O,(xm+d_,60),(xm+int(d_*1.25),230),.7,3,cv2.LINE_AA)
            L=np.where(m[262])[0];cv2.line(O,(int(L[0]),262),(int(L[-1]),262),.6,3,cv2.LINE_AA);g=np.repeat((q/255.*(1-bl(O,.8)*.8))[...,None],3,2).astype('f4')
        z.bas(g,m,int(cx-(x1-x0)/2),y-150)
    def el(z,cx,cy,sag,aci,ol=.8):
        P=np.float32([(33,96),(72,82),(178,50),(186,64),(192,110),(217,160),(206,173),(182,160),(156,196),(130,204),(100,198),(64,175),(38,130)]);c=np.array(NF[1660:1900,380:620]);m=np.zeros((240,240),np.uint8);cv2.fillPoly(m,[np.int32(P)],1);M=cv2.getRotationMatrix2D((106,74),aci,ol);M[:,2]+=(160-106,110-74);c=cv2.warpAffine(c,M,(340,340),borderValue=(1,1,1),flags=cv2.INTER_CUBIC);m=cv2.warpAffine(m.astype('f4'),M,(340,340))>.5;c=np.repeat(c.mean(2,keepdims=True),3,2)
        si=bl(cv2.morphologyEx(np.uint8(m),cv2.MORPH_GRADIENT,np.ones((3,3))).astype('f4'),1.)*1.8;c=c*(1-.8*np.clip(si,0,1))[...,None]
        if sag:c=c[:,::-1];m=m[:,::-1]
        z.bas(c,m,int(cx-(160 if not sag else 180)),int(cy-110))
    def bas_(z,cx,ey,rx=114,ry=164,arka=False):
        E=[(cx+rx*math.cos(v)*(1-.14*max(0,math.sin(v))**1.5),ey+ry*math.sin(v)) for v in np.linspace(1.2,1.2+2*math.pi+.15,200)];em=np.zeros((FH,FW),np.uint8);cv2.fillPoly(em,[np.int32(E)],1);X=(np.mgrid[:FH,:FW][1]-cx)/rx;Y=(np.mgrid[:FH,:FW][0]-ey)/ry;t=np.clip(.02+.22*np.clip(X*.8+Y*.45-.2,0,1),0,1);z.bas((1-t*(1+.4*yol((FH,FW),-38,20,1.3,5)))[...,None].clip(0,1)*np.ones(3,'f4'),em,0,0)
        for j in range(3):
            r=np.random.default_rng(z.sd+j);Q=np.array(E,'f4')+np.stack([np.interp(np.linspace(0,1,200),np.linspace(0,1,8),r.normal(0,2.4,8)) for _ in(0,1)],1);O=np.zeros((FH,FW),'f4')
            for A,B,u in zip(Q[:-1],Q[1:],np.linspace(0,1,200)):cv2.line(O,tuple(int(v*8) for v in A),tuple(int(v*8) for v in B),float(.8*(.75+.25*math.sin(u*9+j))),4,cv2.LINE_AA,3)
            z.F*=(1-.8*bl(O,.8))[...,None]
    def boyun(z,P):
        m=np.zeros((FH,FW),np.uint8);cv2.fillPoly(m,[np.int32(P)],1);m=bl(m.astype('f4'),4)>.5;y0=min(p[1] for p in P);h=max(p[1] for p in P)-y0;Y,X=np.mgrid[:FH,:FW].astype('f4');t=np.clip(.55-.9*(Y-y0-h*.35)/h,.08,.5);t=np.clip(t*(1+.45*yol((FH,FW),-38,20,1.3,7)),0,.8)*.8;si=bl(cv2.morphologyEx(np.uint8(m),cv2.MORPH_GRADIENT,np.ones((3,3))).astype('f4'),1.3)*1.8;z.bas(((1-t)*(1-.7*np.clip(si,0,1)))[...,None]*np.ones(3,'f4'),m,0,0)
