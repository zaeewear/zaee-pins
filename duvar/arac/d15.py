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
    I=np.array(Image.open('px3/o8527905.jpg').convert('RGB')).astype('f4')/255;S=1.;c_=lambda L:[(x*2.7,y*2.7+1620) for x,y in L]
    hazirla(c_([(490,311),(917,274),(889,535),(790,550),(690,563),(600,574),(537,580),(450,577),(398,572)]),S);ob=np.zeros(I.shape[:2],np.uint8)
    sil([c_([(570,320),(810,300),(800,380),(775,420),(755,495),(705,520),(690,572),(600,576),(540,568),(575,470)])],S,200,ob)
    D=g('vnm-premium-tasli')
    A=np.ones((1500,2000,3),'f4');c=cizim(D,2,1060,.40,renk=True,sd=7);print(c.shape);yap(A,c,120,(1500-c.shape[0])//2+120);yaz_(A,'vnm tişört',1180,300,190);logo_(A,1500,1330,360);yaz_(A,'sırtta\ntaş kanat',1290,700,150)
    I=bas(A,c_([(487,310),(918,273),(890,537),(395,574)]),S,ob,1.2);o=Image.fromarray(np.uint8(I.clip(0,1)*255+.5)).crop((640,0,3336,3370)).resize((2400,3000),3)
else:
    I=np.array(Image.open('px3/o4238498.jpg').convert('RGB')).astype('f4')/255;S=1.;c_=lambda L:[(x*1.92,y*1.92+840) for x,y in L]
    L_=[(54,286),(500,190),(520,258),(560,335),(600,405),(640,478),(680,555),(695,600),(725,640),(232,768)];R_=[(590,205),(735,170),(948,128),(985,176),(1240,505),(1180,530),(800,612),(770,560),(690,410),(640,300)]
    hazirla(c_(L_),S);p1=pg.copy();hazirla(c_(R_),S);pg=np.maximum(pg,p1)
    ob=nesne([c_([(830,160),(1400,60),(1400,300),(1230,400),(1080,475),(1040,430),(930,410),(850,370),(850,290),(825,270)]),c_([(560,90),(765,90),(750,178),(690,190),(560,196)])],S,.16,.45)
    sil([c_([(75,300),(480,215),(545,350),(560,395),(655,560),(665,590),(560,625),(280,700),(225,700),(180,560),(95,420)]),c_([(678,214),(770,222),(805,175),(930,138),(945,190),(840,262),(850,375),(905,395),(905,515),(790,545),(720,410)]),c_([(925,370),(1185,370),(1185,470),(1060,535),(1000,565),(930,545)])],S,170,ob)
    D=g('geisha')
    A=np.ones((2150,1750,3),'f4');c=cizim(D,150,890,.40,renk=True,sd=7);print(c.shape);yap(A,c,590,340);yaz_(A,'geisha eşofman',210,110,170);logo_(A,1290,1960,300);yaz_(A,'zambaklar\npaçada',130,1180,110)
    q=pg.copy();pg[:]=p1;I=bas(A,c_([(50,282),(513,182),(752,640),(215,783)]),S,ob,1.0);pg[:]=q&(1-p1)
    B_=np.ones((2150,1750,3),'f4');yaz_(B_,'sağda\nkimonolu\ngeisha',170,760,135);yaz_(B_,'lastikli paça',170,1400,135)
    I=bas(B_,c_([(570,195),(950,120),(1245,500),(790,620)]),S,ob,1.0)
    o=Image.fromarray(np.uint8(I.clip(0,1)*255+.5)).crop((90,0,2010,2400)).resize((2400,3000),3)
o.save(f'd15{K}.png');o.resize((960,1200),3).save(f'd15{K}.jpg');Image.fromarray(ob*255).resize((600,int(600*ob.shape[0]/ob.shape[1]))).save(f'oc{K}.png')
