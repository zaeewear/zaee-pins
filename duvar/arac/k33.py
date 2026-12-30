import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='graffiti-desenli-oversize-triko-kazak'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
a0=al(S,0);a=a0.copy();h0,w0=a.shape[:2];rng=np.random.default_rng(6);print(a.shape)
G=cv2.GaussianBlur(a,(0,0),1);bg=np.uint8(G.min(2)>240);n,l,st,_=cv2.connectedComponentsWithStats(bg,connectivity=4);k=np.uint8(l!=l[4,4]);k&=np.uint8(1);k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((7,7),'u1'));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax())
ys,xs=np.where(k);e=16;c_=slice(ys.min()-e,ys.max()+e),slice(xs.min()-e,xs.max()+e);a=a[c_];k=cv2.erode(k[c_],np.ones((3,3)))
W,H=2700,2900;z=Kagit(W,H,seed=331);f=2180/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),4)>.5);print(h,w);px,py=(W-w)//2,450
z.F[py:py+h,px:px+w]=np.dstack([a/255.,cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')).astype('f4'),(0,0),1.5)]);Y,X=np.mgrid[:h,:w].astype('f4')
kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4'),(0,0),1.1);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();K=np.maximum(cv2.remap(kn,X+j*4+7,Y+j*3+3,1),cv2.remap(kn,X-j*3-6,Y-4,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('sprey şablon',140,95,225,rot=2,kal=700,koyu=1);z.cizgi([(150,375),(520,364),(1010,346)],6,.95,tek=2);z.logo(lg,2130,175,410)
A,F_=z.bas();Image.fromarray(A).save('tex/k33.png');Image.fromarray(F_).save('tex/k33f.png')
q=a0[int(.325*h0):int(.61*h0),int(.255*w0):int(.735*w0)];v=cv2.resize(cv2.GaussianBlur(q,(0,0),1.3).max(2).astype('f4'),None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC);M=np.uint8(cv2.GaussianBlur(v,(0,0),4)>118);n,l,st,_=cv2.connectedComponentsWithStats(M)
for i in range(1,n):
    if st[i,4]<900:M[l==i]=0
print(M.shape);np.save('tex/k33m.npy',M)
o=Image.new('RGB',(2100,1200));o.paste(Image.fromarray(A).resize((1000,1074)),(0,0));p=Image.fromarray(M*255);p.thumbnail((1080,1200));o.paste(p,(1010,0));o.save('t5.jpg')
# şablon: kopuk adacıklara köprü
M=np.uint8(cv2.GaussianBlur(M.astype('f4'),(0,0),17)>.5);M=np.pad(M,((500,420),(420,420)));H1,W1=M.shape
n,l,st,cn=cv2.connectedComponentsWithStats(np.uint8(M==0),connectivity=4);dis=l==l[2,2]
for i in range(1,n):
    if i==l[2,2]:continue
    if st[i,4]<2600:M[l==i]=1;continue
    ys,xs=np.where(l==i);p=np.array([xs.mean(),ys.mean()]);oy,ox=np.where(dis[::6,::6]);O=np.c_[ox,oy]*6;q=O[((O-p)**2).sum(1).argmin()];t=np.c_[xs,ys][((np.c_[xs,ys]-q)**2).sum(1).argmin()];cv2.line(M,tuple(int(v) for v in t),tuple(int(v) for v in (q+(q-t)/max(1,np.linalg.norm(q-t))*20)),0,34)
r_=np.random.default_rng(3)
def gz(h,w,s,ku=4):g=cv2.GaussianBlur(cv2.resize(r_.normal(0,1,(h//ku,w//ku)).astype('f4'),(w,h)),(0,0),s);return g/g.std()
D=2;M2=cv2.resize(M*255,(W1//D,H1//D),interpolation=cv2.INTER_AREA).astype('f4')/255;h2,w2=M2.shape
# kumaştaki baskı: kenarı hafif puslu, boya zerreli
R=cv2.GaussianBlur(M2,(0,0),3.0);pus=cv2.GaussianBlur(M2,(0,0),16)*.30*np.clip(M2*0+1,0,1);nk=r_.random((h2,w2)).astype('f4');zer=cv2.GaussianBlur(np.float32(nk>.93),(0,0),.8)*2.2
ka=np.clip(.90+.09*gz(h2,w2,60),.6,1);P=np.clip(R*ka*(1-.10*np.clip(gz(h2,w2,1.2,1),0,2)),0,1);P=np.maximum(P,np.clip(pus*zer,0,.8)*(1-R))
# şablon kartının dış kenarından taşan pus
cer=np.zeros((h2,w2),'f4');b1=130;cer[:b1]=1;cer[-b1:]=1;cer[:,:b1]=1;cer[:,-b1:]=1;yy,xx=np.mgrid[:h2,:w2];kk=np.minimum(np.minimum(yy,h2-1-yy),np.minimum(xx,w2-1-xx));tas=np.clip((b1-kk)/6,0,1)*np.clip(.16+.13*gz(h2,w2,160),0,.55)*np.clip(kk/110,0,1)
P=np.maximum(P,np.clip(cv2.GaussianBlur(M2,(0,0),60)*.16*zer,0,.6));Image.fromarray(np.uint8(P*255)).save('tex/k33p.png')
# şablon kartı: delikler + üstüne sıkılmış beyaz
D2=cv2.GaussianBlur(M2,(0,0),70);D2=np.clip(D2*4.6+.035*gz(h2,w2,60),0,1);sp=np.clip(D2*(.75+.5*zer),0,.93);kraft=np.array([158,114,70],'f4')*(1+.03*gz(h2,w2,2,1)+.010*gz(h2,w2,40))[...,None];im=kraft*(1-sp[...,None])+np.array([238,236,230])*sp[...,None];Image.fromarray(np.dstack([np.uint8(im.clip(0,255)),np.uint8(255*(M2<.5))])).save('tex/k33s.png');print(w2,h2)
o=Image.new('RGB',(2100,900));p=Image.fromarray(np.uint8(P*255)).convert('RGB');p.thumbnail((1040,900));o.paste(p,(0,0));p=Image.open('tex/k33s.png');p.thumbnail((1040,900));o.paste(p,(1050,0),p);o.save('t5.jpg')
