import sys;sys.path.insert(0,'.')
from kagit import *
S='zaee-star-premium-oversize-triko-kazak';rng=np.random.default_rng(47)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3700,1950;z=Kagit(W,H,seed=471)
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
P1=((.10,.01,.90,.99),.985,((.5,.55,.20,.22),(.5,.12,.06,.06),(.5,.93,.18,.05)))
for i,cx,p in((0,680,P1),(2,1850,P1),(7,3020,P1)):
    a,k=kes(i,*p);f=1480/a.shape[0];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),2)>.5);px,py=int(cx-w/2),H-h;print(i,h,w)
    al_=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),'u1'),borderValue=1).astype('f4'),(0,0),1.1);z.F[py:py+h,px:px+w]=np.where((al_>z.F[py:py+h,px:px+w,3])[...,None],np.dstack([a/255.,al_]),z.F[py:py+h,px:px+w])
    Y,X=np.mgrid[:h,:w].astype('f4');kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((4,4),'u1')).astype('f4'),(0,0),1.);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();K=np.maximum(cv2.remap(kn,X+j*4+6,Y+j*2,1),cv2.remap(kn,X-j*3-5,Y-3,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('boncuk',150,60,215,rot=2,kal=700,koyu=1);z.cizgi([(160,318),(400,308),(760,294)],6,.95,tek=2);z.logo(lg,3090,130,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k47.png');Image.fromarray(F_).save('tex/k47f.png')

a=al(S,0);h0,w0=a.shape[:2];c=a[int(.33*h0):int(.67*h0),int(.27*w0):int(.74*w0)];y=np.uint8(cv2.GaussianBlur(c.min(2).astype('f4'),(0,0),4)>115);n,l,st,_=cv2.connectedComponentsWithStats(y);
for q in range(1,n):
    if st[q,4]<4000:y[l==q]=0
ys,xs=np.where(y);y=y[ys.min():ys.max()+1,xs.min():xs.max()+1];print(y.shape);NX,NY=88,82;s_=np.zeros((NY,NX),'u1');gw=70;gh=round(gw*y.shape[0]/y.shape[1]);print(gh);r=cv2.resize(y.astype('f4'),(gw,gh),interpolation=cv2.INTER_AREA)>.5;oy=(NY-gh)//2;ox=(NX-gw)//2;s_[oy:oy+gh,ox:ox+gw]=r;np.save('tex/k47.npy',s_)
O=Image.new('RGB',(2100,900));O.paste(Image.fromarray(A).resize((1300,685)),(0,0));O.paste(Image.fromarray(s_*255).resize((780,727),0),(1310,0));O.save('t6.jpg')
