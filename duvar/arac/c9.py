import cv2,numpy as np
src=open('c8.py').read();a=cv2.imread('m9b.png');Hh,W=a.shape[:2];f=a.astype('f4')/255
exec(src[src.index("lin=lambda"):src.index("# gerçek kâğıtlar")])
Y,X=np.mgrid[:Hh,:W].astype('f4');P=lambda q,b=0:(lambda m:cv2.GaussianBlur(m,(0,0),b) if b else m)(cv2.fillPoly(np.zeros((Hh,W),'f4'),[np.int32(q)],1.,cv2.LINE_AA))
st=lambda x,u,v:(lambda t:t*t*(3-2*t))(np.clip((x-u)/(v-u),0,1));b_=cv2.GaussianBlur(a,(0,0),1.2).astype('f4');sat=(b_.max(2)-b_.min(2))/(b_.max(2)+1);warm=b_[...,2]-b_[...,0];L=b_.max(2)/255
# ajanda: eski yazıları sil
cl=cv2.GaussianBlur(cv2.morphologyEx(a,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(27,27))).astype('f4')/255,(0,0),3)
R=np.maximum.reduce([P([(75,1665),(405,1702),(392,1800),(402,1900),(408,2000),(385,2080),(480,2150),(655,2160),(680,2215),(480,2178),(30,2150)]),P([(104,1535),(545,1560),(480,1600),(405,1690),(80,1650)]),P([(395,2068),(470,2050),(500,2118),(650,2158),(660,2206),(480,2177),(300,2166),(285,2135)]),P([(40,2210),(690,2290),(690,2420),(25,2420)])])
w=cv2.GaussianBlur(R,(0,0),2)*(1-st(warm,12,26));tab=P([(85,1637),(275,1652),(270,1680),(85,1662)],1.5);w=w*(1-tab)+tab*st(cv2.cvtColor(np.float32(cl),cv2.COLOR_BGR2GRAY)-cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),.02,.07)
out=out*(1-w[...,None])+lin(cl)*w[...,None]
I,A=warp('n9b',[(110,1705),(352,1726),(326,2112),(76,2088)]);out=out*(1-A[...,None]*(1-st(warm,14,30))[...,None]*(1-I))
# gözlük kabı
hs=cv2.cvtColor(a,cv2.COLOR_BGR2HSV).astype('f4');gk=P([(1070,-5),(1740,-5),(1740,340),(1300,470),(1070,470)])*st(hs[...,0],29,35)*(1-st(hs[...,0],78,88))*st(hs[...,1],28,60);gk=cv2.GaussianBlur(gk,(0,0),1.2);l_=(out@np.array([.07,.72,.21],'f4'))[...,None];out=out*(1-gk[...,None])+l_*lin(np.array([112,140,146],'f4')/255)/.40*gk[...,None]
def dortgen(cx,cy,w,h,r):
    c,s=np.cos(np.radians(r)),np.sin(np.radians(r));return [(cx+x*c-y*s,cy+x*s+y*c) for x,y in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))]
def golge(q,k):
    global out;T=lambda dx,dy,s:cv2.GaussianBlur(cv2.warpAffine(q,np.float32([[1,0,dx],[0,1,dy]]),(W,Hh)),(0,0),s);out=out*(1-np.clip(T(5,6,4)*.5+T(14,18,16)*.34,0,.8)*k)[...,None]
Q=dortgen(362,2598,655,464,3);golge(P(Q),.8);I,A=warp('n9a',Q);r=np.random.default_rng(3);dal=cv2.resize(cv2.GaussianBlur(r.normal(0,1,(72,54)).astype('f4'),(0,0),7),(W,Hh),interpolation=3);dal=dal/dal.std()*.018;kar(I*((.90+dal)*(1+gr))[...,None]*np.array([1.,.995,.99],'f4'),A)
# zikzak kesik kumaş parçaları
for n,cx,cy,r_ in(('n9f',1300,590,13),('n9e',1425,640,-15)):
    z=[];m=17;K=np.float32(dortgen(cx,cy,205,205,r_))
    for i in range(4):
        p,q=K[i],K[(i+1)%4];nrm=np.array([(q-p)[1],-(q-p)[0]])/205
        for j in range(m*2):z.append(p+(q-p)*j/(m*2)+nrm*(5 if j%2 else 0))
    q=P(z,.7);golge(q,1.);I,_=warp(n,dortgen(cx,cy,219,219,r_));y=cv2.GaussianBlur(q,(0,0),5);kg=np.random.default_rng(int(cx)).normal(0,1,(Hh,W)).astype('f4');kg=cv2.GaussianBlur(kg,(0,0),1.1);I=I*np.clip(1+kg*.55,.4,1.8)[...,None];kar(I*(1.12*(.72+.28*np.clip(y*1.6-.6,0,1)))[...,None],q)
# defter kapağında logo
lg_=1-cv2.resize(cv2.imread('tex/n9logo.png',0),(900,300)).astype('f4')/255;t=np.dstack([1-lg_*.88]*3);I,A=warp('',dortgen(2005,925,255,85,22.5),t);out=out*(1-A[...,None]*(1-I))
E_,EA=warp('n9d',[(-300,871),(521,44),(898,416),(260,1129)]);out=out*(1-EA[...,None])+(E_*.80+.008)*np.array([1.,1.,.98],'f4')*EA[...,None]
I,A=warp('n9c',[(1732,458),(1932,360),(2094,698),(1893,800)]);kar(I*.96,cv2.GaussianBlur(A,(0,0),.7))
o=np.uint8(np.clip(sr(out),0,1)*255+.5);cv2.imwrite('f9.png',o);cv2.imwrite('p1.jpg',cv2.resize(o,(1200,1600),interpolation=3));cv2.imwrite('p3.jpg',np.vstack([np.hstack([o[1500:2500,0:1000],o[1900:2880,0:980] if 0 else o[1500:2500,1160:2160]]),np.hstack([o[0:1000,0:1000],o[0:1000,1160:2160]])]))
