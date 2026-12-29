import sys;sys.path.insert(0,'.')
from kagit import *
S='samuray-nakisli-oversize-double-zip-hoodie'
W,H=2900,3640;z=Kagit(W,H,seed=31);a,m,L,R=hazir(S,3,2500,3,seed=2);h,w=m.shape;print(h,w,R);gx,gy=(W-w)//2,600
q=cv2.GaussianBlur(a,(0,0),2).astype('f4');nk=((q.max(2)-q.min(2)>38)|(q.max(2)>95))&(m>0);b=a.copy();b[~nk]=60;L1=np.where(m>0,0,255).astype(np.uint8);K=np.maximum(kalem(b,m,L1,4,tone=.62),0)
C=keceli(m,L1,[(58,58,62)],5);Y,X=np.mgrid[:h,:w].astype('f4');u=X/w+.10*(Y/h-.5)
def kenar(b_,sd):
    r=np.random.default_rng(sd);v=(Y+X*.42)/34;qq=r.normal(0,1,3000)[np.floor(v).astype(int)%3000]*.020+gur(sd,(h,w),240)*.006;return np.clip((u-b_-qq)*w/3,0,1)
f_=kenar(.40,8);fm=cv2.GaussianBlur(cv2.erode(m,np.ones((7,7),np.uint8)).astype('f4'),(0,0),1.3)*f_
# sol yarı: karakalem, nakış renkleri ipliğe göre hafifçe boyalı
kir=((q[...,0]-q[...,1]>55)&(m>0)).astype('f4');kir=cv2.GaussianBlur(kir,(0,0),2)[...,None]
z.koy(K,1-kir*(1-np.array([214,52,56],'f4')/255),gx,gy);z.F[gy:gy+h,gx:gx+w]=np.dstack([a.astype('f4')/255,fm])
z.yazi('hangi iplik?',140,110,270,rot=2,kal=700,koyu=1);z.cizgi([(150,410),(700,390),(1330,360)],6,.95,tek=2)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();z.logo(lg.crop(b_),2290,190,450)
z.yazi('çiçekler',190,820,130,rot=3,koyu=1);z.cizgi([(420,960),(560,1040),(760,gy+h*.36)],5,.85,ok=True)
for i,(c,ad) in enumerate([((186,26,34),'kırmızı'),((196,168,138),'bej'),((112,78,52),'kahve'),((236,232,224),'kırık beyaz')]):z.boya(230+i*640,gy+h+90,420,150,c,seed=i+3);z.yazi(ad,250+i*640,gy+h+270,115,rot=(1,-1,2,0)[i],koyu=1)
A,F_=z.bas();Image.fromarray(A).save('tex/k7.png');Image.fromarray(F_).save('tex/k7f.png');Image.fromarray(A).resize((1036,1250)).save('t5.jpg')
