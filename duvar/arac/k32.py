import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='arabic-art-nakis-detayli-premium-oversize-hoodie'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
a0=al(S,0);a=a0.copy();h0,w0=a.shape[:2];f_=w0/700;rng=np.random.default_rng(6)
G=cv2.GaussianBlur(a,(0,0),1.2).astype(int);g=G.max(2);skin=(G[...,0]-G[...,2]>12)&(G[...,0]>52);k=np.uint8((g<128)&~skin);k[int(850*f_):]&=np.uint8(g[int(850*f_):]<56);k[:int(196*f_)]=0;k[int(867*f_):]=0
k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)));k=cv2.morphologyEx(k,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(31,31)));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());k=np.uint8(nd.binary_fill_holes(k))
al_=k[int(780*f_):].copy();k[int(780*f_):]=cv2.morphologyEx(np.pad(al_,((0,80),(0,0)),mode='edge'),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(75,75)))[:-80];n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());ys,xs=np.where(k);e=16;c_=slice(ys.min()-e,ys.max()+e),slice(xs.min()-e,xs.max()+e);a=a[c_];k=k[c_];k=cv2.erode(k,np.ones((5,5)))
W,H=2700,3500;z=Kagit(W,H,seed=321);f=2080/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),4)>.5);print(h,w);px,py=(W-w)//2,450
z.F[py:py+h,px:px+w]=np.dstack([a/255.,cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')).astype('f4'),(0,0),1.5)]);Y,X=np.mgrid[:h,:w].astype('f4')
kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4'),(0,0),1.1);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();K=np.maximum(cv2.remap(kn,X+j*4+7,Y+j*3+3,1),cv2.remap(kn,X-j*3-6,Y-4,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('çini tabak',140,95,225,rot=2,kal=700,koyu=1);z.cizgi([(150,375),(480,364),(890,348)],6,.95,tek=2);z.logo(lg,2130,175,410)
A,F_=z.bas();Image.fromarray(A).save('tex/k32.png');Image.fromarray(F_).save('tex/k32f.png')
# --- tabak: madalyonun alt dilimi sekize katlanır
cx,cy=int(355*f_),int(512*f_);r=int(150*f_);t8=cv2.resize(a0[cy-r:cy+r,cx-r:cx+r],(1200,1200),interpolation=cv2.INTER_CUBIC)
N=3200;y,x=np.mgrid[:N,:N].astype('f4');x=(x-N/2)/(N/2);y=(y-N/2)/(N/2);R=np.hypot(x,y);th=np.arctan2(x,y)          # 0 = aşağı
RM=.70;q=np.pi/4;t_=np.abs((th+q/2)%q-q/2);rr=R/RM*447;SX=604+rr*np.sin(t_);SY=712+rr*np.cos(t_)
P1=cv2.remap(t8,SX.astype('f4'),SY.astype('f4'),cv2.INTER_CUBIC)
SX2=586+R/RM*447*x/np.maximum(R,1e-6)*1.0;SY2=570+R/RM*447*y/np.maximum(R,1e-6)*1.0;P2=cv2.remap(t8,SX2.astype('f4'),SY2.astype('f4'),cv2.INTER_CUBIC)
# kenar bandı
R0,R1=.775,.965;u=(th/(2*np.pi)+.5)*8;fr=np.abs((u%2)-1);SX3=586+fr*545;SY3=690-(R-R0)/(R1-R0)*240;P3=cv2.remap(t8,SX3.astype('f4'),SY3.astype('f4'),cv2.INTER_CUBIC)
lab=lambda v:cv2.cvtColor(np.uint8(v),cv2.COLOR_RGB2LAB).astype('f4')
def sinif(P,ref):
    B=lab(cv2.GaussianBlur(P,(0,0),3));PL=lab(np.array([ref]))[0];return np.stack([cv2.GaussianBlur(((B-q_)**2).sum(2)**.5,(0,0),2.2) for q_ in PL],2).argmin(2)
T=np.zeros((N,N),int)                 # 0 beyaz 1 kırmızı 2 bordo 3 turuncu 4 lacivert
c1=sinif(P1,[(238,232,234),(148,54,44),(92,28,50),(236,178,130),(16,17,32)]);md=(R<1);ds=c1.copy();T=np.where(R<.76,c1,0)
# madalyonun dışı lacivert zemin; içerideki lacivert bordoya
dis=np.uint8(c1==4);n,l,st,_=cv2.connectedComponentsWithStats(dis);b_g=l==l[int(N/2+N/2*.745),N//2];T[(T==4)&~b_g]=2
c2=sinif(P2,[(222,208,196),(84,62,60)]);ic=R<.118;T[ic]=np.where(c2[ic]==0,0,1);T[(R>=.118)&(R<.128)]=0;T[(R>=.128)&(R<.142)]=2
c3=sinif(P3,[(222,208,196),(84,62,60)]);bd=(R>=R0)&(R<R1);T[bd]=np.where(c3[bd]==0,0,1);T[(R>=.752)&(R<.762)]=0;T[(R>=.762)&(R<.770)]=4;T[(R>=.770)&(R<R0)]=0;T[(R>=R1)&(R<R1+.010)]=0;T[(R>=R1+.010)]=4
bm=bd&(T==1);T[bm]=4
CO=np.array([(243,241,233),(136,26,24),(80,12,28),(214,122,52),(15,23,70)],'f4');im=CO[T]
r_=np.random.default_rng(5)
def gz(s,sy=None):g=cv2.GaussianBlur(cv2.resize(r_.normal(0,1,(N//4,N//4)).astype('f4'),(N,N)),(0,0),s,sigmaY=sy or s);return g/g.std()
ton=1+.10*gz(26)+.05*gz(9)                 # elde boyanmış ton farkı
im=np.where((T>0)[...,None],255*(im/255)**(ton[...,None].clip(.6,1.5)),im)
ed=np.zeros((N,N),'f4')
for i in range(5):ed=np.maximum(ed,cv2.morphologyEx(np.uint8(T==i),cv2.MORPH_GRADIENT,np.ones((3,3),'u1')))
kont=np.clip(cv2.GaussianBlur(ed,(0,0),2.0)*2.2*(1+.25*gz(14)),0,1)
# boyanmamış dilim: sadece kontur
acı=(np.degrees(np.arctan2(-y,x))%360);sn=lambda A_:A_+3*gz(40);bos=((acı>300+2.5*gz(30))|(acı<62+2.5*gz(30)));bos&=~(cv2.connectedComponents(np.uint8(T==4))[1]<0)
# hücre hücre boyanmış görünsün: hücrenin merkezi belirler
bs=np.zeros((N,N),bool)
for i in(1,2,3,4):
    n,l,st,cn=cv2.connectedComponentsWithStats(np.uint8(T==i),connectivity=4);ca=np.degrees(np.arctan2(-(cn[:,1]-N/2),cn[:,0]-N/2))%360;uz=(ca>300)|(ca<62);buy=st[:,4]>60000;bs|=(T==i)&np.where(buy[l],bos,uz[l])
im=np.where(bs[...,None],np.array([240,236,226],'f4'),im);im=im*(1-kont[...,None]*np.where(bs,.80,.62)[...,None])+np.array([20,20,30])*kont[...,None]*np.where(bs,.80,.62)[...,None]
Image.fromarray(np.uint8(im.clip(0,255))).save('tex/k32c.png');Image.fromarray(np.uint8(255*cv2.GaussianBlur(np.float32((T>0)&~bs),(0,0),2.5))).save('tex/k32h.png')
o=Image.new('RGB',(2100,1200));o.paste(Image.fromarray(A).resize((880,1141)),(0,0));o.paste(Image.fromarray(np.uint8(im.clip(0,255))).resize((1200,1200),3),(890,0));o.save('t5.jpg',quality=93)
