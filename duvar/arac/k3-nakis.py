import sys;sys.path.insert(0,'.')
from kagit import *
S='dragon-nakisli-premium-oversize-baggy-esofman-alti'
# 1) kumaş: siyah bez + tebeşir taslak + gerçek nakış
a=al(S,3)[:1345,150:868].copy();h,w=a.shape[:2];f=2.6;a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_LANCZOS4);h,w=a.shape[:2]
b=cv2.GaussianBlur(a,(0,0),3).astype('f4');mx,mn=b.max(2),b.min(2);nk=np.uint8((mx>62)|(mx-mn>40))
# bacağın dışındaki beyaz zemini at: kenardan akıt
ff=np.uint8(mn>225);n,l,st,_=cv2.connectedComponentsWithStats(ff);dis=np.zeros_like(ff)
for i in range(1,n):
    x,y,ww,hh,ar=st[i]
    if (x<=1 or x+ww>=w-1) and ar>w*h*.006:dis[l==i]=1
dis=cv2.dilate(dis,np.ones((41,41),np.uint8));nk[dis>0]=0
nk=cv2.morphologyEx(nk,cv2.MORPH_CLOSE,np.ones((19,19),np.uint8));n,l,st,_=cv2.connectedComponentsWithStats(nk);nk=np.isin(l,[i for i in range(1,n) if st[i,4]>2500]).astype(np.uint8)
W,H=5400,5800;PM=W/.514;ox,oy=(W-w)//2+20,(H-h)//2;nk[int(h*.968):]=0;print(a.shape,PM)
z=KaraKagit(W,H,seed=9,pp=(.052,.052,.057));Y,X=np.mgrid[:h,:w].astype('f4')
L,R=bolge(a,nk,4,seed=3);K=kalem(a,nk,L,5,tone=.0)
r=np.random.default_rng(5);u=Y/h+.22*(X/w-.5);v=(X-Y*.25)/15;q=r.normal(0,1,3000)[np.floor(v).astype(int)%3000]*.013+gur(3,(h,w),200)*.012;isl=np.clip((.60-u-q)*h/3,0,1)
z.koy(np.clip(K*1.1,0,1)*(1-isl),None,ox,oy);fm=cv2.GaussianBlur(cv2.erode(nk,np.ones((7,7),np.uint8)).astype('f4'),(0,0),1.6)*isl;z.F[oy:oy+h,ox:ox+w]=np.dstack([a.astype('f4')/255,fm])
A,F_=z.bas()
# dokuma dokusu
yy,xx=np.mgrid[:H,:W];t=(np.sin(xx*2*np.pi/9)*np.sin(yy*2*np.pi/9)>0).astype('f4');t=cv2.GaussianBlur(t,(0,0),1.6);tw=1+(t-.5)*.55*(1-F_[...,3].astype('f4')/255);A=np.uint8(np.clip(A*tw[...,None],0,255));Image.fromarray(A).save('tex/k3.png');Image.fromarray(F_).save('tex/k3f.png')
hh=np.clip(cv2.GaussianBlur(np.float32(F_[...,3])/255,(0,0),5)*200+t*28+cv2.GaussianBlur(cv2.cvtColor(F_[...,:3],cv2.COLOR_RGB2GRAY).astype('f4'),(0,0),1.2)*.10*(F_[...,3]>0),0,255);Image.fromarray(np.uint8(hh)).save('tex/k3h.png')
# son dikişin yeri (kumaş koordinatı): ipin çıktığı nokta
m=(fm>.5);ys,xs=np.where(m);j=np.argsort(ys)[-400:];k=j[len(j)//2];red=(a[ys[k],xs[k]]);print('uc',(ox+xs[k])/W-.5,.5-(oy+ys[k])/H,red);np.save('tex/k3uc.npy',np.array([(ox+xs[k])/W-.5,.5-(oy+ys[k])/H]))
# 2) yandaki eskiz kâğıdı
P=Kagit(1900,2500,seed=12);b0=a[:int(h*.36)];n0=nk[:int(h*.36)];s_=1500/w;b2=cv2.resize(b0,None,fx=s_,fy=s_,interpolation=cv2.INTER_AREA);n2=cv2.resize(n0,(b2.shape[1],b2.shape[0]),interpolation=cv2.INTER_NEAREST);L2,_=bolge(b2,n2,4,seed=3);K2=kalem(b2,n2,L2,8,tone=.9);P.koy(np.clip(K2*1.2,0,1),None,190,480)
P.yazi('ejderha nakışı',120,90,250,rot=2,kal=700,koyu=1);P.cizgi([(130,370),(700,350),(1330,330)],6,.9,tek=2)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();P.logo(lg.crop(b_),1370,2310,400)
P.yazi('iplikler',130,1590,170,rot=2,koyu=1)
for q_,(c_,ad) in enumerate([((186,22,28),'kırmızı'),((236,232,222),'krem'),((140,96,58),'kahve'),((70,70,74),'füme')]):
    P.boya(140+q_*430,1830,300,190,c_,seed=q_+3);P.yazi(ad,160+q_*430,2070,120,rot=(1,-1,2,0)[q_],koyu=1)
A,_=P.bas();Image.fromarray(A).save('tex/k3p.png');w1=Image.fromarray(np.uint8(z.F[...,:3]*0));T=Image.open('tex/k3.png').convert('RGB');g=Image.open('tex/k3f.png');T.paste(g.convert('RGB'),(0,0),g.getchannel('A'));T=T.resize((1050,1300));c=Image.new('RGB',(2050,1300));c.paste(T,(0,0));c.paste(Image.fromarray(A).resize((988,1300)),(1060,0));c.save('t5.jpg')
