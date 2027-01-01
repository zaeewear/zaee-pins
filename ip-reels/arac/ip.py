"""Gerçekçi burgulu ip: doku üretimi + eğri boyunca çizim (numba)."""
import numpy as np,os
from numba import njit
PR=176; UM=1.6; TL=21.0   # doku px/yarıçap, yarı genişlik, doku boyu (yarıçap)
def doku(onbellek):
    if os.path.exists(onbellek): d=np.load(onbellek); return [d[k] for k in sorted(d.files)]
    import cv2
    r=np.random.default_rng(4); W=int(TL*PR); H=int(2*UM*PR)
    s=(np.arange(W)+.5)/PR; u=(np.arange(H)+.5)/PR-UM; S,U=np.meshgrid(s,u)
    a,rr=.47,.60; best=np.full(S.shape,-9.,'f4'); AO=np.zeros_like(best); FL=np.zeros_like(best); AL=np.zeros_like(best)
    N=2048; n1=r.standard_normal((64,N)).astype('f4')
    n1=np.fft.ifft(np.fft.fft(n1,axis=0)*np.exp(-(np.minimum(np.arange(64),64-np.arange(64))/5.)**2)[:,None],axis=0).real; n1/=n1.std()
    def ns(row,q):
        y=(row%64); y0=y.astype(int)%64; fy=y-np.floor(y); x=q%N; x0=x.astype(int)%N; fx=x-np.floor(x); x1=(x0+1)%N; y1=(y0+1)%64
        return (n1[y0,x0]*(1-fx)+n1[y0,x1]*fx)*(1-fy)+(n1[y1,x0]*(1-fx)+n1[y1,x1]*fx)*fy
    for k in range(3):
        th=2*np.pi*(S/7+k/3); v=(U-a*np.sin(th))/rr; c=np.sqrt(np.clip(1-v*v,0,1)); h=a*np.cos(th)+rr*c
        ph=np.arcsin(np.clip(v,-1,1)); row=S*64/TL*2+k*21
        # elyaf: teli çevreleyen ters burgu
        q=(ph*95+S*N/TL*.25)   # periyodik
        f=.62*ns(row,q)+.38*ns(row*1+9,q*3+k*300)+.30*ns(row+30,q*.5+77)
        h=h+.0105*f*(c>.05); ok=(np.abs(v)<1)&(h>best)
        best=np.where(ok,h,best); AO=np.where(ok,np.clip(c,0,1)**.55,AO); FL=np.where(ok,f,FL)
        AL=np.maximum(AL,np.clip((1-np.abs(v))*rr*PR/2.,0,1))
    hh=np.where(best<-5,0,best); hb=np.concatenate([hh[:,-40:],hh,hh[:,:40]],1); hb=cv2.GaussianBlur(hb,(0,0),1.3)
    gs=(np.gradient(hb,axis=1)*PR)[:,40:-40]; gu=np.gradient(hb,axis=0)[:,40:-40]*PR
    gs=np.clip(gs,-2.5,2.5); gu=np.clip(gu,-3,3); nz=1/np.sqrt(1+gs**2+gu**2)
    dep=np.clip((best-.05)/.95,0,1); AO=AO*(.42+.58*dep)*(1+.10*FL)
    # kaçan elyaflar
    fz=np.zeros((H,W*3),'f4')
    for i in range(150):
        x0=W+r.uniform(0,W); sg=r.choice([-1,1]); L=r.uniform(1.0,4.5)*PR; t=np.linspace(0,1,40); am=r.uniform(.04,.42)
        y=sg*(.86+am*np.sin(np.pi*t)**1.3+.04*np.sin(t*9+i)); p=np.stack([x0+t*L,(y+UM)*PR],1)
        cv2.polylines(fz,[np.round(p*16).astype(np.int32)],False,float(r.uniform(.25,.75)),int(r.choice([1,1,2])),cv2.LINE_AA,4)
    fz=fz[:,:W]+fz[:,W:2*W]+fz[:,2*W:]; fz=np.clip(cv2.GaussianBlur(fz,(0,0),.7)*1.2,0,.8)
    T=np.stack([-gs*nz,-gu*nz,nz,np.clip(AO,0,1.3),AL,fz],2).astype('f4'); M=[T]
    for _ in range(6):
        T=M[-1]; h2,w2=T.shape[0]//2*2,T.shape[1]//2*2; T=T[:h2,:w2]; M.append(.25*(T[::2,::2]+T[1::2,::2]+T[::2,1::2]+T[1::2,1::2]))
    np.savez(onbellek,**{f'm{i}':m for i,m in enumerate(M)}); return M
@njit(cache=True,fastmath=True)
def _ciz(out,A,Z,FZ,P,Tn,R,Sv,Pz,T,um,tl,end0,end1,C,L,kd,ka,ks,fr):
    H,W=A.shape; th,tw=T.shape[:2]
    for i in range(len(P)-1):
        r=max(R[i],R[i+1]); m=r*um*1.1+1
        x0=int(max(0,min(P[i,0],P[i+1,0])-m)); x1=int(min(W-1,max(P[i,0],P[i+1,0])+m)); y0=int(max(0,min(P[i,1],P[i+1,1])-m)); y1=int(min(H-1,max(P[i,1],P[i+1,1])+m))
        dx=P[i+1,0]-P[i,0]; dy=P[i+1,1]-P[i,1]; dl=dx*dx+dy*dy
        if dl<1e-9: continue
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                qx=x-P[i,0]; qy=y-P[i,1]
                # (q - t d).(T0 + t dT)=0
                a0=qx*Tn[i,0]+qy*Tn[i,1]; b0=(x-P[i+1,0])*Tn[i+1,0]+(y-P[i+1,1])*Tn[i+1,1]
                if a0<0 or b0>=0: continue
                t=a0/(a0-b0); tx=Tn[i,0]*(1-t)+Tn[i+1,0]*t; ty=Tn[i,1]*(1-t)+Tn[i+1,1]*t; n=(tx*tx+ty*ty)**.5; tx/=n; ty/=n
                rr=R[i]*(1-t)+R[i+1]*t; ox=qx-t*dx; oy=qy-t*dy; u=(-ox*ty+oy*tx)/rr
                s=Sv[i]*(1-t)+Sv[i+1]*t
                e=min(s-end0,end1-s); uu=u
                if e<fr: uu=u/(1+.30*(1-e/fr))
                if uu<=-um or uu>=um: continue
                fx=(s%tl)/tl*tw-.5; fy=(uu+um)/(2*um)*th-.5
                ix=int(np.floor(fx)); iy=int(np.floor(fy)); ax=fx-ix; ay=fy-iy
                if iy<0 or iy>=th-1: continue
                j0=ix%tw; j1=(ix+1)%tw
                w00=(1-ax)*(1-ay); w10=ax*(1-ay); w01=(1-ax)*ay; w11=ax*ay
                v0=T[iy,j0,0]*w00+T[iy,j1,0]*w10+T[iy+1,j0,0]*w01+T[iy+1,j1,0]*w11
                v1=T[iy,j0,1]*w00+T[iy,j1,1]*w10+T[iy+1,j0,1]*w01+T[iy+1,j1,1]*w11
                v2=T[iy,j0,2]*w00+T[iy,j1,2]*w10+T[iy+1,j0,2]*w01+T[iy+1,j1,2]*w11
                v3=T[iy,j0,3]*w00+T[iy,j1,3]*w10+T[iy+1,j0,3]*w01+T[iy+1,j1,3]*w11
                al=T[iy,j0,4]*w00+T[iy,j1,4]*w10+T[iy+1,j0,4]*w01+T[iy+1,j1,4]*w11
                fz=T[iy,j0,5]*w00+T[iy,j1,5]*w10+T[iy+1,j0,5]*w01+T[iy+1,j1,5]*w11
                if e<fr: # saçaklı uç
                    g=.5+.28*np.sin(uu*23.1+1.3)+.22*np.sin(uu*51.7+.4); k=min(1.,max(0.,(e/fr-g*.9)*6)); al*=k; fz*=k
                nx=v0*tx-v1*ty; ny=v0*ty+v1*tx; d=nx*L[0]+ny*L[1]+v2*L[2]; d=max(0.,(d+.22)/1.22)
                hx=L[0]; hy=L[1]; hz=L[2]+1; hn=(hx*hx+hy*hy+hz*hz)**.5; sp=max(0.,(nx*hx+ny*hy+v2*hz)/hn)**18
                sh=(ka*(.55+.45*v2)+kd*d)*v3+ks*sp*v3
                if al>.02:
                    key=Pz[i]*(1-t)+Pz[i+1]*t-abs(u)*.3
                    if key>Z[y,x]:
                        Z[y,x]=key
                        for c in range(3): out[y,x,c]=C[c]*sh
                        A[y,x]=max(A[y,x],al)
                elif fz>FZ[y,x]: FZ[y,x]=fz
def ip(img,P,R,S,M,renk=(.93,.92,.95),isik=(-.48,-.62,.62),kd=.92,ka=.24,ks=.05,Pz=None,golge=0,fr=1.1,uc=None):
    """img float32 (BGR,0-1) üzerine çizer. P ekran noktaları, R px yarıçap, S yarıçap biriminde yol."""
    import cv2
    P=np.asarray(P,'f8'); H,W=img.shape[:2]; n=len(P)
    if n<3: return
    R=np.broadcast_to(np.asarray(R,'f8'),n).copy(); S=np.asarray(S,'f8'); Pz=np.zeros(n) if Pz is None else np.asarray(Pz,'f8')
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    vis=(P[:,0]>-3*R-60)&(P[:,0]<W+3*R+60)&(P[:,1]>-3*R-60)&(P[:,1]<H+3*R+60)
    if not vis.any(): return
    rm=np.median(R[vis]); lv=int(np.clip(np.floor(np.log2(PR/max(rm,1))+.15),0,len(M)-1))
    out=np.zeros((H,W,3),'f4'); A=np.zeros((H,W),'f4'); Z=np.full((H,W),-1e9,'f4'); FZ=np.zeros((H,W),'f4'); L=np.array(isik,'f8'); L/=np.linalg.norm(L)
    idx=np.where(vis)[0]; a,b=max(0,idx[0]-1),min(n,idx[-1]+2); C=np.array(renk[::-1],'f8')
    e0,e1=(S[0],S[-1]) if uc is None else uc
    _ciz(out,A,Z,FZ,P[a:b],T[a:b],R[a:b],S[a:b],Pz[a:b],M[lv],UM,TL,e0,e1,C,L,kd,ka,ks,fr)
    if golge>0:
        o=rm*.9; g=cv2.warpAffine(A,np.float32([[1,0,o*.5],[0,1,o]]),(W,H)); k=max(1,int(rm/6)); g=cv2.GaussianBlur(cv2.resize(g,(W//2,H//2)),(0,0),max(1.,rm*.28)); g=cv2.resize(g,(W,H)); img*=(1-golge*g)[...,None]
    FZ*=(1-A); cf=(C*(ka+.55*kd)).astype('f4'); img*=(1-FZ*.8)[...,None]; img+=(FZ*.8)[...,None]*cf
    img*=(1-A)[...,None]; img+=out*A[...,None]
# --- eğri yardımcıları
def yol(P,adim):
    P=np.asarray(P,'f8'); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; k=np.r_[True,np.diff(d)>1e-9]; P,d=P[k],d[k]
    n=max(4,int(d[-1]/adim)+1); s=np.linspace(0,d[-1],n); return np.stack([np.interp(s,d,P[:,i]) for i in range(P.shape[1])],1),s
def yuvarla(P,r,kapali=False):
    P=[np.array(p,float) for p in P]; o=[]; n=len(P); R=range(n) if kapali else range(1,n-1)
    if not kapali:o.append(P[0])
    for i in R:
        a,b,c=P[i-1],P[i],P[(i+1)%n]; u=a-b; v=c-b; lu,lv=np.linalg.norm(u),np.linalg.norm(v); k=min(r,lu*.45,lv*.45); p,q=b+u/lu*k,b+v/lv*k
        for t in np.linspace(0,1,14): o.append((1-t)**2*p+2*t*(1-t)*b+t*t*q)
    o.append(o[0] if kapali else P[-1]); return np.array(o)
def catmull(P,n=24):
    P=np.asarray(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        t=np.linspace(0,1,n,endpoint=False)[:,None]; a,b,c,d=Q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    return np.vstack(o+[P[-1:]])
