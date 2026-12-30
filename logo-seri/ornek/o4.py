from o3 import *
def pirlanta(m,sp=34,seed=1,renk=(1,1,1),kap=1.):
    """mikro kakma: her taşta tabla, yıldız ve kuşak yüzeyleri; yüzey başına ayrı yansıma. 2 kat örnekli"""
    r=np.random.default_rng(seed);o=np.zeros((H,W,3),'f4');dy=sp*.866
    for ox,oy in((-.25,-.25),(.25,-.25),(-.25,.25),(.25,.25)):
        x=X+ox;y=Y+oy;best=np.full((H,W),1e9,'f4');bi=np.zeros((H,W),'i4');bx=np.zeros((H,W),'f4');by=bx.copy();j0=np.floor(y/dy)
        for dj in(0,1):
            j=j0+dj;of=(j%2)*.5;i=np.round(x/sp-of);px=x-(i+of)*sp;py=y-j*dy;d=px*px+py*py;q=d<best;best=np.where(q,d,best);bx=np.where(q,px,bx);by=np.where(q,py,by);bi=np.where(q,(j*97+i).astype('i4'),bi)
        N=bi.max()+2;R=np.sqrt(best)/(sp*.5);g=np.random.default_rng(seed+1);fz=g.uniform(0,6.28,N).astype('f4');tb=g.random((N,25)).astype('f4');th=(np.arctan2(by,bx)+fz[bi])%(2*np.pi);k=th/(np.pi/4);f8=np.floor(k).astype(int)%8;u=np.abs(k-np.floor(k)-.5)*2
        k2=(k+.5);f8b=np.floor(k2).astype(int)%8;u2=np.abs(k2-np.floor(k2)-.5)*2
        tabla=R<.50+.05*u;yil=(~tabla)&(R<.72+.0*u-.16*u2+.10);kus=~(tabla|yil)
        idx=np.where(tabla,(np.floor(k*2).astype(int)%16)//2,np.where(yil,8+f8b,16+f8));v=tb[bi,idx];br=np.where(v<.40,.04+.35*v,np.where(v<.72,.18+.75*(v-.40),np.where(v<.90,.62+1.2*(v-.72),1.25)))
        br=br*(1.0+.35*(by/(sp*.5))*-1)*np.where(tabla,.95,1.);br=br*(1-.75*aa((R-.93)*sp*.5,2));kn=aa(R*sp*.5-sp*.485,1.5)
        hue=tb[bi,24];c=np.stack([1+.16*np.sin(v*40+k_) for k_ in(0,2.1,4.2)],-1)*np.array(renk,'f4');c=br[...,None]*c;c=np.where((v>.90)[...,None],br[...,None]*(np.array(renk,'f4')*.35+.65),c);tr=.10+.10*np.sin(bi*1.7)
        o+=np.clip(c*(1-kn[...,None])+kn[...,None]*np.array(renk,'f4')*tr[...,None],0,1.3)/4
    l=1+.16*np.sin(X/260+Y/330)+.10*noise(180,seed+3,2);return np.clip(o*l[...,None]*kap,0,1.2).astype('f4')
def parilti(im,m,n,seed,r=(28,80),c=(1,1,1)):
    g=np.random.default_rng(seed);ys,xs=np.where(m>.9)
    for i in g.integers(0,len(ys),n):im[max(0,ys[i]-90):ys[i]+90,max(0,xs[i]-90):xs[i]+90]=_p(im,xs[i],ys[i],g.uniform(*r),g.uniform(.6,1),c)
    return im
def _p(im,x,y,r,k,c):
    S=np.s_[max(0,y-90):y+90,max(0,x-90):x+90];u=X[S]-x;v=Y[S]-y;f=np.exp(-np.abs(u)/(r*.23))*np.exp(-(v/1.3)**2)+np.exp(-np.abs(v)/(r*.3))*np.exp(-(u/1.3)**2)+np.exp(-(np.hypot(u,v)/3.2)**2);return 1-(1-np.clip(im[S],0,1))*(1-np.clip(f*k,0,1)[...,None]*np.array(c,'f4'))
def yildiz5():  # yıldızı dört harf dolduruyor, pırlanta kakma
    cx,cy,R=1200,1540,1080;P=np.array([[np.cos(-np.pi/2+i*np.pi/5)*(R if i%2==0 else R*.44)+cx,np.sin(-np.pi/2+i*np.pi/5)*(R if i%2==0 else R*.44)+cy] for i in range(10)]);s=ciz([P])
    p=lambda *L:ciz([np.array(L,'f8')])
    z=p((150,1190),(905,1140),(905,1470),(785,2050),(905,1975),(905,2230),(520,2460),(748,1690),(765,1405),(380,1405))
    a=p((925,1100),(1192,400),(1192,2040),(1110,2100),(1110,1830),(1010,1890),(1010,2160),(925,2220))*(1-p((1010,1290),(1110,1060),(1110,1640),(1010,1690)))
    e=p((1212,400),(1480,1100),(1480,1385),(1330,1385),(1330,1530),(1445,1530),(1445,1700),(1330,1700),(1330,1920),(1480,2010),(1480,2215),(1212,2045))
    e2=p((1500,1130),(2270,1190),(1960,1385),(1622,1385),(1622,1495),(1900,1495),(1700,1660),(1622,1660),(1622,2010),(1900,2010),(1900,2460),(1500,2220))
    m=np.max([z,a,e,e2],0)*s;M=np.array([[.92,0,96],[0,.92,130]],'f4');m=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_AREA);m=dik(m,4);k=grow(m,4);im=zemin('#040405');kc=render3(bev(k,20,.6),k,KR,'studio_small_03',rot=150,guc=1.4,spp=24,st=3);im=over(im,film(kc),k);t=grow(m,-9);im=over(im,pirlanta(t,30,5,kap=1.45),t);im=parilti(im,t,70,4)
    for a_,b_,r in((1200,630,230),(2075,1236,200),(330,1240,190),(640,2320,150),(1760,2330,170)):im=pul(im,a_,b_,r)
    save(isik(im,.16,.88),'yildiz5')
def pembe():    # üç satır, pembe krom içinde taş
    m=np.zeros((H,W),'f4')
    for s,x,y,w,r in(('Zaee',1140,1010,1330,-4),('Dream',1210,1500,1720,-3),('Club',1230,1980,1200,-4)):m=np.maximum(m,put(text(s,'chango' if 0 else 'spicyrice',900,.02),x,y,w,None,r))
    def kalp(x,y,s,a):
        u=((X-x)*np.cos(a)+(Y-y)*np.sin(a))/s;v=-(-(X-x)*np.sin(a)+(Y-y)*np.cos(a))/s+.1;return aa(-((u*u+v*v-1)**3-u*u*v**3)*s*.25,2)
    kl=np.max([kalp(2030,960,120,.25),kalp(400,1960,125,-.25),kalp(2040,2010,125,.2)],0);ic=np.maximum(m,kl);from scipy.ndimage import binary_fill_holes as bf;k=dik(grow(1-grow(1-bf(grow(ic,95)>.5).astype('f4'),58),2),14);k=np.maximum(k,grow(ic,24));k2=dik(grow(k,30),10)
    a=render3(bev(k2,26,.6),k2,{'Base Color':(.85,.80,.92,1),'Metallic':1,'Roughness':.06},'studio_small_08',rot=180,guc=1.5,spp=24,st=3);b=render3(gf(bev(k,34,.6),2),k,{'Base Color':(1,.03,.30,1),'Metallic':1,'Roughness':.08,'Coat Weight':1},'studio_small_08',rot=0,guc=2.,spp=24,st=3)
    im=over(zemin('#040304'),film(a),k2);im=over(im,film(b),k);im=im*(1-(grow(ic,6)*(1-ic)*.6)[...,None]);im=over(im,pirlanta(m,25,3,kap=2.3),m);im=over(im,pirlanta(kl,40,7,(1,.14,.45),2.2),kl);im=parilti(im,m,60,4)
    for x,y,r in((520,850,190),(1990,1330,180),(470,1500,140),(1720,2110,150),(1030,1180,120)):im=pul(im,x,y,r,1,(1,.93,.97))
    save(isik(im,.15,.9),'pembe')
def plaka():    # kabartma plaka + dikenli tel
    cx,cy,w,h=1200,1500,1620,810;p=yc(cx,cy,w,h,64);n1=noise(300,2,3);n2=noise(14,3,3)
    z=put(text('ZAEE','big-shoulders-display',900,.05),cx,1545,1180,430);z=grow(z,9);hy=np.full((H,W),30.,'f4')*0+34
    hy=hy-gf(aa(18-np.abs(sdf(p)-46)),6)*12+gf(grow(z,3),5)*30+n1*1.6+n2*.25;hy=np.minimum(hy,bev(p,20)*1.7+4)
    col=np.ones((H,W,3),'f4')*np.array([.70,.69,.63],'f4');col*=(1+.05*n1+.05*noise(40,7,3))[...,None]
    pas=np.clip((noise(90,21,4)+.6*n2-1.35-.8*np.exp(-np.clip(sdf(p),0,None)/40)*-1)*1.4,0,1)
    l=np.zeros((H,W),'f4');l=np.maximum(l,put(text('STREET','playfair-display',500,.02),760,1215,520,108));l=np.maximum(l,put(text('CULTURE','playfair-display',500,.02),1640,1215,520,108))
    col=over(col,full('#B00F1C')**2.2,l*aa((1.9-n2*.7-noise(60,31,2)*.5)*2));s=put(text('Z-26','big-shoulders-display',500,.06),1200,1222,150,70);col=over(col,full('#1B2A55')**2.2,s)
    col=over(col,full('#13235A')**2.2,z*aa((2.0-n2*.75-noise(70,33,2)*.55)*2));al=yc(cx,1836,900,84,10);a2=put(text('MADE FOR THE STREET','saira',500,.10),cx,1836,760,36);col=over(col,np.ones((H,W,3),'f4')*.03,a2)
    col=over(col,np.ones((H,W,3),'f4')*np.array([.16,.055,.018],'f4'),pas*.85)
    for x in(620,1780):
        for y in(1165,1838):
            q=np.hypot(X-x,Y-y);col=over(col,np.ones((H,W,3),'f4')*.25,aa(27-q));hy=np.maximum(hy,(aa(27-q)*(54+np.sqrt(np.clip(27*27-q*q,0,None))*.4)));hy=np.where((np.abs(Y-y-(X-x)*.4)<4)&(q<20),hy-9,hy)
    r=render3(gf(hy,1.2),p,{'Metallic':.0,'Roughness':.5,'Specular IOR Level':.35},'studio_small_03',rot=40,guc=.42,spp=32,st=2,renk=col,cards=((-3,-2,3,1,1,45,(1,.97,.92)),))
    im=zemin('#070707');sh=cv2.resize(gf(cv2.resize(np.roll(p,26,0),(600,750)),12),(W,H));im*=(1-.6*sh)[...,None];im=over(im,film(r),p)
    # tel
    T=np.zeros((H,W),'f4');Th=np.zeros((H,W),'f4');rng=np.random.default_rng(4)
    def tel(P,t0=0):
        nonlocal T,Th
        C=spline(P,60);L=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))];n=int(L[-1]/3);C=np.c_[np.interp(np.linspace(0,L[-1],n),L,C[:,0]),np.interp(np.linspace(0,L[-1],n),L,C[:,1])];tg=np.gradient(C,axis=0);tg/=np.hypot(*tg.T)[:,None];N=np.c_[-tg[:,1],tg[:,0]];ph=np.arange(n)*3/30.+t0
        for s_ in(0,np.pi):
            q=C+N*(np.sin(ph+s_)*7)[:,None];dz=np.cos(ph+s_)*7
            for (x,y),d in zip(q,dz):bas(x,y,6.5,d+80)
        for i in range(70,n-30,rng.integers(105,120)):
            x,y=C[i];a=np.arctan2(*tg[i][::-1])
            for j in np.linspace(-1,1,36):bas(x+tg[i][0]*j*13+N[i][0]*np.sin(j*9)*13,y+tg[i][1]*j*13+N[i][1]*np.sin(j*9)*13,5.5,92)
            for b_ in(.9,2.2,-.9,-2.2):
                for j in np.linspace(.15,1,26):bas(x+np.cos(a+b_)*52*j,y+np.sin(a+b_)*52*j,5.6*(1.12-j)+.8,92)
    def bas(x,y,r,z_):
        nonlocal T,Th
        x0,x1,y0,y1=int(x-r-2),int(x+r+3),int(y-r-2),int(y+r+3);S=np.s_[y0:y1,x0:x1];q=np.hypot(X[S]-x,Y[S]-y);a=aa(r-q);T[S]=np.maximum(T[S],a);Th[S]=np.maximum(Th[S],np.where(q<r+1,z_+np.sqrt(np.clip(r*r-q*q,0,None)),0))
    x0,x1,y0,y1=cx-w/2-14,cx+w/2+14,cy-h/2-14,cy+h/2+14
    tel([(x0+30,y0-26),(700,y0+16),(1200,y0-18),(1700,y0+14),(x1-20,y0-22)]);tel([(x0+20,y1+22),(650,y1-14),(1150,y1+18),(1650,y1-12),(x1-30,y1+20)],1);tel([(x0-16,y0-40),(x0+20,1330),(x0-18,1650),(x0+10,y1+40)],2);tel([(x1+16,y0-40),(x1-20,1340),(x1+16,1660),(x1-14,y1+40)],3)
    sh=cv2.resize(gf(cv2.resize(np.roll(np.roll(T,16,0),8,1),(1200,1500)),3.5),(W,H));im*=(1-.75*sh)[...,None]
    tr=render3(Th,T,{'Base Color':(.42,.40,.38,1),'Metallic':1,'Roughness':.34},'studio_small_03',rot=40,guc=1.2,spp=24,st=2);im=over(im,film(tr),T);save(im,'plaka')
if __name__=='__main__':globals()[sys.argv[1]]()
