# konsept 8 birleştirme: gerçek fotoğraf + föyler, ekran, kapak
import cv2,numpy as np,sys
a=cv2.imread('t10b.png');Hh,W=a.shape[:2];f=a.astype('f4')/255;M=np.load('m8.npy').astype('f4')
hs=cv2.cvtColor(cv2.GaussianBlur(a,(0,0),1.5),cv2.COLOR_BGR2HSV).astype(int);b_=cv2.GaussianBlur(a,(0,0),1.5).astype(int)
near=cv2.dilate(np.uint8(M>.5),cv2.getStructuringElement(2,(91,91)));kr=(hs[...,0]>=19)&(hs[...,0]<=31)&(b_[...,2]-b_[...,0]>30)&(hs[...,1]>32)&(hs[...,1]<135)&(hs[...,2]>70)&(near>0)
ex=np.zeros((Hh,W),np.uint8);cv2.fillPoly(ex,[np.array([(1230,2050),(1400,2005),(1570,2100),(1650,2200),(1660,2290),(1640,2420),(1600,2580),(1380,2570),(1200,2450),(1130,2330),(1150,2200)])],1);cv2.rectangle(ex,(0,0),(1180,1640),0,-1)
dar=(hs[...,0]>=21)&(hs[...,0]<=30)&(hs[...,1]>58)&(hs[...,1]<150)&(hs[...,2]>105)&(near>0)&(ex>0);dar[:1900]=0;dar[:,1240:1600]=0;dar[2330:]=0;kr&=ex==0;ka=(np.mgrid[:Hh,:W][0]<1900)&(np.mgrid[:Hh,:W][1]>1450)&(near>0)&(b_[...,2]-b_[...,0]>21)&(hs[...,0]>=18)&(hs[...,0]<=33)&(hs[...,2]>90);kt=np.zeros_like(ex)
for x0,y0,x1,y1 in((1075,2090,1165,2270),(1120,2380,1240,2530),(1575,2085,1665,2180),(1630,2230,1690,2370)):kt[y0:y1,x0:x1]=1
kb=kt.copy();kt=(kt>0)&(hs[...,0]>=20)&(hs[...,0]<=32)&(b_[...,2]-b_[...,0]>22)&(hs[...,2]>55);kr=kr|dar|ka|kt;m=np.maximum(np.uint8(M>.5),np.uint8(kr));m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))),cv2.MORPH_CLOSE,np.ones((9,9)));m=cv2.medianBlur(m,7)
n,l,st,_=cv2.connectedComponentsWithStats(m);m=np.uint8(np.isin(l,[i for i in range(1,n) if st[i,4]>700]));kc=m.copy();m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(25,25)));m[1950:]=kc[1950:];kt2=cv2.morphologyEx(np.uint8((b_[...,2]-b_[...,0]>22)&(b_[...,2]<b_[...,1]*1.27)&(b_[...,2]>50))*kb,cv2.MORPH_CLOSE,np.ones((5,5)));kt2[2060:2090,1192:1224]=np.uint8((b_[...,2]-b_[...,0]>30)&(b_[...,2]<b_[...,1]*1.3))[2060:2090,1192:1224];cv2.fillPoly(kt2,[np.array([(1573,2090),(1590,2130),(1612,2184),(1560,2200),(1540,2090)])],0);cv2.fillPoly(kt2,[np.array([(1106,2178),(1135,2170),(1137,2205),(1132,2252),(1125,2262)])],1);m=np.maximum(m,kt2);cv2.fillPoly(m,[np.array([(1350,2590),(1640,2390),(1705,2490),(1650,2690),(1545,2715),(1400,2670)])],0);S=cv2.GaussianBlur(m.astype('f4'),(0,0),1.3)
lin=lambda x:np.where(x<=.04045,x/12.92,((np.clip(x,0,None)+.055)/1.055)**2.4);sr=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.clip(x,0,1)**(1/2.4)-.055).astype('f4')
F=lin(f).astype('f4');out=F.copy();ss=2
def tex(n):return lin(cv2.imread(f'tex/{n}.png').astype('f4')/255).astype('f4')
def warp(n,Q,rgb=None):
    t=tex(n) if rgb is None else rgb;h,w=t.shape[:2];d=np.linalg.norm(np.float32(Q[1])-Q[0]);k=min(1,d*2.0/w)
    if k<1:t=cv2.resize(t,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);h,w=t.shape[:2]
    H=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(Q)*ss+(ss-1)/2);I=cv2.warpPerspective(t,H,(W*ss,Hh*ss),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);al=cv2.warpPerspective(np.ones((h,w),'f4'),H,(W*ss,Hh*ss));return cv2.resize(I,(W,Hh),interpolation=cv2.INTER_AREA),cv2.resize(al,(W,Hh),interpolation=cv2.INTER_AREA)
def kar(I,al):
    global out;al=al[...,None];out=out*(1-al)+I*al
gen=np.random.default_rng(5);gr=cv2.GaussianBlur(gen.normal(0,1,(Hh,W)).astype('f4'),(0,0),.8)*.012
# gerçek kâğıtlar: yazıyı sil, ışığını ve gölgesini koru
pap=np.uint8((b_.min(2)>120)&(b_[...,2]-b_[...,0]<34)&(S<.5));R=np.zeros_like(pap);cv2.fillPoly(R,[np.array([(1425,1282),(1886,980),(1900,985),(1960,1056),(2225,975),(2400,1660),(2400,1730),(1900,1880),(1800,1700),(1500,1440)])],1)
pap=cv2.morphologyEx(pap*R,cv2.MORPH_OPEN,np.ones((5,5)));cn,_=cv2.findContours(pap,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cv2.drawContours(pap,[max(cn,key=cv2.contourArea)],-1,1,-1);pap*=np.uint8(S<.5);n,l,st,_=cv2.connectedComponentsWithStats(pap);pap=np.uint8(l==1+np.argmax(st[1:,4]));PA=np.maximum(cv2.GaussianBlur(pap.astype('f4'),(0,0),1.1),0);KQ=np.zeros_like(pap);cv2.fillPoly(KQ,[np.array([(1450,1288),(1886,1000),(1935,1072),(2217,991),(2396,1697),(1922,1822),(1700,1700),(1533,1435)])],1);yk=KQ*cv2.dilate(m,np.ones((15,15)))*cv2.dilate(pap,np.ones((21,21)))*R;PA=np.maximum(PA,yk)
arkaQ=[(1448,1287),(1887,998),(2300,1625),(1861,1914)];onQ=[(1703,1137),(2219,989),(2399,1698),(1883,1846)]
g=cv2.morphologyEx(a,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(17,17))).astype('f4')/255;g=cv2.GaussianBlur(g,(0,0),5);sh=lin(g)/lin(np.array([.95]*3,'f4'));w_=pap.astype('f4')[...,None];sh=cv2.GaussianBlur(sh*w_,(0,0),9)/(cv2.GaussianBlur(w_,(0,0),9)+1e-4).reshape(Hh,W,1)
I2,_=warp('n8b',arkaQ);I1,A1=warp('n8a',onQ)
q=np.zeros((Hh,W),'f4');cv2.fillPoly(q,[np.array([(1705,1138),(2219,970),(2400,960),(2400,1900),(1887,1850)])],1.);on=cv2.GaussianBlur(q,(0,0),.9)
yan=np.clip(cv2.GaussianBlur(q,(0,0),7)*1.0,0,1)*(1-on)*.62
P=(I2*(1-yan[...,None]))*(1-on[...,None])+I1*on[...,None];kar(P*sh.astype('f4')*(1+gr[...,None]),PA)
# turuncu kapak: dokusu ve ışığı kalır
bk=np.uint8((hs[...,1]>105)&(hs[...,2]>140)&(hs[...,0]>8)&(hs[...,0]<24));R[:]=0;cv2.fillPoly(R,[np.array([(1695,105),(2230,140),(2155,880),(1615,842)])],1);bk=cv2.morphologyEx(bk*R,cv2.MORPH_CLOSE,np.ones((15,15)));bk=cv2.erode(bk,np.ones((2,2)));BA=cv2.GaussianBlur(bk.astype('f4'),(0,0),1.)
lum=F@np.array([.07,.72,.21],'f4');ml=np.median(lum[bk>0]);I,_=warp('n8e',[(1705,118),(2216,150),(2145,865),(1628,833)]);kar(I*(np.clip(lum/ml,0,1.35)*.93)[...,None],BA)
# yeni kâğıtlar: masaya ışık yönüne uygun gölgeyle serilir
def dortgen(cx,cy,w,h,r):
    c,s=np.cos(np.radians(r)),np.sin(np.radians(r));return [(cx+x*c-y*s,cy+x*s+y*c) for x,y in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))]
lap=np.zeros((Hh*2,W*2),np.uint8);cv2.fillPoly(lap,[np.array([(224,1076),(236,1058),(955,470),(975,468),(990,480),(1140,745),(1518,1200),(1514,1228),(850,1800),(800,1756),(466,1322)])*2],1);lap=cv2.resize(lap.astype('f4'),(W,Hh),interpolation=cv2.INTER_AREA)
def serp(n,Q,par,sd):
    global out;I,A=warp(n,Q);A=A*(1-np.maximum(lap,S))
    q=np.zeros((Hh,W),'f4');cv2.fillConvexPoly(q,np.int32(Q),1.);T=lambda dx,dy,s:cv2.GaussianBlur(cv2.warpAffine(q,np.float32([[1,0,dx],[0,1,dy]]),(W,Hh)),(0,0),s)
    g_=np.clip(T(-7,6,5)*.62+T(-20,14,17)*.42,0,.88)*(1-np.maximum(lap,S));out=out*(1-g_[...,None])
    Y,X=np.mgrid[:Hh,:W].astype('f4');r=np.random.default_rng(sd);dal=cv2.resize(cv2.GaussianBlur(r.normal(0,1,(75,60)).astype('f4'),(0,0),7),(W,Hh),interpolation=cv2.INTER_CUBIC);dal=dal/dal.std()*.022
    e=par*(.90+.13*X/W)*(1+dal);kar(I*e[...,None]*np.array([.955,.985,1.],'f4')*(1+gr[...,None]),A)
serp('n8c',dortgen(455,300,770,545,-7),.85,3);serp('n8f',dortgen(1030,235,262,367,9),.88,7);serp('n8d',dortgen(240,1640,525,742,-6),.82,9)
# ekran: kendi ışığı, camdaki yansıma kalır
E,EA=warp('n8g',[(243,1072),(968,496),(1121,731),(447,1289)]);E=cv2.GaussianBlur(E,(0,0),.6)*np.array([1.03,.99,.95],'f4')*.80+.006;out=out*(1-EA[...,None])+E*EA[...,None]
# menteşedeki yazı
bx=(765,1000,835,1056);
# kazak pembe: yalnız renk çarpılır, örgü ve ışık aynen kalır
cr=np.array([149,181,199],'f4')/255;pe=np.array([158,143,205],'f4')/255;K=lin(pe)/lin(cr);L_=(F@np.array([.07,.72,.21],'f4'))/(lin(cr)@np.array([.07,.72,.21]));KZ=F*K*.45+L_[...,None].astype('f4')*lin(pe)*.55;out=out*(1-S[...,None])+KZ*S[...,None]
o=np.uint8(np.clip(sr(out),0,1)*255+.5);x0,y0,x1,y1=bx;mm=np.zeros((Hh,W),np.uint8);cv2.line(mm,(770,1049),(828,1008),255,15);o=cv2.inpaint(o[y0-60:y1+60,x0-60:x1+60],mm[y0-60:y1+60,x0-60:x1+60],5,cv2.INPAINT_TELEA) if 0 else o
cv2.imwrite('f8.png',o);cv2.imwrite('p1.jpg',cv2.resize(o,(1200,1500),interpolation=cv2.INTER_AREA));cv2.imwrite('p4.jpg',cv2.resize(o[2000:2600,1000:1750],None,fx=2,fy=2));cv2.imwrite('p3.jpg',np.vstack([np.hstack([o[950:1950,1400:2400],o[1200:2200,0:1000]]),np.hstack([o[1950:2950,900:1900],o[0:1000,0:1000]])]))
