# foto -> kumas agi (on+arka), 1000x1400 koordinat, 1000px = 1 m
import numpy as np,cv2
from scipy.spatial import Delaunay
from scipy.ndimage import distance_transform_edt
CUT={'u84':[(281,590),(262,700),(248,800),(240,900),(239,960),(247,1045),(250,1090)],
     'u22':[(258,590),(240,700),(220,800),(208,880),(206,950),(225,1062),(232,1090)]}
S=4
def build(n,sp):
    im=cv2.imread(f'img/{n}.png'); im=cv2.resize(im,(1000*S,1400*S),interpolation=cv2.INTER_CUBIC)
    lab=im.astype(int); sat=lab.max(2)-lab.min(2)
    m=((lab.min(2)<226)|(sat>40)).astype(np.uint8)
    # golgeyi at: notr gri-beyaz piksel (yalniz bordo icin)
    if n[0]=='p': m=(lab.max(2)<222).astype(np.uint8)
    if n=='p23': m=((sat>28)|(lab.max(2)<120)).astype(np.uint8)
    if n=='u84': m=((sat>28)|(lab.max(2)<120)).astype(np.uint8)
    if n[0]=='p':
        c,_=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
        w=m.copy();ff=np.zeros((w.shape[0]+2,w.shape[1]+2),np.uint8);cv2.floodFill(w,ff,(0,0),2);w[:, :]=np.where((w==0)&(np.arange(w.shape[0])[:,None]<1100*S),1,m);m=w
        m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(81,81)))
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    if n=='u84': cv2.fillPoly(m,[np.int32(np.array([(470,1040),(535,1040),(535,1099),(470,1099)])*S)],1)
    k,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8)
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m[:]=0; cv2.drawContours(m,c,-1,1,-1)
    m=cv2.erode(m,np.ones((3,3),np.uint8),iterations=15 if n[0]=='p' else 6)
    cl=np.array(CUT.get(n,[(500,1300),(500,1390)]),float)
    for P in () if n[0]=='p' else (cl,np.c_[1001-cl[:,0],cl[:,1]]): cv2.polylines(m,[np.int32(P*S)],False,0,12)
    k,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8)
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=cs[0][:,0,:]/S; L=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]
    t=np.arange(0,L[-1],sp*.8); B=np.c_[np.interp(t,L,c[:,0]),np.interp(t,L,c[:,1])]
    D=distance_transform_edt(m)/S
    g=[]
    for j,y in enumerate(np.arange(150,1250,sp*.866)):
        for x in np.arange(0,1000,sp):
            x+=sp/2*(j%2)
            if x<999 and D[int(y*S),int(x*S)]>sp*.6: g.append((x,y))
    V=np.r_[B,np.array(g)]; T=Delaunay(V).simplices
    ce=V[T].mean(1); ok=m[np.int32(ce[:,1]*S),np.int32(ce[:,0]*S)]>0
    for a,b in ((0,1),(1,2),(2,0)):
        q=(V[T[:,a]]+V[T[:,b]])/2; ok&=cv2.dilate(m,np.ones((5,5),np.uint8))[np.int32(q[:,1]*S),np.int32(q[:,0]*S)]>0
    T=T[ok]
    e1=V[T[:,1]]-V[T[:,0]];e2=V[T[:,2]]-V[T[:,0]];s=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]
    T=T[abs(s)>1e-3];s=s[abs(s)>1e-3];T[s>0]=T[s>0][:,::-1]   # y asagi -> yuz yukari
    d=D[np.int32(V[:,1]*S).clip(0,1400*S-1),np.int32(V[:,0]*S).clip(0,1000*S-1)]; d[:len(B)]=0
    return V,T,d,len(B),cl
def sleeve(V,cl,side,shoulder,cuff,bends):
    """kolu merkez cizgisi boyunca bukup yeni konum ve t dondurur"""
    X=V.copy()
    if side=='R': X[:,0]=1001-X[:,0]
    A=np.array(shoulder,float);C=np.array(cuff,float);u=(C-A);Ln=np.hypot(*u);u/=Ln;nrm=np.array([-u[1],u[0]])
    r=X-A;t=r@u/Ln;w=r@nrm
    xs=(np.interp(X[:,1],np.r_[380,cl[:,1]],np.r_[300,cl[:,0]]) if len(cl)>2 else 500.); mk=(X[:,0]<xs+1)&(t>0)
    tt=np.linspace(0,1.25,500);ang=np.zeros(500)
    for t0,t1,a in bends:
        q=np.clip((tt-t0)/(t1-t0),0,1);ang+=np.radians(a)*q*q*(3-2*q)
    dirs=np.c_[u[0]*np.cos(ang)-u[1]*np.sin(ang),u[0]*np.sin(ang)+u[1]*np.cos(ang)]
    P=A+np.r_[[[0,0]],np.cumsum(dirs[:-1]*Ln*(tt[1]-tt[0]),0)]
    ti=t[mk]; p=np.c_[np.interp(ti,tt,P[:,0]),np.interp(ti,tt,P[:,1])];a=np.interp(ti,tt,ang)
    nn=np.c_[nrm[0]*np.cos(a)-nrm[1]*np.sin(a),nrm[0]*np.sin(a)+nrm[1]*np.cos(a)]
    X[mk]=p+nn*w[mk][:,None]
    if side=='R': X[:,0]=1001-X[:,0]
    return X,np.where(mk,t.clip(0,1),0)

def leg(V,side,hip,ank,bends):
    c=np.array([(500,0),(500,1400)],float)
    return sleeve(V,c,side,hip,ank,bends)
