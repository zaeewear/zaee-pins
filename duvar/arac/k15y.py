import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
i=np.load('v4/k15ink.npy');h,w=i.shape;c=np.array([i[int(h*.7):int(h*.8),x].sum() for x in range(w)]).argmax();print(c,w)
z0=c-13,c+14;i[:,z0[0]:z0[1]]=0
i[:int(h*.29)]=0;s=w/1080
l,n=nd.label(i,np.ones((3,3)));o=nd.find_objects(l);sz=np.bincount(l.ravel());ok=sz>260
for k,q in enumerate(o,1):
    y=(q[0].start+q[0].stop)/2/s;x=(q[1].start+q[1].stop)/2/s
    if x>980 or y>690 and x>300 or (600<y and 330<x<720 and sz[k]<2500):ok[k]=False
ok[0]=False;i=np.uint8(ok[l])
# fermuarın böldüğü ve dikişe denk gelen çizgileri birleştir
f=cv2.morphologyEx(i,cv2.MORPH_CLOSE,np.ones((3,41),'u1'));r=slice(z0[0]-4,z0[1]+4);i[:,r]|=f[:,r]
i=cv2.morphologyEx(i,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(17,17)))
P=np.array([(82,664),(70,688),(61,716),(60,742)])*s
t=np.linspace(0,1,60)[:,None];C=(1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]
for (x,y),q in zip(C,t[:,0]):cv2.circle(i,(int(x),int(y)),int(6+7*q),1,-1)
ys,xs=np.where(i);i=i[ys.min():ys.max()+1,xs.min():xs.max()+1]
W,H=3500,2100;z=Kagit(W,H,seed=33);w=2850;h=int(i.shape[0]*w/i.shape[1]);i=cv2.resize(i.astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC);i=cv2.copyMakeBorder(i,40,40,40,40,0);h,w=i.shape;i=cv2.GaussianBlur(i,(0,0),5.5);i=np.clip((i-.42)*7,0,1)
r=np.random.default_rng(3);t=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),40);t/=t.std();ton=.93+.05*np.clip(t,-1,1)
x0,y0=(W-w)//2,(H-h)//2+60
for q in(.30,.62):z.cizgi([(130,y0+int(h*q)),(1700,y0+int(h*q)-4),(3370,y0+int(h*q)-6)],2,.30)
z.koy(np.clip(i*ton,0,1),None,x0,y0);z.C[y0:y0+h,x0:x0+w]*=1-i[...,None]*.62
for _ in range(14):
    x,y=r.uniform(250,3300),r.uniform(1650,1980);a=np.zeros((60,60),'f4');cv2.circle(a,(30,30),int(r.uniform(3,13)),1,-1);z.koy(cv2.GaussianBlur(a,(0,0),1.5)*.95,None,int(x),int(y))
z.logo(lg,3010,150,330);A,_=z.bas();Image.fromarray(A).save('tex/k15y.png');Image.fromarray(A).resize((1400,840)).save('t5.jpg')
