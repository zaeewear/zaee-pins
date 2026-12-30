import sys;sys.path.insert(0,'.')
from kagit import *
S='desert-landscape-kadife-oversize-bomber-ceket';rng=np.random.default_rng(42)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=2700,2350;z=Kagit(W,H,seed=421)
def kes(i,rc,alt,sure):
    a=al(S,i);h0,w0=a.shape[:2];f=900/w0;s=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);hh,ww=s.shape[:2];g=np.full((hh,ww),cv2.GC_BGD,'u1');x0,y0,x1,y1=[int(v) for v in(rc[0]*ww,rc[1]*hh,rc[2]*ww,rc[3]*hh)];g[y0:y1,x0:x1]=cv2.GC_PR_FGD
    lab=cv2.cvtColor(s,cv2.COLOR_RGB2LAB).astype('f4');sat=np.hypot(lab[...,1]-128,lab[...,2]-128);duz=cv2.GaussianBlur(np.float32((sat<11)&(lab[...,0]>140)),(0,0),4);g[(duz>.93)&(g==3)]=cv2.GC_PR_BGD
    for (cx,cy,rx,ry) in sure:cv2.ellipse(g,(int(cx*ww),int(cy*hh)),(int(rx*ww),int(ry*hh)),0,0,360,cv2.GC_FGD,-1)
    cv2.grabCut(s[...,::-1].copy(),g,None,np.zeros((1,65)),np.zeros((1,65)),7,cv2.GC_INIT_WITH_MASK);k=np.uint8((g==1)|(g==3));k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3),'u1'));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax())
    n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(k==0),connectivity=4)
    for q in range(1,n):
        if st[q,4]<500:k[l==q]=1
    m=cv2.resize(cv2.GaussianBlur(k.astype('f4'),(0,0),1.2),(w0,h0),interpolation=cv2.INTER_CUBIC);m=np.uint8(m>.55);m[int(alt*h0):]=0;ys,xs=np.where(m);e=12
    return a[max(0,ys.min()-e):ys.max()+1,max(0,xs.min()-e):xs.max()+e],m[max(0,ys.min()-e):ys.max()+1,max(0,xs.min()-e):xs.max()+e]
for i,cx,p in((0,725,((.09,.02,.90,.99),.985,((.5,.60,.22,.16),(.5,.22,.07,.08),(.5,.93,.20,.05)))),(3,1990,((.24,.01,.74,.80),.58,((.5,.28,.10,.12),(.5,.06,.05,.03),(.5,.55,.10,.05))))):
    a,k=kes(i,*p);f=1720/a.shape[0];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),2)>.5);px,py=int(cx-w/2),H-h;print(i,h,w)
    al_=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),'u1'),borderValue=1).astype('f4'),(0,0),1.1);z.F[py:py+h,px:px+w]=np.where((al_>z.F[py:py+h,px:px+w,3])[...,None],np.dstack([a/255.,al_]),z.F[py:py+h,px:px+w])
    Y,X=np.mgrid[:h,:w].astype('f4');kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((4,4),'u1')).astype('f4'),(0,0),1.);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();K=np.maximum(cv2.remap(kn,X+j*4+6,Y+j*2,1),cv2.remap(kn,X-j*3-5,Y-3,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('kum',150,85,240,rot=2,kal=700,koyu=1);z.cizgi([(160,370),(330,360),(560,346)],6,.95,tek=2);z.logo(lg,2130,175,410)
A,F_=z.bas();Image.fromarray(A).save('tex/k42.png');Image.fromarray(F_).save('tex/k42f.png')
b=al(S,3);c=b[int(.187*3386):int(.393*3386),int(.352*2419):int(.660*2419)];print(c.shape);Image.fromarray(c).save('tex/k42c.png')
O=Image.new('RGB',(2100,1000));O.paste(Image.fromarray(A).resize((1100,957)),(0,0));p=Image.fromarray(c);O.paste(p.resize((980,int(980*p.height/p.width))),(1110,0));O.save('t6.jpg')
# --- kum tablosu
from scipy.spatial import cKDTree
hc,wc=c.shape[:2];c=c[int(.045*hc):int(.995*hc),int(.115*wc):int(.905*wc)];ca=cv2.bilateralFilter(c,7,38,5);f=900/ca.shape[1];ca=cv2.resize(ca,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);ca=cv2.bilateralFilter(ca,9,30,7);hh,ww=ca.shape[:2]
L=cv2.cvtColor(ca,cv2.COLOR_RGB2LAB).astype('f4');q=L.reshape(-1,3)*np.array([1,1.5,1.5],'f4');cv2.setRNGSeed(5);_,lb,ce=cv2.kmeans(q,9,None,(3,40,.5),3,cv2.KMEANS_PP_CENTERS);lb=lb.reshape(hh,ww)
pal=np.array([ca[lb==i].mean(0) for i in range(9)],'f4');g_=pal.mean(1,keepdims=True);pal=(g_+(pal-g_)*1.18).clip(8,250);print(ww,hh,np.uint8(pal).tolist(),[int((lb==i).mean()*100) for i in range(9)])
U=3;WW,HH=ww*U,hh*U;n=int(ww*hh*.55);pt=np.c_[rng.uniform(0,WW,n),rng.uniform(0,HH,n)]
Y,X=np.mgrid[:HH,:WW];d,ix=cKDTree(pt).query(np.c_[X.ravel(),Y.ravel()],k=1,workers=4);d=d.reshape(HH,WW).astype('f4');ix=ix.reshape(HH,WW)
gx=np.clip((pt[:,0]+rng.normal(0,2.2,n))/U,0,ww-1).astype(int);gy=np.clip((pt[:,1]+rng.normal(0,2.2,n))/U,0,hh-1).astype(int);gl=lb[gy,gx]
gc=pal[gl]*(1+rng.normal(0,.13,n))[:,None]+rng.normal(0,5,(n,3));sp=rng.random(n);gc[sp<.035]=gc[sp<.035]*1.35+18;gc[sp>.97]*=.55
# henüz dökülmemiş sağ alt köşe: çizimi görünür
gg=lambda s:(lambda t:t/t.std())(cv2.GaussianBlur(rng.normal(0,1,(HH//6,WW//6)).astype('f4'),(0,0),s));e_=cv2.resize(gg(9)*.035+gg(3)*.012,(WW,HH),interpolation=cv2.INTER_CUBIC);yer=(X/WW*1.0+Y/HH*.86-1.36+e_).astype('f4');gp=yer[np.clip(pt[:,1],0,HH-1).astype(int),np.clip(pt[:,0],0,WW-1).astype(int)]
var=rng.random(n)>1/(1+np.exp(-gp/.016))*.985;var&=~((gp>.10)&(rng.random(n)>.35));V_=var[ix]
kag=np.array([232,224,206],'f4')+cv2.resize(gg(1),(WW,HH))[...,None]*3.5;Ls=cv2.resize(lb.astype('u1'),(WW,HH),interpolation=cv2.INTER_NEAREST);koyu=np.isin(Ls,np.argsort(pal.sum(1))[:3]).astype('f4');koyu=cv2.GaussianBlur(koyu,(0,0),5)>.5;ko2=cv2.GaussianBlur(np.isin(Ls,np.argsort(pal.sum(1))[:6]).astype('f4'),(0,0),7)>.5
kz=np.maximum(cv2.GaussianBlur(cv2.morphologyEx(np.uint8(koyu),cv2.MORPH_GRADIENT,np.ones((3,3),'u1')).astype('f4'),(0,0),1),.6*cv2.GaussianBlur(cv2.morphologyEx(np.uint8(ko2),cv2.MORPH_GRADIENT,np.ones((3,3),'u1')).astype('f4'),(0,0),1));kag=kag*(1-.62*np.clip(kz,0,1))[...,None]
yk=np.sqrt(np.clip(1-(d/3.0)**2,0,1));o_=gc[ix]*(.62+.38*yk)[...,None];C=np.where(V_[...,None],o_,kag);Image.fromarray(np.uint8(C.clip(0,255))).save('tex/k42k.png')
sinif=rng.uniform(.3,1,9)[Ls].astype('f4');yum=cv2.GaussianBlur(sinif,(0,0),9)*.55+cv2.GaussianBlur(rng.normal(0,1,(HH,WW)).astype('f4'),(0,0),30)*8;do=cv2.GaussianBlur(V_.astype('f4'),(0,0),7);buy=np.clip(yum+.5,0,1.4)*do;np.save('tex/k42h.npy',cv2.resize(buy,(ww//2,hh//2),interpolation=cv2.INTER_AREA))
bp=V_*(.35+.65*yk*rng.uniform(.6,1,n)[ix]);Image.fromarray(np.uint8(bp*255)).save('tex/k42b.png');np.save('tex/k42p.npy',pal);print(WW,HH)
O=Image.new('RGB',(2100,1180));p=Image.open('tex/k42k.png');O.paste(p.resize((1000,int(1000*HH/WW)),Image.LANCZOS),(0,0));O.paste(p.crop((1400,1500,2500,2600)),(1010,0));O.save('t6.jpg')
