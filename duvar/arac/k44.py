import sys;sys.path.insert(0,'.')
from kagit import *
S='star-baskili-crossbody-bag';rng=np.random.default_rng(44)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3000,2150;z=Kagit(W,H,seed=441)
def kon(a,m,px,py):
    h,w=m.shape;al_=cv2.GaussianBlur(m.astype('f4'),(0,0),1.1);z.F[py:py+h,px:px+w]=np.dstack([a/255.,al_])
    Y,X=np.mgrid[:h,:w].astype('f4');kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((4,4),'u1')).astype('f4'),(0,0),1.);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();K=np.maximum(cv2.remap(kn,X+j*4+6,Y+j*2,1),cv2.remap(kn,X-j*3-5,Y-3,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
# çanta: beyaz zemin, askı araları da boş
a=al(S,0);G=cv2.GaussianBlur(a,(0,0),.7);n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(G.min(2)>236),connectivity=4);k=np.ones(a.shape[:2],'u1')
for q in range(1,n):
    if st[q,4]>400:k[l==q]=0
yil=[q for q in range(1,n) if st[q,4]>120 and 560<st[q,0]<760 and 720<st[q,1]<960]
for q in yil:k[l==q]=1
n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());k=cv2.erode(k,np.ones((3,3)));ys,xs=np.where(k);e=14;a=a[ys.min()-e:ys.max()+e,xs.min()-e:xs.max()+e];k=k[ys.min()-e:ys.max()+e,xs.min()-e:xs.max()+e]
f=1560/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(a.shape[1],a.shape[0])),(0,0),1.5)>.5);print(m.shape);kon(a,m,150,2150-m.shape[0]-240)
# model
a=al(S,2);h0,w0=a.shape[:2];G=cv2.GaussianBlur(a,(0,0),.8).astype('f4');g=np.full((h0,w0),cv2.GC_PR_BGD,'u1');mn=G.min(2);g[mn<238]=cv2.GC_PR_FGD;g[mn<200]=cv2.GC_FGD;g[:,:40]=g[:,-20:]=0;g[:8]=0;g[int(.35*h0):int(.8*h0),int(.35*w0):int(.68*w0)]=1;g[mn>251.5]=np.where(g[mn>251.5]==1,1,0)
n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(mn>250.5),connectivity=4);k=np.ones((h0,w0),'u1')
for q in range(1,n):
    x,y,w,h,ar=st[q]
    if (x==0 or y==0 or x+w==w0) and ar>100:k[l==q]=0
print('bg',np.median(G[:40,:40].reshape(-1,3),0),k.mean());k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((7,7),'u1'));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());k=cv2.erode(k,np.ones((3,3)),borderValue=1);xs=np.where(k.any(0))[0];ys=np.where(k.any(1))[0];y0=max(0,ys.min()-14);a=a[y0:,xs.min()-14:xs.max()+14];k=k[y0:,xs.min()-14:xs.max()+14]
f=1740/a.shape[0];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(a.shape[1],a.shape[0])),(0,0),1.5)>.5);print(m.shape);kon(a,m,2310-m.shape[1]//2,2150-m.shape[0])
z.yazi('mühür',150,85,240,rot=2,kal=700,koyu=1);z.cizgi([(160,375),(380,364),(700,348)],6,.95,tek=2);z.logo(lg,1190,175,400)
A,F_=z.bas();Image.fromarray(A).save('tex/k44.png');Image.fromarray(F_).save('tex/k44f.png')
# yıldız
a=al(S,0);c=a[740:950,530:775].astype('f4').max(2);q=8;v=cv2.resize(c,None,fx=q,fy=q,interpolation=cv2.INTER_CUBIC);y=np.uint8(cv2.GaussianBlur(v,(0,0),4)>150);n,l,st,_=cv2.connectedComponentsWithStats(y)
for i in range(1,n):
    if st[i,4]<1500:y[l==i]=0
cs=cv2.findContours(y,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0];y=np.zeros_like(y)
for c_ in cs:
    p_=cv2.approxPolyDP(c_,14,True);print(len(p_));cv2.fillPoly(y,[p_],1)
ys,xs=np.where(y);y=y[ys.min():ys.max()+1,xs.min():xs.max()+1];s=max(y.shape);T=np.zeros((s,s),'u1');T[(s-y.shape[0])//2:(s-y.shape[0])//2+y.shape[0],(s-y.shape[1])//2:(s-y.shape[1])//2+y.shape[1]]=y;print('yildiz',s);Image.fromarray(T*255).save('tex/k44y.png')
O=Image.new('RGB',(2000,900),(90,90,90));O.paste(Image.fromarray(A).resize((1250,896)),(0,0));O.paste(Image.fromarray(T*255).resize((600,600)),(1300,50));O.save('t6.jpg')
