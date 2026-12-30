import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='alone-sovalye-baggy-esofman-alti'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3600,2700;z=Kagit(W,H,seed=251);a0=al(S,0);h0,w0=a0.shape[:2];rng=np.random.default_rng(5)
# sağ sayfa: nakışlı paça
x0,x1,y0,y1=int(.49*w0),int(.87*w0),int(.29*h0),int(.965*h0);a=a0[y0:y1,x0:x1];v=cv2.GaussianBlur(a,(0,0),1).max(2);k=np.uint8(v<95)
k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());k=np.uint8(nd.binary_fill_holes(k))
sat=a.max(2).astype(int)-a.min(2);pk=np.uint8((sat>45));k=cv2.morphologyEx(k|pk,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(25,25)));k=np.uint8(nd.binary_fill_holes(k));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());k=cv2.erode(k,np.ones((3,3)));yy=np.where(v[:,: 6].min(1)>150)[0]
f=2080/a.shape[0];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),3)>.5)
Y,X=np.mgrid[:h,:w].astype('f4');st_=rng.normal(0,1,400);ust=np.clip((Y-150-st_[np.int32((X+Y*.30)/30)]*42+X*.10)/3,0,1);px,py=1800+(1800-w)//2+20,400
fm=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')).astype('f4'),(0,0),1.6)*ust;z.F[py:py+h,px:px+w]=np.dstack([a/255.,fm])
kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4'),(0,0),1.1);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();g=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),1.1);g/=g.std()
K=np.maximum(cv2.remap(kn,X+j*5+5,Y+j*3,1),cv2.remap(kn,X-j*4-3,Y+2,1)*.7);K[:40]=0;z.koy(np.clip(K*(.95+.25*g),0,1),None,px,py)
# sol sayfa: sulu boya eskiz
x0,x1,y0,y1=int(.500*w0),int(.858*w0),int(.375*h0),int(.893*h0);b=a0[y0:y1,x0:x1];f=2020/b.shape[0];b=cv2.resize(b,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=b.shape[:2];q=cv2.bilateralFilter(b,9,30,9);v=q.max(2).astype('f4');Y,X=np.mgrid[:h,:w].astype('f4')
dis=cv2.resize(cv2.erode(k,np.ones((9,9)))[int((.375-.29)*h0):int((.375-.29)*h0)+y1-y0,int(.01*w0):int(.01*w0)+x1-x0].astype('f4'),(w,h))>.5
al_=np.clip((v-44)/36,0,1)*dis;al_=cv2.GaussianBlur(al_,(0,0),1.2);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();g=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),1.1);g/=g.std()
ed=cv2.morphologyEx(np.uint8(al_>.5),cv2.MORPH_GRADIENT,np.ones((3,3),'u1')).astype('f4');gg=cv2.GaussianBlur(q.astype('f4').mean(2),(0,0),1.5);ic=np.clip(np.hypot(cv2.Sobel(gg,5,1,0),cv2.Sobel(gg,5,0,1))/90-.35,0,1)*(al_>.3)*.5
K=cv2.GaussianBlur(np.maximum(ed,ic),(0,0),1.0);K=np.clip(cv2.remap(K,X+j*2,Y+j*1.5,1)*(1.0+.28*g),0,1)*.9
# boya: sol üstten sağ alta azalır, kenarda koyulaşan sulu boya
cz=np.clip((1.0-(Y/h)*.72-(X/w)*.62+j*.045)*9,0,1);leke=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),18);leke/=leke.std();C=np.clip(q/255.,0,1).astype('f4');C=1-(1-C)*np.clip(.82+.13*leke,.45,1.05)[...,None];boy=cv2.GaussianBlur(al_,(0,0),2.2);boy=cv2.remap(boy,X+j*3-4,Y+j*3+3,1);C=1-(1-C)*(boy*cz)[...,None]
z.koy(K,C,(1800-w)//2-10,420)
z.yazi('şövalye & sakura',130,90,210,rot=2,kal=700,koyu=1);z.cizgi([(140,345),(600,335),(1180,312)],6,.95,tek=2);z.logo(lg,3080,150,380)
for q_,c in enumerate([(244,150,180),(238,234,230),(110,62,44),(92,98,58),(196,186,160)]):z.boya(1905,560+q_*150,150,95,c,seed=q_+2)
A,F_=z.bas();Image.fromarray(A).save('tex/k25.png');Image.fromarray(F_).save('tex/k25f.png');Image.fromarray(A).resize((1600,1200)).save('t5.jpg')
