import sys;sys.path.insert(0,'.')
from kagit import *
S='akrep-nakisli-premium-oversize-baggy-jean-pantolon';rng=np.random.default_rng(40)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3000,2250;z=Kagit(W,H,seed=401)
UST=None
for i,cx in((2,1500),(0,560),(3,2440)):
    a=al(S,i);h0,w0=a.shape[:2];G=cv2.GaussianBlur(a,(0,0),1.).astype('f4');Y,X=np.mgrid[:h0,:w0].astype('f4');X/=w0;Y/=h0
    s_=np.zeros((h0,w0),bool);s_[:,:110]=s_[:,-110:]=True;s_[:int(.12*h0)]=False;ka=G[s_];B=lambda x,y:np.stack([np.ones_like(x),x,y,x*x,y*y,x*y],-1);co=np.linalg.lstsq(B(X[s_],Y[s_])[::5],ka[::5],rcond=None)[0];ar=B(X,Y)@co;d=np.abs(G-ar).max(2)
    g=np.full((h0,w0),cv2.GC_PR_BGD,'u1');g[d>16]=cv2.GC_PR_FGD;g[cv2.erode(np.uint8(d>45),np.ones((7,7)))>0]=cv2.GC_FGD;g[s_&(d<9)]=cv2.GC_BGD
    cv2.grabCut(a[...,::-1].copy(),g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);k=np.uint8((g==1)|(g==3));k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5),'u1'))
    n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());inv=np.uint8(k==0);n,l,st,_=cv2.connectedComponentsWithStats(inv,connectivity=4)
    for q in range(1,n):
        if st[q,4]<2500:k[l==q]=1
    bel=int(.13*h0);al_=np.uint8((G.min(2)>112)&(G.max(2)-G.min(2)<30));al_[:int(.74*h0)]=0;al_=cv2.morphologyEx(al_,cv2.MORPH_OPEN,np.ones((7,7),'u1'));n_,l_,t_,_=cv2.connectedComponentsWithStats(al_);al_=np.uint8(np.isin(l_,[q for q in range(1,n_) if t_[q,4]>900]));k[cv2.dilate(al_,np.ones((5,5),'u1'))>0]=0;k[int(.90*h0):]=0
    k[int(.7*h0):]=cv2.morphologyEx(k[int(.7*h0):],cv2.MORPH_OPEN,cv2.getStructuringElement(2,(15,15)))
    if UST is None:UST=(k.copy(),cv2.cvtColor(a,6).astype('f4'))
    else:
        g2=cv2.cvtColor(a,6).astype('f4');R=UST[1][60:170,60:1000];r_=cv2.matchTemplate(g2[:260],R,cv2.TM_CCOEFF_NORMED);_,sk,_,(mx,my)=cv2.minMaxLoc(r_);dx,dy=mx-60,my-60;print('kay',i,dx,dy,sk)
        T=cv2.warpAffine(UST[0],np.float32([[1,0,dx],[0,1,dy]]),(w0,h0),borderMode=cv2.BORDER_REPLICATE);k[:bel]=np.maximum(k[:bel],T[:bel])
    n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax())
    k=cv2.erode(k,np.ones((3,3)),borderValue=1);xs=np.where(k.any(0))[0];ys=np.where(k.any(1))[0];y1=min(h0,ys.max()+14);x0=max(0,xs.min()-14);x1=min(w0,xs.max()+14);a=a[:y1,x0:x1];k=k[:y1,x0:x1]
    f=1.27;a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),2)>.5);px,py=int(cx-w/2),460;print(h,w)
    z.F[py:py+h,px:px+w]=np.dstack([a/255.,cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),'u1'),borderValue=1).astype('f4'),(0,0),1.1)])
    Y,X=np.mgrid[:h,:w].astype('f4');kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((4,4),'u1')).astype('f4'),(0,0),1.);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();K=np.maximum(cv2.remap(kn,X+j*4+5,Y+j*2,1),cv2.remap(kn,X-j*3-4,Y-2,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('akrep',150,85,235,rot=2,kal=700,koyu=1);z.cizgi([(160,370),(360,360),(640,344)],6,.95,tek=2);z.logo(lg,2420,165,420)
A,F_=z.bas();Image.fromarray(A).save('tex/k40.png');Image.fromarray(F_).save('tex/k40f.png');Image.fromarray(A).resize((1800,1350)).save('t6.jpg')

# --- denim astar ve etiket
N,M_=3400,2700;yy,xx=np.mgrid[:M_,:N].astype('f4');nr=lambda sx,sy:(lambda g:g/g.std())(cv2.GaussianBlur(rng.normal(0,1,(M_,N)).astype('f4'),(0,0),sigmaX=sx,sigmaY=sy))
p=8.5;tw=np.sin((xx+yy)*2*np.pi/p/1.414+nr(5,5)*.55);sl=nr(1.4,26);fa=np.exp(-(((xx-N*.47)/(N*.36))**2+((yy-M_*.5)/(M_*.34))**2)*1.3)+.06*cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(M_//20,N//20)).astype('f4'),(0,0),5),(N,M_))*12
a=np.array([40,37,41],'f4')+fa[...,None].clip(0,1.2)*np.array([44,38,38],'f4');a=a*(1+.20*tw+.10*sl)[...,None]+np.clip(tw-.45,0,1)[...,None]*16
Image.fromarray(np.uint8(a.clip(0,255))).save('tex/k40d.png');Image.fromarray(np.uint8((tw*50+sl*14+128).clip(0,255))).save('tex/k40db.png')
def F(n,s,w=None):
    f=ImageFont.truetype('fonts/'+n,s);f.set_variation_by_axes([w]);return f
def etiket(t,fn,w=760,h=330):
    im=np.full((h*2,w*2,3),(240,235,220),'f4')+cv2.GaussianBlur(rng.normal(0,1,(h*2,w*2)).astype('f4'),(0,0),2)[...,None]*9;im=Image.fromarray(np.uint8(im.clip(0,255)));d=ImageDraw.Draw(im);d.rectangle((28,28,w*2-28,h*2-28),outline=(40,38,40),width=5)
    q=lg.resize((420,int(420*lg.height/lg.width)));im.paste((30,28,30),(80,90),q.point(lambda v:255-v))
    d.text((80,215),t[0],font=F('Caveat.ttf',230,700),fill=(34,32,40));d.text((80,478),t[1],font=F('Caveat.ttf',140,700),fill=(150,24,32));im.save(f'tex/{fn}.png')
etiket(('akrep','iplik dolgu, denim üstü'),'k40e')
