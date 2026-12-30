import sys;sys.path.insert(0,'.')
from kagit import *
S='zstudio-premium-beanie';rng=np.random.default_rng(48)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
def kes(i):
    a=al(S,i);n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(cv2.GaussianBlur(a,(0,0),.8).min(2)>238),connectivity=4);k=np.ones(a.shape[:2],'u1')
    for q in range(1,n):
        x,y,w,h,ar=st[q]
        if x==0 or y==0 or x+w==a.shape[1]:k[l==q]=0
    n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());ys,xs=np.where(k);e=14;return a[ys.min()-e:ys.max()+e,xs.min()-e:xs.max()+e],k[ys.min()-e:ys.max()+e,xs.min()-e:xs.max()+e]
if len(sys.argv)>1:
    O=Image.new('RGB',(2000,400))
    for i in range(8,14):
        try:im=Image.fromarray(al(S,i));im.thumbnail((330,400));O.paste(im,((i-8)*333,0))
        except Exception as x:print(i,x)
    O.save('t7.jpg')
W,H=3700,1760;z=Kagit(W,H,seed=481)
for j,i in enumerate((3,8,0,7,9,4,6,5,2,10)):
    a,k=kes(i);w0=600;f=w0/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);h,w=a.shape[:2];m=np.clip(cv2.resize(k.astype('f4'),(w,h),interpolation=cv2.INTER_AREA)*1.8-.8,0,1);cx=480+(j%5)*685;px,py=int(cx-w/2),440+(j//5)*630+(570-h);print(i,h,w)
    z.F[py:py+h,px:px+w]=np.dstack([a/255.,m]);Y,X=np.mgrid[:h,:w].astype('f4');kn=cv2.GaussianBlur(cv2.morphologyEx(np.uint8(m>.5),cv2.MORPH_GRADIENT,np.ones((3,3),'u1')).astype('f4'),(0,0),.9);g=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),40);g/=g.std();K=np.maximum(cv2.remap(kn,X+g*3+5,Y+g*2+2,1),cv2.remap(kn,X-g*2-4,Y-3,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('tufting halı',150,70,225,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(600,332),(1040,316)],6,.95,tek=2);z.logo(lg,3110,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k48.png');Image.fromarray(F_).save('tex/k48f.png')
a,k=kes(3);h,w=a.shape[:2];g=cv2.GaussianBlur(a.astype('f4'),(0,0),w/300);y=np.uint8((g[...,1]>(195))&(cv2.erode(k,np.ones((31,31),'u1'))>0));n,l,st,_=cv2.connectedComponentsWithStats(y)
for q in range(1,n):
    if st[q,4]<w*w*.002:y[l==q]=0
M=np.uint8(k)+y;M=cv2.resize(M,(1200,int(1200*h/w)),interpolation=cv2.INTER_NEAREST);np.save('tex/k48.npy',M);print(M.shape,np.median(a[(k>0)&(y==0)],0),np.median(a[y>0],0))
O=Image.new('RGB',(2100,900));O.paste(Image.fromarray(A).resize((1200,571)),(0,0));O.paste(Image.fromarray(M*127).resize((880,int(880*h/w))),(1210,0));O.save('t6.jpg')
