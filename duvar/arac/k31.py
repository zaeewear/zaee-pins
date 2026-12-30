import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='alpine-eagle-nakisli-premium-baggy-ayarlanabilir-esofman-alti'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=2500,3400;z=Kagit(W,H,seed=311);a=al(S,0);h0,w0=a.shape[:2];rng=np.random.default_rng(6)
v=cv2.GaussianBlur(a,(0,0),1).max(2);k=np.uint8(v<92);k[:int(.118*h0)]=0;k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax())
b_g=np.uint8(cv2.GaussianBlur(a,(0,0),.8).min(2)>229);n,l,st,_=cv2.connectedComponentsWithStats(b_g,connectivity=4);kn_=set(l[:,0])|set(l[-1]);kn_|={i for i in range(1,n) if st[i,4]>2500 and st[i,3]>300};dis=np.isin(l,[q for q in kn_ if q])&(b_g>0);el=np.uint8(~dis);el=cv2.morphologyEx(el,cv2.MORPH_OPEN,np.ones((3,3),'u1'));a_i=cv2.GaussianBlur(a,(0,0),1).astype(int);dol=((a_i.max(2)-a_i.min(2)>22)|(a_i.max(2)<125));el[1290:]&=np.uint8(dol[1290:]);el[1290:]=cv2.morphologyEx(el[1290:],cv2.MORPH_CLOSE,np.ones((9,9),'u1'));R_0,R_1=int(.40*h0),1358;k[R_0:R_1,:int(.503*w0)]=el[R_0:R_1,:int(.503*w0)];n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax())
inv=np.uint8(k==0);n,l,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,0]>2 and st[i,1]>2 and st[i,0]+st[i,2]<w0-2 and st[i,1]+st[i,3]<h0-2:k[l==i]=1
ys,xs=np.where(k);e=16;y0,y1,x0,x1=ys.min()-e,ys.max()+e,xs.min()-e,xs.max()+e;a=a[y0:y1,x0:x1];k=k[y0:y1,x0:x1];
hh_,ww_=k.shape;q0=int(.30*hh_)
for A_ in(slice(0,ww_//2-6),slice(ww_//2+6,ww_)):
    al_=np.pad(k[q0:,A_],80);k[q0:,A_]=cv2.morphologyEx(al_,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)))[80:-80,80:-80]
k[:,:]=cv2.erode(k,np.ones((3,3)))
f=1640/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),3)>.5);print(h,w)
Y,X=np.mgrid[:h,:w].astype('f4');st_=rng.normal(0,1,900);ust=np.clip((Y-150-st_[np.int32((X+Y*.30)/30)]*42)/3,0,1);px,py=(W-w)//2,450
fm=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')).astype('f4'),(0,0),1.5)*ust;z.F[py:py+h,px:px+w]=np.dstack([a/255.,fm])
kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4'),(0,0),1.1);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();g=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),1.1);g/=g.std()
K=np.maximum(cv2.remap(kn,X+j*5+5,Y+j*3,1),cv2.remap(kn,X-j*4-3,Y+2,1)*.7);z.koy(np.clip(K*(.95+.25*g),0,1),None,px,py)
z.yazi('kâğıt kesim',130,90,230,rot=2,kal=700,koyu=1);z.cizgi([(140,370),(600,358),(1000,338)],6,.95,tek=2);z.logo(lg,2010,170,370)
A,F_=z.bas();Image.fromarray(A).save('tex/k31.png');Image.fromarray(F_).save('tex/k31f.png')


c=al(S,3).copy();H0,W0=c.shape[:2];bg=np.uint8(c.min(2)>236);n,l,st,_=cv2.connectedComponentsWithStats(bg)
for i in range(1,n):
    if st[i,4]>6000:c[cv2.dilate(np.uint8(l==i),np.ones((13,13),'u1'))>0]=(14,14,15)
c=c[:,132:988];c=cv2.copyMakeBorder(c,46,0,0,0,cv2.BORDER_CONSTANT,value=(14,14,15));c=cv2.resize(c,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);print(c.shape)
b=cv2.bilateralFilter(cv2.medianBlur(c,9),0,40,9);b=cv2.pyrMeanShiftFiltering(b[...,::-1].copy(),14,34)[...,::-1]
#        renk              kat
PAL=[((16,16,18),0),((66,122,186),2),((38,76,130),1),((232,232,230),4),((170,172,170),3),((196,150,110),3),((140,92,54),2),((92,46,22),4),((222,184,140),5),((132,134,44),3),((92,98,34),2),((34,92,46),5),((22,58,32),4),((226,170,42),6),((172,30,34),6),((176,170,70),4)]
lab=lambda v:cv2.cvtColor(np.uint8(v),cv2.COLOR_RGB2LAB).astype('f4')
B=lab(b);PL=lab(np.array([[p[0] for p in PAL]]))[0];D=np.stack([cv2.boxFilter(((B-q)**2*np.array([.7,1.6,1.6])).sum(2)**.5,-1,(9,9)) for q in PL],2);T=np.uint8(D.argmin(2))
for it in range(3):
    C=np.stack([cv2.GaussianBlur(np.float32(T==i),(0,0),3.2) for i in range(len(PAL))],2);T=np.uint8(C.argmax(2))
for i in range(len(PAL)):   # ufacık parçaları komşusuna kat
    n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(T==i),connectivity=4);kk=np.isin(l,np.where(st[:,4]<260)[0])&(T==i)
    if kk.any():
        C=np.stack([cv2.GaussianBlur(np.float32((T==j)&~kk),(0,0),5) for j in range(len(PAL))],2);T[kk]=C.argmax(2)[kk]
C=np.stack([cv2.GaussianBlur(np.float32(T==i),(0,0),2.4) for i in range(len(PAL))],2);T=np.uint8(C.argmax(2));np.save('tex/k31t.npy',T)
rgb=np.array([p[0] for p in PAL],'u1')[T];print(np.bincount(T.ravel()))
o=Image.new('RGB',(2100,1500));o.paste(Image.fromarray(A).resize((900,1224)),(0,0));p=Image.fromarray(rgb);p.thumbnail((1200,1500));o.paste(p,(920,0));o.save('t5.jpg')
