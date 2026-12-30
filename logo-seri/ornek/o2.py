from hf import *
from j import arc,yildiz
from l import yr
def yc(cx,cy,w,h,r):return yr(cx-w/2,cy-h/2,cx+w/2,cy+h/2,r)
def full(c):return np.ones((H,W,1),'f4')*hx(c)
def zemin(c='#060607',seed=3):return black(seed,c,.12)
def kucult(im,k,dx=0,dy=0):
    A=np.array([[k,0,1200*(1-k)+dx],[0,k,1500*(1-k)+dy]],'f4');return cv2.warpAffine(im.astype('f4'),A,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0) if im.ndim<3 else tuple(float(v) for v in hx('#060607')))
def alev():   # beyaz sivri yazı, sarı-turuncu kalınlık
    f=lambda x,y:(x,y-90*np.sin((x-250)/1900*np.pi)+70*((x-1200)/950)**2)
    B=[(420,1300,440,330),(840,1330,400,300),(1210,1330,340,300),(1530,1290,400,340)]
    ms=kelime('ZAEE','dis',B,f,sk=.28,yum=2)
    sw=ciz(yol("M 640 1330 Q 420 1390 60 1400 Q 280 1440 470 1420 Q 300 1500 40 1560 Q 330 1550 560 1490 Q 470 1560 330 1640 Q 560 1590 700 1500 Z M 1840 1270 Q 2060 1360 2360 1370 Q 2150 1410 1930 1390 Q 2110 1480 2370 1520 Q 2080 1540 1820 1470 Z"))
    hm=ust(ms,9);m=ust([sw]+ms,9);u=np.max(ms+[sw],0);e=np.zeros((H,W),'f4')
    for i in range(1,75,2):e=np.maximum(e,np.roll(np.roll(hm,int(i*1.0),0),int(-i*.42),1));e=np.maximum(e,np.roll(np.roll(sw,int(i*.28),0),int(-i*.1),1))
    e=dik(e,1.5);t=np.clip((Y-1290)/520+.10*noise(120,4,2),0,1)[...,None];c=hx('#FFC21A')*(1-t)+hx('#E8430C')*t
    im=zemin();im=over(im,full('#000000'),grow(np.maximum(e,u),12));im=over(im,c,e);d=np.clip(-(np.roll(m,14,0)-m),0,1);im=over(im,full('#000000'),grow(m,6));im=over(im,full('#F6F5F1'),m);save(kucult(im,.92,0,60),'alev')
def sessiz():  # yanık sarı dev Z üstünde siyah yazı
    z=ciz(yol("M 820 1010 Q 900 760 1130 700 Q 1090 800 1190 850 Q 1500 830 1840 700 Q 1960 650 2010 560 Q 2060 800 1890 1010 Q 1600 1370 1230 1800 Q 1580 1720 1900 1750 Q 2080 1760 2260 1650 Q 2100 1900 1960 2060 Q 1900 2160 1810 2330 Q 1830 2120 1740 2030 Q 1350 1950 860 2120 Q 700 2170 560 2270 Q 640 2080 860 1870 Q 1250 1480 1500 1080 Q 1250 1070 1080 1080 Q 900 1090 820 1010 Z"))
    B=[(170,1300,370,360),(530,1320,350,340),(860,1320,310,340),(1150,1300,340,370)]
    ms=kelime('ZAEE','dis',B,yum=2);t=ust(ms,0);n=noise(5,3,2)*.55+noise(22,5,2)*.6;z=kucult(grow(z,26),.84,20);d=sdf(z);ty=text('SOCIETY','cinzel',300,.12);t2=put(ty,850,1800,860,146)
    T=kucult(np.maximum(t,t2),.84,-90);dt=sdf(T);ds=sdf(T>.5)
    zz=aa(d+n*9-2,2);pat=worn(8,-.45,1.,5);tex=1+.10*noise(3,9)+.10*noise(3,10,1,9)
    KK=1;im=zemin('#070A09');hal=aa(d+26+n*15,3)*(1-zz);im=over(im,full('#E23A3C'),hal*.92);im=over(im,np.clip(full('#F2B44E')*tex[...,None]*(1+.1*noise(200,2,2)[...,None]),0,1),zz*(.25+.75*pat)) 
    kz=aa(dt+38+n*17,3);im=over(im,np.clip(full('#EE4A4B')*tex[...,None],0,1),kz*(.3+.7*worn(21,-.35,1.,6)));im=over(im,full('#070908'),T*aa(dt+n*1.2+1));save(im,'sessiz')
def kart():   # beyaz kart, siyah pencere, gotik Z
    im=zemin('#0C0C0D');im=im*(1+.45*gf(noise(330,6,3),3))[...,None];cx,cy=1200,1480
    o=yc(cx,cy,900,1290,86);o1=yc(cx,cy,872,1262,74);o2=yc(cx,cy,846,1236,62);w=o-o1+o2;win=yc(cx,cy+0,740,690,4);w=w*(1-win)
    w=w*(1-put(text('Zaee','unbounded',500,-.02),cx,1012,700,190));w=w*(1-put(text('WORLD','unbounded',500,-.02),cx,1960,716,150))
    g=put(text('Z','manufacturing-consent',900),cx,cy,560,600);w=np.maximum(w,g);w=w*(.93+.07*worn(4,-.2,1,4));save(over(im,full('#F7F6F3'),w),'kart')
def hiz():    # hızla çekilmiş yazı
    a=put(text('ZAEE','dela-gothic-one',700,-.03),1130,1500,1010,330);A=np.array([[1,-.20,300],[0,1,0]],'f4');m=cv2.warpAffine(a,A,(W,H));im=zemin('#040404')
    s=np.zeros((H,W),'f4');acc=np.zeros((H,W),'f4');v=m.copy()
    for x in range(1,W):acc[:,x]=np.maximum(m[:,x],acc[:,x-1]*.9962)
    acc=gf(acc,(1.2,10));ln=1+.33*gf(np.repeat(np.random.default_rng(3).normal(0,1,(H,1)),1,1),(7,0))*3;tr=np.clip((acc*ln-.10)/.9,0,1)**1.25*.75*np.clip((X-900)/500,0,1)
    im=over(im,full('#F4F4F2'),np.maximum(tr,0)*(1-m));im=over(im,full('#FFFFFF'),gf(m,1.6));t=put(text('SPORT','michroma',200,.55),1120,1790,560);save(over(im,full('#CFCFCD'),t),'hiz')
def damga():  # aşınmış yuvarlak mühür
    cx,cy=1200,1480;r=np.hypot(X-cx,Y-cy);m=np.zeros((H,W),'f4');th=np.arctan2(Y-cy,X-cx)
    m=np.maximum(m,arc('BUILT IN SILENCE','graduate',cx,cy,800,190,2.35,.10));m=np.maximum(m,arc('WORN OUT LOUD','graduate',cx,cy,800,190,2.0,.10,True))
    for a in(0,np.pi):m=np.maximum(m,yildiz(cx+np.cos(a)*845,cy+np.sin(a)*845,70))
    d=aa(640-r,2);k=np.zeros((H,W),'f4')
    for a in range(4):
        t=np.abs((th-a*np.pi/2+np.pi)%(2*np.pi)-np.pi);u=r*np.cos(t);v=r*np.sin(t);k=np.maximum(k,(t<np.pi/4)*aa(70+ (np.clip(u,0,None)/600)**1.7*265-v,2)*aa(596-r,2))
    m=np.maximum(m,aa(9-np.abs(r-655),2));m=np.maximum(m,k)
    bar=yc(cx,cy,1450,300,10);m=m*(1-grow(bar,26));z=put(text('ZAEE','graduate',700,.12),cx,cy,1300,250);z=np.maximum(z,grow(z,7));m=np.maximum(m,z)
    for y0 in(-160,160):m=np.maximum(m,aa(9-np.abs(Y-cy-y0),2)*aa(640-np.abs(X-cx),2))
    for sy,s in((-370,'Z'),(385,'E')):
        g=grow(put(text(s,'graduate',500),cx,cy+sy,150),6);m=m*(1-grow(g,2))
    w=worn(31,.35,1.,6)*np.clip(worn(37,.15,1,22)+.15,0,1);save(over(zemin(),full('#DEDCD6'),m*w),'damga')
def kemer():  # sarı kemerli dev harf
    im=zemin('#070707');cx=1200;m=np.zeros((H,W),'f4')
    def band(s,f,ft,fb,x0=230,x1=2170):
        g=text(s,f,900,.03);gh,gw=g.shape;t=ft(X);b=fb(X);return cv2.remap(g,((X-x0)/(x1-x0)*gw).astype('f4'),((Y-t)/(b-t)*gh).astype('f4'),cv2.INTER_AREA,borderValue=0).astype('f4')/255*(X>x0)*(X<x1)
    q=lambda x:((x-1200)/970)**2
    a=band('ZAEE','anton',lambda x:760+330*q(x),lambda x:1560-0*q(x)-30*(1-q(x))+0*x);b=band('STAY LOUD','anton',lambda x:1640-30*(1-q(x)),lambda x:2230-330*q(x))
    m=np.maximum(a,b);o=aa(np.minimum(Y-(640+345*q(X)),2350-345*q(X)-Y)/1.0)*aa(1090-np.abs(X-cx));i=grow(o,-22);i2=grow(o,-44);l=o-i
    t=np.clip((Y-700)/1600,0,1)[...,None];c=hx('#FFD21E')*(1-t)+hx('#E58A06')*t;c=c*(1+.05*noise(3,4)[...,None]);save(over(im,np.clip(c,0,1),np.maximum(l,m*i2)*(.35+.65*worn(12,-.35,1.5,6))),'kemer')
def serif():  # ince zarif iki satır, kuyruklu
    a=put(text('Zaee','kings',700),800,1350,960);b=put(text('Atelier','kings',700),1370,1690,1130);m=np.maximum(a,b)
    def kuy(P,w):return blade(spline(P),w,None,lambda t:np.interp(t,[0,.12,.45,.8,1],[.25,.45,1,.5,0]))
    m=np.maximum(m,kuy([(1262,1440),(1400,1492),(1640,1470),(1850,1370),(1960,1230)],38));m=np.maximum(m,kuy([(850,1782),(720,1822),(540,1822),(380,1750),(300,1610)],38))
    for x in(1430,1560,1690):m=np.maximum(m,yildiz(x,1270,54))
    save(over(zemin('#050505'),full('#F5F3EE'),m),'serif')
if __name__=='__main__':globals()[sys.argv[1]]()
