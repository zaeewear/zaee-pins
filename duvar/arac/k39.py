import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='eye-of-horus-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti';rng=np.random.default_rng(39)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=2700,3000;z=Kagit(W,H,seed=391)
for i,cx,y0 in((4,520,440),(5,1350,440),(6,2180,440),(0,935,1690),(7,1765,1690)):
    a=al(S,i);n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(cv2.GaussianBlur(a,(0,0),.6).min(2)>236),connectivity=4);k=np.ones(a.shape[:2],'u1')
    for q in range(1,n):
        if st[q,4]>60:k[l==q]=0
    n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());ys,xs=np.where(k);e=14;c=slice(ys.min()-e,ys.max()+e),slice(xs.min()-e,xs.max()+e);a=a[c];k=k[c];f=1190/a.shape[0]
    a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);m=cv2.resize(k.astype('f4'),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA);m=np.clip(m*1.6-.6,0,1);h,w=m.shape;px,py=int(cx-w/2),y0;z.F[py:py+h,px:px+w]=np.dstack([a/255.,m]);print(h,w)
    Y,X=np.mgrid[:h,:w].astype('f4');kn=cv2.GaussianBlur(cv2.morphologyEx(np.uint8(m>.5),cv2.MORPH_GRADIENT,np.ones((3,3),'u1')).astype('f4'),(0,0),.9);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),40);j/=j.std();K=np.maximum(cv2.remap(kn,X+j*3+5,Y+j*2+2,1),cv2.remap(kn,X-j*2-4,Y-3,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('papirüs',140,95,235,rot=2,kal=700,koyu=1);z.cizgi([(150,380),(420,369),(800,351)],6,.95,tek=2);z.logo(lg,2130,175,410)
A,F_=z.bas();Image.fromarray(A).save('tex/k39.png');Image.fromarray(F_).save('tex/k39f.png')
# --- papirüs
N,M_=2800,2240
def gz(sx,sy):
    kx,ky=max(1,int(sx/3)),max(1,int(sy/3));g=cv2.GaussianBlur(cv2.resize(rng.normal(0,1,(M_//ky+2,N//kx+2)).astype('f4'),(N,M_),interpolation=cv2.INTER_CUBIC),(0,0),sigmaX=sx,sigmaY=sy);return g/g.std()
Y,X=np.mgrid[:M_,:N].astype('f4');wx=X+gz(400,60)*5;wy=Y+gz(60,400)*5
def serit(u,n,w0):
    kk=np.cumsum(rng.uniform(.8,1.25,n)*w0);i=np.digitize(u,kk);t=rng.normal(0,1,n+2)[i];d=np.min(np.stack([np.abs(u-np.r_[0,kk][i]),np.abs(u-np.r_[kk,kk[-1]+w0][i])]),0);return t,np.exp(-(d/3.2)**2),np.exp(-(d/13)**2)
t1,k1,g1=serit(wx,60,84);t2,k2,g2=serit(wy,60,88)
lif=gz(1.1,150)*.55+gz(1.6,60)*.5+gz(130,1.1)*.45+gz(60,1.7)*.35
ton=.0+t1*.030+t2*.030+lif*.032+(g1+g2)*-.035-(k1+k2)*.07+gz(180,180)*.035
B=np.array([205,168,108],'f4')*(1+ton[...,None]*np.array([.9,1.05,1.35]));kz=gz(3,3)*gz(50,50);B*=1-.05*np.clip(cv2.GaussianBlur(kz,(0,0),2)-1.0,0,2)[...,None]
ink=np.clip(1+lif*.10+gz(1,1)*.05,.6,1.1)
def boya(m,col,op=.93):
    global B
    m=np.clip(cv2.GaussianBlur(np.asarray(m,'f4'),(0,0),1.3),0,1);ak=op*np.clip(ink-.10*np.clip(lif-.9,0,2)-.12*np.clip(gz(26,26)-.4,0,2),0,1);a=(m*ak)[...,None];B=B*(1-a)+np.array(col,'f4')*(1+.05*gz(50,20)[...,None]+.05*lif[...,None])*a
def cizgi(fn,w,col,op):
    m=np.zeros((M_,N),'u1');fn(m,w);boya(m/255.,col,op*.9)
KY,BR,LA,KR,PM,GR,KH=(24,21,20),(112,22,34),(28,44,96),(238,226,198),(214,120,150),(138,136,132),(168,70,42)
def izg(m,w):
    for x in range(330,N-300,145):cv2.line(m,(x,330),(x,M_-330),255,w,cv2.LINE_AA)
    for y in range(330,M_-300,145):cv2.line(m,(330,y),(N-330,y),255,w,cv2.LINE_AA)
cizgi(izg,3,KH,.42)
a=al(S,4);e=a[560:680,857:1007];q=16;v=cv2.resize(e.max(2).astype('f4'),None,fx=q,fy=q,interpolation=cv2.INTER_CUBIC);g_=np.uint8(cv2.GaussianBlur(v,(0,0),7)>112);g_[:,int(118*q):][:int(0)]=0
n,l,st,_=cv2.connectedComponentsWithStats(g_);E=np.zeros_like(g_)
for i in range(1,n):
    if st[i,4]>8000 and st[i,0]+st[i,2]<g_.shape[1]-4:E[l==i]=1
n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(E==0),connectivity=4)
for i in range(1,n):
    if st[i,4]<4000:E[l==i]=1
ys,xs=np.where(E);E=E[ys.min()-20:ys.max()+20,xs.min()-20:xs.max()+20];f=1560/E.shape[1];E=np.uint8(cv2.GaussianBlur(cv2.resize(E.astype('f4'),None,fx=f,fy=f),(0,0),5)>.5);eh,ew=E.shape;print('goz',ew,eh)
T=np.zeros((M_,N),'u1');ox,oy=(N-ew)//2,(M_-eh)//2;T[oy:oy+eh,ox:ox+ew]=E
n,l,st,cn=cv2.connectedComponentsWithStats(T);ks=sorted(range(1,n),key=lambda i:cn[i][1]);kas=l==ks[0];govde=(T>0)&~kas
n,l,st,cn=cv2.connectedComponentsWithStats(np.uint8(T==0),connectivity=4);ic=[i for i in range(1,n) if st[i,4]>6000 and i!=l[2,2]];ic=sorted(ic,key=lambda i:cn[i][0]);print(len(ic),[cn[i] for i in ic])
for i in ic:
    big=cv2.dilate(np.uint8(l==i),np.ones((9,9)));iris=250<abs(st[i,2]) and st[i,3]>.55*st[i,2] and st[i,1]<M_/2 and cn[i][0]<N/2+60 and st[i,4]<90000
    boya(big,BR if iris else KR,.93)
yar=np.clip((ox+ew*.60+gz(8,8)*12+.35*(Y-oy)-X)/10,0,1)
def ince(m,c):boya(cv2.morphologyEx(np.uint8(m),cv2.MORPH_GRADIENT,np.ones((7,7),'u1')),c,.75)
ince(T>0,KH);boya(kas*yar,LA,.95);boya(govde*np.clip((ox+ew*.80+gz(8,8)*12-X)/10,0,1),KY,.95)
# kenar suyu
def kutu(x0,y0,x1,y1,c,dolu):
    m=np.zeros((M_,N),'u1');cv2.rectangle(m,(int(x0),int(y0)),(int(x1),int(y1)),255,-1 if dolu else 4,cv2.LINE_AA);boya(m/255.,c if dolu else KH,.90 if dolu else .7)
R=[LA,KR,BR,GR,PM,KR]
b0,bw=170,78;yol=[('u',b0,N-b0),('r',b0,M_-b0),('d',b0,N-b0),('l',b0,M_-b0)];i=0;top=[]
for yon,s0,s1 in yol:
    s=s0+bw+14;
    while s<s1-bw-60:
        L=[150,46][i%2];ee=min(s+L,s1-bw-14);top.append((yon,s,ee,R[(i//2)%5] if i%2==0 else KY));s=ee+16;i+=1
nT=len(top);bos={k for k,(yon,s,e_,c) in enumerate(top) if (yon=='r' and s>M_*.45) or (yon=='d' and s>N*.55)}
for k_,(yon,s,e_,c) in enumerate(top):
    d=k_ not in bos
    if yon=='u':kutu(s,b0,e_,b0+bw,c,d)
    if yon=='d':kutu(s,M_-b0-bw,e_,M_-b0,c,d)
    if yon=='l':kutu(b0,s,b0+bw,e_,c,d)
    if yon=='r':kutu(N-b0-bw,s,N-b0,e_,c,d)
def cer(m,w):
    for o in(-16,bw+16):cv2.rectangle(m,(b0+o,b0+o),(N-b0-o,M_-b0-o),255,w,cv2.LINE_AA)
cizgi(cer,7,KY,.9)
# yıpranmış kenar
ke=np.minimum(np.minimum(X-46-gz(26,60)*9,N-46-X+gz(26,60)*9),np.minimum(Y-46-gz(60,26)*9,M_-46-Y+gz(60,26)*9));tel=np.where(np.minimum(X,N-X)<np.minimum(Y,M_-Y),gz(60,1.5),gz(1.5,60));al_=np.clip((ke+tel*5.5)/3,0,1);B*=(1-.22*np.exp(-np.clip(ke,0,999)/26))[...,None]
Image.fromarray(np.dstack([np.uint8(B.clip(0,255)),np.uint8(al_*255)])).save('tex/k39p.png');hb=lif*.5+(g1+g2)*.5-(k1+k2)*.4+t1*.15+t2*.15;hb=(hb-hb.min())/(hb.max()-hb.min());Image.fromarray(np.uint8(hb*255)).save('tex/k39b.png')
O=Image.new('RGB',(2300,1100));O.paste(Image.fromarray(A).resize((990,1100)),(0,0));p=Image.open('tex/k39p.png');p.thumbnail((1290,1100));O.paste(p,(1000,0),p);O.save('t6.jpg')
