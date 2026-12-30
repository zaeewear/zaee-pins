import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='tribal-star-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=2700,3000;z=Kagit(W,H,seed=301);rng=np.random.default_rng(3)
def kes(i,w_):
    a=al(S,i);h0,w0=a.shape[:2];f=w_/(w0*.76);a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);k=np.uint8(cv2.GaussianBlur(a,(0,0),1).min(2)<238);n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());k=np.uint8(cv2.GaussianBlur(k.astype('f4'),(0,0),1.5)>.5)
    inv=np.uint8(k==0);n,l,st,_=cv2.connectedComponentsWithStats(inv)
    for q in range(1,n):
        if st[q,4]<900*f*f and st[q,1]<.75*k.shape[0]:k[l==q]=1
    ys,xs=np.where(k);e=10;c=slice(ys.min()-e,ys.max()+e),slice(xs.min()-e,xs.max()+e);return a[c],k[c]
YER=[(6,330,450),(4,1000,430),(5,1670,450),(0,640,1690),(7,1360,1690)]
for i,x,y in YER:
    a,m=kes(i,740);h,w=m.shape;fm=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),'u1')).astype('f4'),(0,0),1.0);x-=30;z.F[y:y+h,x:x+w]=np.dstack([a/255.,fm]);print(i,h,w)
    kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4'),(0,0),1.0);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),35);j/=j.std();Y,X=np.mgrid[:h,:w].astype('f4');K=np.maximum(cv2.remap(kn,X+j*2+4,Y+j*2+1,1),cv2.remap(kn,X-j*1.6-3,Y-2,1)*.7);z.koy(np.clip(K,0,1),None,x,y)
z.yazi('yıldız arma',130,90,230,rot=2,kal=700,koyu=1);z.cizgi([(140,372),(500,362),(960,342)],6,.95,tek=2);z.logo(lg,2160,170,390)
A,F_=z.bas();Image.fromarray(A).save('tex/k30.png');Image.fromarray(F_).save('tex/k30f.png')
a=al(S,4);h0,w0=a.shape[:2];s=a[int(.29*h0):int(.37*h0),int(.655*w0):int(.75*w0)];s=cv2.resize(s,None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC).max(2);yz=np.uint8(cv2.GaussianBlur(s,(0,0),4)>125);n,l,st,_=cv2.connectedComponentsWithStats(yz);print([tuple(q) for q in st[1:]]);np.save('tex/k30y.npy',yz)
o=Image.new('RGB',(2000,1200));o.paste(Image.fromarray(A).resize((1080,1200)),(0,0));p=Image.fromarray(yz*255);p.thumbnail((900,900));o.paste(p,(1090,0));o.save('t5.jpg')
