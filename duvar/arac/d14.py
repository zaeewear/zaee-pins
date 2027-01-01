import yama5,sys
from ins import *
K=sys.argv[1];g=lambda p:[k for k in J if k.startswith(p)][0]
def duz(s,i,o,sol=14):
    a=al(s,i)[...,:3].copy();m=a.min(2)<250;ys,xs=np.where(m);y0,y1=ys.min(),ys.max();ya=int(y0+.60*(y1-y0));yb=int(y1-.035*(y1-y0));R=[np.where(m[y])[0] for y in range(ya,ya+40)];xl=int(np.median([r.min() for r in R]));xr=int(np.median([r.max() for r in R]))
    XL,XR=xl,xr;G=.055*(xr-xl)
    for y in range(ya,yb):
        u=min(1,(y-ya)/(.5*(yb-ya)));xl=int(XL-G*u);xr=int(XR+G*u);r=np.where(m[y])[0];l,q=max(r.min()+sol,xl),min(r.max()-sol,xr);a[y,xl:l]=a[y,l];a[y,q:xr]=a[y,q]
        a[y,:xl]=255;a[y,xr:]=255
    XX=[]
    for y in range(ya,yb):
        r=np.where(m[y])[0];l,q=max(r.min()+sol,XL),min(r.max()-sol,XR);XX.append((l,q,np.median(a[y,l:l+50],0),np.median(a[y,q-50:q],0)))
    Cl=cv2.GaussianBlur(np.float32([x[2] for x in XX])[:,None],(0,0),sigmaX=.1,sigmaY=60)[:,0];Cr=cv2.GaussianBlur(np.float32([x[3] for x in XX])[:,None],(0,0),sigmaX=.1,sigmaY=60)[:,0];rn=np.random.default_rng(2)
    for n_,y in enumerate(range(ya,yb)):
        u=min(1,n_/(.5*(yb-ya)));xl=int(XL-G*u);xr=int(XR+G*u);l,q,_,_=XX[n_];yum=40 if sol>40 else 8
        for s0,s1,c,t in((xl,l+yum,Cl[n_],1),(q-yum,xr,Cr[n_],0)):
            k=np.arange(s0,s1);w=np.clip((l+yum-k)/yum,0,1) if t else np.clip((k-q+yum)/yum,0,1);a[y,s0:s1]=np.uint8((a[y,s0:s1]*(1-w[:,None])+(c+rn.normal(0,2.5,(len(k),1)))*w[:,None]).clip(0,255))
    a[yb:]=255;Image.fromarray(a).save(f'prodb/{s[:90]}-{o}.png')
def hazirla(P,S):
    global I,pg
    pg=np.zeros(I.shape[:2],np.uint8);cv2.fillPoly(pg,[np.int32(np.array(P)*S)],1)
def nesne(tohum,S,sat=.13,v=.50):
    b=cv2.GaussianBlur(I,(0,0),2);o=np.uint8(((b.max(2)-b.min(2))>sat)|(b.max(2)<v));o=cv2.morphologyEx(o,cv2.MORPH_CLOSE,np.ones((9,9)));R=np.zeros_like(o);cv2.fillPoly(R,[np.int32(np.array(t)*S) for t in tohum],1);o=o&R;n,l,st,_=cv2.connectedComponentsWithStats(o);m=np.zeros_like(o)
    for j in range(1,n):
        if st[j,4]>.004*R.sum():m[l==j]=1
    return cv2.dilate(np.uint8(nd.binary_fill_holes(m)),np.ones((5,5)))
def sil(Ps,S,s,ob):
    m=np.zeros(I.shape[:2],np.uint8);[cv2.fillPoly(m,[np.int32(np.array(p)*S)],1) for p in Ps];ok=(cv2.erode(pg,np.ones((21,21)))>0)&(cv2.dilate(m,np.ones((15,15)))==0)&(cv2.dilate(ob,np.ones((25,25)))==0);d=4;w=ok[::d,::d].astype('f4');a=I[::d,::d];f=cv2.GaussianBlur(a*w[...,None],(0,0),s/d)/(cv2.GaussianBlur(w,(0,0),s/d)[...,None]+1e-6);f=cv2.resize(f,(I.shape[1],I.shape[0]),interpolation=cv2.INTER_CUBIC);n=bl(np.random.default_rng(8).normal(0,1,I.shape[:2]).astype('f4'),1.);n/=n.std();A_=bl(np.float32(m),5)[...,None]*cv2.dilate(pg,np.ones((9,9)))[...,None]*(1-ob[...,None]);I[:]=I*(1-A_)+(f+n[...,None]*.006)*A_
def bas(A,Q,S,ob,bul=.9):
    h,w=A.shape[:2];M=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(Q)*S);k=np.hypot(*(np.float32(Q[1])-np.float32(Q[0])))*S/w;W=cv2.warpPerspective(bl(A,max(.3,.45/k)),M,(I.shape[1],I.shape[0]),flags=cv2.INTER_CUBIC,borderValue=(1,1,1)).clip(0,1);a=bl(np.float32(pg&(1-ob)),1.3)[...,None];return I*(1-a)+I*bl(W,bul)*a
def ust(A,c,x,y):
    m=np.uint8(nd.binary_fill_holes(cv2.morphologyEx(np.uint8(c.min(2)<.985),cv2.MORPH_CLOSE,np.ones((5,5)))));m=bl(m.astype('f4'),1.2)[...,None];s=np.s_[y:y+c.shape[0],x:x+c.shape[1]];A[s]=A[s]*(1-m)+c*m
if K=='a':
    I=np.array(Image.open('px3/o7147849.jpg').convert('RGB')).astype('f4')/255;S=4.5
    hazirla([(217.5,380),(434,377),(649.5,376),(648,640),(645,912),(440,920),(231,928),(226,700)],S);ob=nesne([[(200,420),(290,420),(290,500),(240,520),(226,640),(200,640)]],S)
    pg=np.maximum(pg,0);sil([[(440,378),(505,378),(505,470),(540,600),(540,680),(515,720),(520,860),(470,918),(360,920),(335,860),(380,700),(375,600),(395,440)],[(530,512),(647,512),(645,865),(530,865)],[(212,700),(248,700),(248,740),(212,740)]],S,260,ob)
    D=g('denver-nak');B=g('ballon-fit-jean');duz(D,100,120,60)
    A=np.ones((2500,1980,3),'f4');c=cizim(D,120,800,.40,renk=True,sd=7);b=cizim(B,152,880,.40,renk=True,sd=9);k=1.49*c.shape[0]/b.shape[0];b=cizim(B,152,int(880*k),.40,renk=True,sd=9);print(c.shape,b.shape)
    b=b[int(.125*b.shape[0]):];x0=1060;yap(A,b,x0-18-b.shape[1]//2,330+int(c.shape[0]*.945));ust(A,c,x0-c.shape[1]//2,330)
    yaz_(A,'denver tişört',520,110,170);logo_(A,1500,2290,330);yaz_(A,'göğüste\nkavisli nakış',1480,620,104);yaz_(A,'balon kesim\njean',150,1560,110)
    I=bas(A,[(217.5,380),(649.5,376),(645,912),(231,928)],S,ob);o=Image.fromarray(np.uint8(I.clip(0,1)*255+.5)).crop((0,990,3600,5400-0)).crop((0,0,3528,4410));o=o.resize((2400,3000),3)
else:
    I=np.array(Image.open('px3/o4219152.jpg').convert('RGB')).astype('f4')/255;S=3.
    hazirla([(645,322),(700,345),(840,405),(992,473),(925,600),(862,720),(830,799),(574,799),(369,673),(500,505)],S);ob=nesne([[(560,120),(860,120),(1010,330),(1010,480),(900,440),(720,400),(625,396)],[(650,799),(655,730),(700,695),(760,672),(800,690),(835,655),(872,655),(875,720),(850,799)]],S)
    sil([[(585,405),(625,398),(700,395),(715,400),(715,455),(600,455)],[(538,430),(672,430),(672,535),(538,535)],[(478,525),(608,525),(608,618),(478,618)],[(418,598),(532,598),(532,692),(418,692)]],S,90,ob)
    D=g('hrd-boxy-kalip');duz(D,103,123,20)
    A=np.ones((2350,1980,3),'f4');c=cizim(D,123,1080,.40,renk=True,sd=7);print(c.shape);yap(A,c,130,760);yaz_(A,'güneş baskı',330,520,170);logo_(A,1420,560,360);yaz_(A,'turuncu, sarı,\nmavi',1400,800,120)
    I=bas(A,[(645,322),(992,473),(752,868),(369,673)],S,ob);o=Image.fromarray(np.uint8(I.clip(0,1)*255+.5)).crop((1035,0,2955,2400)).resize((2400,3000),3)
o.save(f'd14{K}.png');o.resize((960,1200),3).save(f'd14{K}.jpg');Image.fromarray(ob*255).resize((600,int(600*ob.shape[0]/ob.shape[1]))).save(f'ob{K}.png')
