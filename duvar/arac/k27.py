import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='anatolia-rug-oversize-ayarlanabilir-paca-esofman-alti'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=2500,3400;z=Kagit(W,H,seed=271);a=al(S,0);h0,w0=a.shape[:2];rng=np.random.default_rng(6)
v=cv2.GaussianBlur(a,(0,0),1).max(2);k=np.uint8(v<92);k[:int(.115*h0)]=0;k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax())
inv=np.uint8(k==0);n,l,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,0]>2 and st[i,1]>2 and st[i,0]+st[i,2]<w0-2 and st[i,1]+st[i,3]<h0-2:k[l==i]=1
ys,xs=np.where(k);e=16;y0,y1,x0,x1=ys.min()-e,ys.max()+e,xs.min()-e,xs.max()+e;a=a[y0:y1,x0:x1];k=k[y0:y1,x0:x1];
hh_,ww_=k.shape;q0=int(.74*hh_);yr=int(.49*ww_);al_=np.pad(k[q0:,:yr],80);k[q0:,:yr]=cv2.morphologyEx(al_,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(121,121)))[80:-80,80:-80]
k[:,:]=cv2.erode(k,np.ones((3,3)))
f=1640/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),3)>.5);print(h,w)
Y,X=np.mgrid[:h,:w].astype('f4');st_=rng.normal(0,1,900);ust=np.clip((Y-150-st_[np.int32((X+Y*.30)/30)]*42)/3,0,1);px,py=(W-w)//2,450
fm=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')).astype('f4'),(0,0),1.5)*ust;z.F[py:py+h,px:px+w]=np.dstack([a/255.,fm])
kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4'),(0,0),1.1);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();g=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),1.1);g/=g.std()
K=np.maximum(cv2.remap(kn,X+j*5+5,Y+j*3,1),cv2.remap(kn,X-j*4-3,Y+2,1)*.7);z.koy(np.clip(K*(.95+.25*g),0,1),None,px,py)
z.yazi('Anadolu kilimi',130,90,230,rot=2,kal=700,koyu=1);z.cizgi([(140,370),(600,358),(1150,335)],6,.95,tek=2);z.logo(lg,2010,170,370)
A,F_=z.bas();Image.fromarray(A).save('tex/k27.png');Image.fromarray(F_).save('tex/k27f.png')
# dokuma: motifin atkı atkı renk haritası
c=al(S,3)[:int(.925*h0),int(.07*w0):int(.835*w0)];PAL=np.array([(20,19,20),(150,22,30),(222,198,170),(226,222,212),(140,66,44)],'f4');NX,NY=112,int(112*1.62*c.shape[0]/c.shape[1]);print(c.shape,NY)
bl=cv2.GaussianBlur(c,(0,0),.8);s=cv2.resize(bl,(NX,NY),interpolation=cv2.INTER_AREA).astype('f4')
ch,cw=c.shape[:2];Yc,Xc=np.mgrid[:NY,:NX]
# siyah dışı alan: paça kenarının dışındaki beyaz zemin siyaha
gg=cv2.resize(np.uint8(c.min(2)>236),(NX,NY),interpolation=cv2.INTER_AREA);bgm=cv2.connectedComponents(np.uint8(cv2.resize(np.uint8(c.min(2)>232)*255,(NX,NY),interpolation=cv2.INTER_AREA)>150))[1]
kr=np.zeros((NY,NX),bool)
for q in set(bgm[:,:2].ravel())|set(bgm[:,-2:].ravel()):
    if q:kr|=bgm==q
mx=s.max(2,keepdims=True);sn=np.where(mx>70,s*np.minimum(2.2,215/np.maximum(mx,1)),s);D=((sn[:,:,None]-PAL[None,None])**2).sum(3);D[...,1]*=.7;T=D.argmin(2);T[mx[...,0]<82]=0;red=(s[...,0]>1.8*s[...,2])&(s[...,0]>75);T[red&(s[...,1]<.42*s[...,0])]=1;kr=nd.binary_dilation(kr,iterations=2);T[kr]=0;T[:,:3]=0;T[:,-3:]=0
np.save('tex/k27w.npy',T);P=np.uint8(PAL[T]);P=cv2.resize(P,(700,int(700*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_NEAREST)
o=Image.new('RGB',(1700,1200));o.paste(Image.fromarray(A).resize((882,1200)),(0,0));o.paste(Image.fromarray(P),(900,0));o.save('t5.jpg')
