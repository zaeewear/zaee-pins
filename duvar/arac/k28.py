import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='samuray-nakisli-oversize-double-zip-hoodie'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=2700,2900;z=Kagit(W,H,seed=281);a,m,L,R=hazir(S,3,2260,3,seed=2);m=np.uint8(nd.binary_fill_holes(m));L,R=bolge(a,m,3);h,w=m.shape;print(R,h,w)
z.gecis(a,m,L,R,(W-w)//2,450,b1=-.6,b2=-.5,eg_=.0,seed=6)
# sağ kol çizimde kalır: deseni sol kolda, o yüzden geçiş sağdan
Y,X=np.mgrid[:h,:w].astype('f4');from eskiz import kalem,keceli
def kenar(b,sd):
    r=np.random.default_rng(sd);v=(Y+X*.42)/34;return np.clip((b-r.normal(0,1,3000)[np.floor(v).astype(int)%3000]*.020-X/w)*w/3,0,1)
z.K[:]=0;z.C[:]=1;f=kenar(.835,4);c=kenar(.91,9);x,y=(W-w)//2,450;fm=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')).astype('f4'),(0,0),1.2)*f;z.koy(kalem(a,m,L,6),1-(1-keceli(m,L,R,6))*c[...,None],x,y);z.F[y:y+h,x:x+w]=np.dstack([a/255.,fm])
z.yazi('ağaç baskı kalıbı',140,95,220,rot=2,kal=700,koyu=1);z.cizgi([(150,375),(640,362),(1230,338)],6,.95,tek=2);z.logo(lg,2130,175,410)
A,F_=z.bas();Image.fromarray(A).save('tex/k28.png');Image.fromarray(F_).save('tex/k28f.png')
# kalıp: nakışın açık yerleri yüksek (mürekkepli), siyah zemin oyuk
b=al(S,3);h0,w0=b.shape[:2];q=b[int(.318*h0):int(.735*h0),int(.265*w0):int(.755*w0)];q=cv2.resize(q,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC);v=q.max(2).astype('f4')
al_=np.clip((v-62)/40,0,1);d=np.clip((cv2.GaussianBlur(v,(0,0),1.6)-cv2.GaussianBlur(v,(0,0),12))/26+.62,0,1);hh=al_*np.where(v>70,np.clip(d*1.4-.12,0,1),0);hh=cv2.GaussianBlur(hh,(0,0),1.3);H1,W1=hh.shape;print(H1,W1)
yy,xx=np.mgrid[:H1,:W1];hh[:int(.05*H1)]*=np.where(np.abs(xx[:int(.05*H1)]-W1*.5)<W1*.30,0,1)
hh=hh[:,::-1];np.save('tex/k28h.npy',hh.astype('f4'))   # baskı kalıbı ters oyulur
o=Image.new('RGB',(2100,1200));o.paste(Image.fromarray(A).resize((1100,1181)),(0,0));p=Image.fromarray(np.uint8(hh*255));p.thumbnail((1000,1200));o.paste(p,(1100,0));o.save('t5.jpg')
rd=np.uint8((q[...,0].astype(int)-q[...,2]>70)&(q[...,0].astype(int)-q[...,1]>70));rd=cv2.dilate(cv2.morphologyEx(rd,cv2.MORPH_CLOSE,np.ones((15,15),'u1')),np.ones((7,7),'u1'))[:,::-1];np.save('tex/k28c.npy',rd)
