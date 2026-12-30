import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='cherry-kiss-tasli-oversize-tisort'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
a0=al(S,0);a=a0.copy();h0,w0=a.shape[:2];rng=np.random.default_rng(6)
G=cv2.GaussianBlur(a,(0,0),.8);bg=np.uint8(G.min(2)>225);n,l,st,_=cv2.connectedComponentsWithStats(bg,connectivity=4);k=np.uint8(l!=l[4,4]);k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5),'u1'));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax())
ys,xs=np.where(k);e=12;c_=slice(ys.min()-e,ys.max()+e),slice(xs.min()-e,xs.max()+e);a=a[c_];k=cv2.erode(k[c_],np.ones((3,3)))
W,H=2700,2900;z=Kagit(W,H,seed=341);f=2180/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),4)>.5);print(h,w);px,py=(W-w)//2,480
z.F[py:py+h,px:px+w]=np.dstack([a/255.,cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')).astype('f4'),(0,0),1.5)]);Y,X=np.mgrid[:h,:w].astype('f4')
kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4'),(0,0),1.1);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();K=np.maximum(cv2.remap(kn,X+j*4+7,Y+j*3+3,1),cv2.remap(kn,X-j*3-6,Y-4,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('vitray',140,95,235,rot=2,kal=700,koyu=1);z.cizgi([(150,380),(330,369),(620,351)],6,.95,tek=2);z.logo(lg,2130,175,410)
A,F_=z.bas();Image.fromarray(A).save('tex/k34.png');Image.fromarray(F_).save('tex/k34f.png')
# --- vitray haritası
c=a0[int(.28*h0):int(.62*h0),int(.25*w0):int(.78*w0)];s=1250/c.shape[1]*1.6;c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)[int(85*1.6):int(880*1.6),int(165*1.6):int(1085*1.6)].astype('f4');hh,ww=c.shape[:2];print(ww,hh)
from scipy.interpolate import splprep,splev
def P_(p):return (np.array(p,'f8')-[885,85])*1.6
def dol(p):
    q=np.zeros((hh,ww),'u1');cv2.fillPoly(q,[np.int32(np.round(p*16))],1,cv2.LINE_8,4);return q>0
def eg(p,ka=True,sm=0,n=500):
    p=P_(p);p=np.vstack([p,p[:1]]) if ka else p;t,_=splprep(p.T,s=sm,per=ka);return np.array(splev(np.linspace(0,1,n),t)).T
dl=dol(eg([(976,498),(985,430),(1020,330),(1080,235),(1145,170),(1205,148),(1262,168),(1310,186),(1358,168),(1415,148),(1478,172),(1540,245),(1592,330),(1628,420),(1644,498),(1612,610),(1540,692),(1440,745),(1310,766),(1180,747),(1080,692),(1010,605)]))
ust=eg([(1006,488),(1080,418),(1150,345),(1222,306),(1310,296),(1400,306),(1480,350),(1550,418),(1614,488)],False);alt=eg([(1614,488),(1540,534),(1450,574),(1310,598),(1180,578),(1080,538),(1006,488)],False);agz=dol(np.vstack([ust,alt]))
dis_=dol(np.vstack([P_([(1148,250),(1475,250)]),eg([(1475,345),(1440,366),(1310,346),(1180,366),(1148,345)],False)]))&agz
o_=P_([(1312,470)])[0];kir=np.zeros((hh,ww),'u1');cv2.ellipse(kir,(int(o_[0]),int(o_[1])),(int(150*1.6),int(130*1.6)),0,0,360,1,-1);kir=(kir>0)&agz&~dis_
par=dol(eg([(1330,405),(1350,384),(1386,386),(1396,400),(1382,417),(1348,420)]))
sp_=eg([(1424,449),(1500,498),(1580,548),(1645,604),(1690,668),(1706,735),(1692,806)],False);yes=np.zeros((hh,ww),'u1')
for i_,p in enumerate(sp_):cv2.circle(yes,tuple(int(v) for v in p),int(17+15*(i_/499)**1.5),1,-1)
yes=yes>0
L=np.zeros((hh,ww),'i4');yy,xx=np.mgrid[:hh,:ww].astype('f4');cx,cy=P_([(1310,470)])[0];T=np.degrees(np.arctan2(yy-cy,xx-cx))%360
wb=cv2.GaussianBlur(rng.normal(0,1,(hh,ww)).astype('f4'),(0,0),140);wb/=wb.std()
L[:]=100+np.digitize((T+wb*4)%360,[55,90,128,178,218,270,318])%7
L[dl]=(200+np.digitize((T+wb*1.5)%360,[4,48,78,104,136,176,212,246,270,294,328])%11)[dl]
L[agz]=1;L[dis_]=(300+np.digitize(xx,[cx-105,cx-5,cx+100]))[dis_]
q=(yy-o_[1])-90+.0011*(xx-o_[0]+60)**2*0+ .35*(xx-o_[0]);L[kir]=(400+np.digitize((yy-o_[1])+.0016*(xx-o_[0])**2,[70]))[kir]
L[par]=310;ys,xs=np.where(yes);L[yes]=(500+np.digitize(xx+.6*yy,[P_([(1636,590)])[0]@[1,.6]]))[yes]
# küçük kopukları komşuya kat
for v in np.unique(L):
    n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(L==v),connectivity=4)
    for i in range(1,n):
        if st[i,4]<1500:L[l==i]=-1
        elif i>1:L[l==i]=L.max()+1000+(v if v<1000 else v%1000)-(L.max()%1000) if False else v+1000*i
ix=nd.distance_transform_edt(L==-1,return_distances=False,return_indices=True);L=L[tuple(ix)]
sn=np.zeros((hh,ww),bool);sn[1:]|=L[1:]!=L[:-1];sn[:,1:]|=L[:,1:]!=L[:,:-1]
D=cv2.distanceTransform(np.uint8(~sn),cv2.DIST_L2,5);ke=np.minimum(np.minimum(xx,ww-1-xx),np.minimum(yy,hh-1-yy))
rk=11.;hk=np.sqrt(np.clip(1-(D/rk)**2,0,1));ck=np.where(ke<34,np.sqrt(np.clip(1-((ke-15)/19)**2,0,1))*.5+.6,0)
# lehim düğümleri
cok=np.zeros((hh,ww),'f4')
for y_,x_ in zip(*np.where(sn)):
    if y_%2 or x_%2:continue
    q=L[max(0,y_-3):y_+4,max(0,x_-3):x_+4]
    if q.min()!=q.max() and len(np.unique(q))>2:cok[y_,x_]=1
for v in(36,):
    e_=(np.abs(ke-v)<1.5)&sn;cok[e_]=1
dd=cv2.distanceTransform(np.uint8(cok==0),cv2.DIST_L2,5);dd=dd+cv2.GaussianBlur(rng.normal(0,1,(hh,ww)).astype('f4'),(0,0),8)*25;le=np.sqrt(np.clip(1-(dd/21)**2,0,1))
Hm=np.maximum(np.maximum(hk,ck),le*1.25);Hm=cv2.GaussianBlur(Hm.astype('f4'),(0,0),1.5);kur=cv2.GaussianBlur(np.float32((D<rk)|(ke<34)|(dd<20)),(0,0),1.0)
# cam rengi
ren={1:(26,14,20),2:(186,12,84),3:(240,234,222),4:(160,3,12),5:(18,128,52),0:(118,152,170)};im=np.zeros((hh,ww,3),'f4')
def gz(sx,sy):q=cv2.GaussianBlur(rng.normal(0,1,(hh,ww)).astype('f4'),(0,0),sigmaX=sx,sigmaY=sy);return q/q.std()
dam=[gz(60,7),gz(8,70),gz(50,9),gz(10,55)];ha=gz(2,2)
for v in np.unique(L):
    u=v%1000;kls=1 if u==1 else 0 if 100<=u<200 else u//100;m_=L==v;p=dam[rng.integers(4)][m_];t=1+(.10*p+.012*ha[m_])+rng.uniform(-.12,.12)
    if kls==1:t=1+.35*p
    q=np.array(ren[kls],'f4')[None]*np.clip(t,.45,1.6)[:,None]
    if kls==2:q=q+np.clip(p-.6,0,1.5)[:,None]*np.array([22,40,40])
    im[m_]=q
im*=(.72+.28*np.clip((np.minimum(D,ke)-8)/26,0,1))[...,None]
for _ in range(110):cv2.circle(im,(int(rng.uniform(40,ww-40)),int(rng.uniform(40,hh-40))),int(rng.integers(1,4)),tuple(float(v) for v in im[int(rng.uniform(0,hh))][0]*0+225),1,cv2.LINE_AA) if rng.random()<.35 else None
Image.fromarray(np.uint8(im.clip(0,255))).save('tex/k34v.png');Image.fromarray(np.uint8(kur*255)).save('tex/k34k.png');np.save('tex/k34h.npy',cv2.resize(Hm,(900,int(900*hh/ww)),interpolation=cv2.INTER_AREA));print(len(np.unique(L)))
o=Image.new('RGB',(2100,1100));o.paste(Image.fromarray(A).resize((1000,1074)),(0,0));q=im*(1-kur[...,None])+kur[...,None]*(60+90*Hm[...,None]);o.paste(Image.fromarray(np.uint8(q.clip(0,255))).resize((1080,int(1080*hh/ww))),(1010,0));o.save('t6.jpg')
