from o1 import *
from o2 import kucult,yc
from j import arc
def oval():   # fırçalanmış metal, elipse dolan harf
    cx,cy,a,b=1200,1480,1010,640;g=text('ZAEESTUDIO','anton',900,.035);gh,gw=g.shape;x0,x1=cx-880,cx+880
    c=np.clip(1-(np.abs(X-cx)/(a-8))**2.7,0,1)**(1/2.7)*(b-84);m=cv2.remap(g,((X-x0)/(x1-x0)*gw).astype('f4'),(((Y-cy)/(2*c+1e-3)+.5)*gh).astype('f4'),cv2.INTER_AREA,borderValue=0).astype('f4')/255;m=dik(m,2)
    q=((np.abs(X-cx)/a)**2.7+(np.abs(Y-cy)/b)**2.7+1e-9)**(1/2.7);gy_,gx_=np.gradient(q);e=(q-1)/(np.hypot(gx_,gy_)+1e-6);rg=aa(26-np.abs(e+30));M=np.maximum(m,rg)
    u=X*.35+Y*.94;fr=cv2.warpAffine(np.random.default_rng(2).normal(0,1,(H,W)).astype('f4'),np.eye(2,3,dtype='f4'),(W,H));k=np.zeros((61,61),'f4');cv2.line(k,(10,50),(50,10),1,1);fr=cv2.filter2D(fr,-1,k/k.sum());fr/=fr.std()
    h=bev(M,13,.6)+fr*.055+6*np.sin((X-cx)/330)
    r=render3(h,M,{'Base Color':(.60,.61,.63,1),'Metallic':1,'Roughness':.24},'studio_small_03',rot=20,guc=.55,spp=32,st=2)
    ix=np.clip(((X-x0)/(x1-x0)*10).astype(int),0,9);of=np.random.default_rng(8).uniform(-160,160,10).astype('f4')[ix];w_=(X*.55+Y*.84)+of*m;bn=np.exp(-((w_-1500)/85)**2)*.75+np.exp(-((w_-1930)/210)**2)*.62+np.exp(-((w_-2270)/60)**2)*.5+np.exp(-((w_-1180)/170)**2)*.45
    duz=1-np.clip(1-np.clip(sdf(M)/15,0,1),0,1)**2;mt=np.clip(.31+.66*bn+.045*fr*(1+bn),0,1)[...,None]*np.array([.97,.985,1.],'f4');e_=film(r);e_=np.clip(e_*1.0,0,1);col=e_*(1-duz[...,None])+mt*duz[...,None]
    im=zemin('#040404');im=over(im,col,M)
    for x,y,s,w in((560,1010,190,1),(1700,880,220,1),(1990,1690,170,.9),(870,1960,170,.9),(330,1700,120,.7)):im=pul(im,x,y,s,w)
    save(im,'oval')
def yildizlar(L):
    m=np.zeros((H,W),'f4');h=m.copy()
    for x,y,r,a in L:
        c,s=np.cos(a),np.sin(a);u=((X-x)*c+(Y-y)*s)/r;v=(-(X-x)*s+(Y-y)*c)/r;f=np.sqrt(np.abs(u)+1e-6)+np.sqrt(np.abs(v)+1e-6);q=aa((1-gf(f*f,0))*r*.5,2);q=dik(q,r*.045);m=np.maximum(m*(1-grow(q,5)),q)
    return m
def finest():  # çatlak beyaz yazı + krom yıldızlar
    a=put(text('ZAEE','anton',900,.01),1200,1200,1500,640);b=put(text('FINEST','anton',900,.0),1200,1890,1640,640);t=np.maximum(a,b);o,l=crackp(11,.62);n=noise(6,4,2)+.8*noise(50,8,2);t=t*o*aa((2.15-n)*2)
    im=over(zemin('#040404'),np.clip(full('#F4F4F1')*np.clip(l,.8,1.1)[...,None],0,1),t)
    L=[(480,840,250,.1),(1010,800,170,-.2),(1960,850,230,.2),(330,1560,190,-.1),(2070,1570,250,.1),(620,2230,230,.15),(1290,2290,180,-.1),(1850,2260,210,-.2),(1580,1130,120,0)]
    z=put(text('Z','manufacturing-consent',900),1205,1545,350,440);y=yildizlar(L);m=np.maximum(y,dik(grow(z,8),5));h=inflate(m)*2.0
    c=render3(gf(h,2),m,KR,'studio_small_08',rot=0,guc=1.3,spp=32);s=cv2.resize(gf(cv2.resize(np.roll(m,14,0),(600,750),interpolation=cv2.INTER_AREA),5),(W,H));im*=(1-.8*s)[...,None];im=im*(1-grow(m,9))[...,None];im=over(im,film(c),m);im=isik(im,.2,.85)
    for x,y,s in((480,760,150),(1960,780,150),(2070,1490,140)):im=pul(im,x,y,s,.9)
    save(im,'finest')
def duygu():   # koyu krom, pembe ince kontur
    f=lambda x,y:(x,y+130*np.cos((x-1200)/950*np.pi/2)*(y<1500)*((1500-y)/400).clip(0,1))
    B=[(330,1080,520,760),(800,1130,480,620),(1240,1130,430,620),(1640,1060,470,800)]
    ms=kelime('ZAEe','dis',B,f,sk=.06,yum=13);ms=[grow(q,6) for q in ms];m=ust(ms,8);h=np.max([inflate(q)*1.5 for q in ms],0)
    c=render3(gf(h,3),m,{'Base Color':(.42,.47,.53,1),'Metallic':1,'Roughness':.09},'studio_small_08',rot=180,guc=1.35,spp=32)
    d=sdf(np.max(ms,0));d=gf(d,8);from scipy.ndimage import binary_fill_holes as bf;dl=bf(d>-44);d=np.where(dl&(d<-44+30)&~(edt(dl)<34),0,d);im=zemin('#050506');im=over(im,full('#F0579B'),aa(3.2-np.abs(d+44)));im=over(im,full('#000000'),grow(np.max(ms,0),16));im=over(im,film(c),m);save(isik(im,.15,.85),'duygu')
def keskin():  # elmas kesim gotik, kırmızı
    B=[(260,1000,520,840),(760,1000,540,840),(1270,1000,430,840),(1700,1000,440,840)]
    ms=kelime('ZAEE','gotik',B);m=ust(ms,6);M=np.max(ms,0);k=grow(M,30);h=np.max([sert(q,.85) for q in ms],0);hk=sert(k,.8)
    c1=render3(gf(np.minimum(hk,18),2.5),k,KR,'studio_small_03',rot=150,guc=1.8,spp=32);c2=render3(gf(h,3.2),m,{'Base Color':(.60,.003,.006,1),'Metallic':1,'Roughness':.12,'Coat Weight':1,'Coat Roughness':.02},'studio_small_08',rot=0,guc=2.,spp=32)
    im=over(zemin(),film(c1),k);im=im*(1-(grow(m,5)*(1-m)*.8)[...,None]);im=isik(over(im,film(c2),m),.3,.8)
    for x,y,s in((330,960,190),(1040,900,170),(2080,960,220),(1480,1440,110),(520,1810,120)):im=pul(im,x,y,s)
    save(im,'keskin')
def boya():    # kabarık krom graffiti, kırmızı oval, açık zemin
    im=full('#EFEFED')*np.ones((H,W,3),'f4')*(1+.012*noise(3,4))[...,None];cx,cy=1200,1500
    q=np.sqrt(((X-cx)/1090)**2+((Y-cy)/690)**2);e=-(q-1)*np.hypot(X-cx,Y-cy)/(q+1e-6);rk=(aa(e)-aa(e-34));ic=aa(e-34)
    B=[(610,1480,620,-10),(1010,1530,600,5),(1400,1480,520,-4),(1790,1500,570,9)];ms=[]
    for c_,(x,y,w,r) in zip('ZAEE',B):ms.append(dik(grow(put(text(c_,'bagel-fat-one',900),x,y,w*.86,820,r),2),12))
    M=np.max(ms,0);dis=grow(M,60);k=dik(grow(M,40),8);m=ust(ms,11)
    kc=render3(np.maximum(bev(rk,17,.6),0),rk,KR,'studio_small_03',rot=150,guc=1.2,spp=24,st=3);t=np.clip((Y-900)/1200,0,1)[...,None]
    im=over(im,full('#16181C'),grow(aa(e),13));im=over(im,(hx('#D8252B')*(1-t)+hx('#8E0F16')*t),ic);im=over(im,film(kc),rk);im=over(im,full('#0D0F12'),dis)
    h=np.max([inflate(q_)*1.15 for q_ in ms],0);k2=render3(bev(k,26,.6),k,KR,'studio_small_08',rot=0,guc=1.,spp=24);c=render3(gf(h,3),m,{'Base Color':(.72,.76,.82,1),'Metallic':1,'Roughness':.06},'studio_small_08',rot=180,guc=1.5,spp=32)
    im=over(im,film(k2),k);im=over(im,full('#101318'),grow(M,18));im=over(im,film(c),m)
    for x,y,s in((430,1180,170),(1960,1150,190),(1250,1870,120)):im=pul(im,x,y,s)
    save(im,'boya')
if __name__=='__main__':globals()[sys.argv[1]]()
