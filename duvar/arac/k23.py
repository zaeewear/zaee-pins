import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='vnm-premium-tasli-oversize-tisort'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=2700,3000;z=Kagit(W,H,seed=231);a,m,L,R=hazir(S,2,2350,3,seed=2);m=np.uint8(nd.binary_fill_holes(m));L,R=bolge(a,m,3);h,w=m.shape;gx,gy=(W-w)//2,500;print(R,h,w)
z.gecis(a,m,L,R,gx,gy,b1=.10,b2=.19,eg_=.08,seed=5);z.yazi('kanat, taş taş',150,95,240,rot=2,kal=700,koyu=1);z.cizgi([(160,390),(650,375),(1180,350)],6,.95,tek=2);z.logo(lg,2130,175,410)
A,F_=z.bas();Image.fromarray(A).save('tex/k23.png');Image.fromarray(F_).save('tex/k23f.png')

b=al(S,2);H0,W0=b.shape[:2];q=b[int(.30*H0):int(.60*H0),int(.22*W0):int(.78*W0)].max(2);q=cv2.resize(q,(2400,int(2400*q.shape[0]/q.shape[1])),interpolation=cv2.INTER_CUBIC);q[:,2310:]=np.where(q[:,2310:]>235,0,q[:,2310:])
k=np.uint8(q>75);k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(17,17)));k=cv2.morphologyEx(k,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(7,7)));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.isin(l,[i for i in range(1,n) if st[i,4]>9000]).astype('u1');k=k|k[:,::-1] if 0 else k
k=np.uint8(cv2.GaussianBlur(k.astype('f4'),(0,0),7)>.5);h,w=k.shape;W,H=2800,2150;ox,oy=(W-w)//2,(H-h)//2+110
ln=cv2.GaussianBlur(cv2.morphologyEx(k,cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4'),(0,0),1.2);r=np.random.default_rng(3);Y,X=np.mgrid[:h,:w].astype('f4')
j1=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),40);j1/=j1.std();ln2=cv2.remap(ln,X+j1*4+3,Y-j1*3+4,1);tr=(np.sin((X*.62+Y)/9+j1*.5)>.55)*k*.30;g=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),1.1);g/=g.std()
K=np.clip(np.maximum(np.maximum(ln*1.1,ln2*.55),cv2.GaussianBlur(np.float32(tr),(0,0),1.3))*(.9+.28*g),0,1)
z=KaraKagit(W,H,seed=232);z.koy(K,None,ox,oy);z.yazi('taş dizilimi',130,70,180,rot=2,kal=700,koyu=1);z.logo(lg,W-500,125,350)
P,_=z.bas();Image.fromarray(P).save('tex/k23y.png')
# taş yerleri: altıgen ızgara, soldan 0.60'a kadar dolu
dt=cv2.distanceTransform(k,cv2.DIST_L2,5);s_=31;T=[]
for jj in range(int(h/(s_*.866))+1):
    for ii in range(int(w/s_)+2):
        x=ii*s_+(jj%2)*s_/2;y=jj*s_*.866
        if x<w and y<h and dt[int(y),int(x)]>8 and x<w*.60+r.normal(0,1)*60-(y/h-.4)*260:T.append(((x+ox)/W-.5,.5-(y+oy)/H))
np.save('tex/k23t.npy',np.array(T));print(len(T))
o=Image.new('RGB',(2100,1200));o.paste(Image.fromarray(A).resize((1080,1200)),(0,0));o.paste(Image.fromarray(P).resize((1010,776)),(1090,0));o.save('t5.jpg')
