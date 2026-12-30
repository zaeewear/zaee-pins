import sys,pickle;sys.path.insert(0,'.')
from kagit import *
S='star-premium-beanie';rng=np.random.default_rng(45)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3300,1960;z=Kagit(W,H,seed=451)
def kes(i):
    a=al(S,i);n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(cv2.GaussianBlur(a,(0,0),.8).min(2)>238),connectivity=4);k=np.ones(a.shape[:2],'u1')
    for q in range(1,n):
        x,y,w,h,ar=st[q]
        if x==0 or y==0 or x+w==a.shape[1]:k[l==q]=0
    n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());ys,xs=np.where(k);e=14;return a[ys.min()-e:ys.max()+e,xs.min()-e:xs.max()+e],k[ys.min()-e:ys.max()+e,xs.min()-e:xs.max()+e]
for j,i in enumerate((2,0,3,4,5,6,8,7)):
    a,k=kes(i);f=660/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);h,w=a.shape[:2];m=np.clip(cv2.resize(k.astype('f4'),(w,h),interpolation=cv2.INTER_AREA)*1.8-.8,0,1);cx=510+(j%4)*760;px,py=int(cx-w/2),470+(j//4)*715+(620-h);print(i,h,w)
    z.F[py:py+h,px:px+w]=np.dstack([a/255.,m]);Y,X=np.mgrid[:h,:w].astype('f4');kn=cv2.GaussianBlur(cv2.morphologyEx(np.uint8(m>.5),cv2.MORPH_GRADIENT,np.ones((3,3),'u1')).astype('f4'),(0,0),.9);g=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),40);g/=g.std();K=np.maximum(cv2.remap(kn,X+g*3+5,Y+g*2+2,1),cv2.remap(kn,X-g*2-4,Y-3,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('çivi ip',150,85,235,rot=2,kal=700,koyu=1);z.cizgi([(160,370),(380,360),(700,346)],6,.95,tek=2);z.logo(lg,2720,170,420)
A,F_=z.bas();Image.fromarray(A).save('tex/k45.png');Image.fromarray(F_).save('tex/k45f.png')
# --- desen çokgenleri
a,k=kes(2);h,w=a.shape[:2];g=cv2.GaussianBlur(a.min(2).astype('f4'),(0,0),w/260);y=np.uint8((g>135)&(cv2.erode(k,np.ones((41,41),'u1'))>0));cs=cv2.findContours(y,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);P=[]
O=np.zeros((h,w,3),'u1')
for c_,hi in zip(cs[0],cs[1][0]):
    if cv2.contourArea(c_)<w*w*.00025:continue
    p=cv2.approxPolyDP(c_,w*(.0042 if c_[:,0,1].mean()>h*.86 else .008),True)[:,0];P.append(dict(p=np.c_[(p[:,0]-w/2)/w,(h/2-p[:,1])/w],delik=hi[3]>=0));cv2.polylines(O,[p],True,(255,255,255),5);print(len(p),hi[3],cv2.contourArea(c_)/w/w)
pickle.dump(P,open('tex/k45.pkl','wb'));o=Image.new('RGB',(2100,900));o.paste(Image.fromarray(A).resize((1100,653)),(0,0));o.paste(Image.fromarray(O).resize((950,int(950*h/w))),(1120,0));o.save('t6.jpg')
