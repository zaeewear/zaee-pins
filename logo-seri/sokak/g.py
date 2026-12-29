# Sokak serisi, dördüncü parti
import sys
from s import *
from d import bloom,star
from e import I3,soft,yuv,krom,kenar
from f import poly
# 59 ZAEENOIR: siyah üstüne siyah, yalnız kenar ışığı
def noir():
    m=put(text('ZAEE','limelight',900,.0),1200,1330,1960,820);m=put(text('NOIR','limelight',900,.30),1200,1985,1900,330,0,m);m=yuv(m,3);d=sdf(m);h=gf(np.clip(gf(d,2),0,26)*1.1+inflate(m)*.18,4);n=normal(h,1.);r=np.random.default_rng(3);fl=gf(r.random((H,W)).astype('f4'),.8);fl=(fl-fl.mean())/fl.std()
    L=np.clip(n@np.array([-.62,-.72,.12]),0,1)**1.5;R=np.clip(n@np.array([.75,.60,.05]),0,1)**2.2;C=hx('#0A0A0B')*(1+.35*fl)[...,None]+hx('#E9ECF2')*(L*1.15*(1+.10*fl))[...,None]+hx('#7C879C')*(R*.55)[...,None]
    im=black(281,'#0A0A0B',.10);im=im+hx('#8A93A6')*(np.exp(-(((X-900)/900)**2+((Y-1100)/700)**2))*.10)[...,None];sh=soft(np.roll(m,(40,34),(0,1)),24);im=im*(1-.8*sh)[...,None];return bloom(over(im,C,aa(d)),.16,.8)
# 60 ZAEEVISION: çizgilerin kaymasıyla okunan göz yanılması
def vision():
    m=put(text('ZAEE','anton',900,.03),1200,1150,1700,850);m=put(text('VISION','anton',900,.05),1200,1905,1700,480,0,m);m=yuv(m,3);u,v=(X-1200)/1010,(Y-1500)/1010;q=np.hypot(u,v);k=np.where(q<1,np.arcsin(np.clip(q,0,.999))/np.maximum(q,1e-4),1)*.72;xs=u*k;ys=v*k
    z=np.sqrt(np.clip(1-q*q,0,1));P=44.;ph=(xs*.55+ys)*1010/P+.35*np.sin(xs*4.5);ph2=(-xs*.55+ys)*1010/P-.35*np.sin(xs*4.5)
    A=lambda p:aa((np.abs((p%1)-.5)-.25)*P*1.0,1.6);a=A(ph)*(1-m)+A(ph2)*m;disk=aa((1-q)*1010);cr=hx('#F2EBDD');mv=I3(xs-ys*.5,[-.9,-.2,.4,1.],['#FF4B2B','#FF2E7E','#8A3BFF','#2F6BFF'])
    im=black(291,'#0A0A0B',.12);C=over(np.ones((H,W,3),'f4')*hx('#0B0B0D'),cr*np.ones((H,W,1),'f4'),a*(1-m));C=over(C,mv,a*m);C=C*(.40+.60*z**.6)[...,None];return over(im,C,disk)
# 61 ZAEEDREAM: sabun köpüğü harfler
def dream():
    m=put(text('ZAEE','bagel-fat-one',900,.015),1200,1220,1980,820);m=put(text('DREAM','bagel-fat-one',900,.015),1200,1900,1700,500,0,m);m=yuv(grow(m,2),7);d=sdf(m);h=gf(inflate(m)*1.35,4);n=normal(h,1.);nz=n[...,2];fr=np.clip(1-nz,0,1);t=fr*1.5+.22*noise(210,3,3)+Y/1500+.12*noise(60,4,2)*fr
    F=np.stack([.5+.5*np.cos(2*np.pi*(t+p)) for p in(0,.30,.62)],-1);F=.35*F+.65*F**2;im=black(301,'#0A0912',.10);im=im+hx('#6A5CFF')*(soft(m,170)*.16)[...,None]
    al=np.clip(.10+1.0*fr**.85,0,1);C=F*(.25+1.0*fr**.7)[...,None]+hx('#CFE6FF')*(fr**3*.6)[...,None];r=2*n[...,2:3]*n;rx,ry=r[...,0],-r[...,1];bx=lambda u,a,b,s=.03:sm(u,a-s,a+s)*(1-sm(u,b-s,b+s));w=.03*noise(140,6,2);H1=bx(rx+w,-.70,-.22)*bx(ry+w,.40,.84);H2=bx(rx+w,.35,.60)*bx(ry+w,-.80,-.52)*.45
    im=over(im,C,aa(d)*al);im=im+(aa(d)*(H1*.80+H2))[...,None];im=im+F*(np.exp(-((d-5)/4.)**2)*.7)[...,None];rr=np.random.default_rng(11)
    for x,y,R in((230,700,62),(330,640,30),(2130,770,84),(2030,660,36),(380,2260,92),(560,2330,40),(2010,2280,66),(2160,2170,30),(1260,2330,34)):
        D=np.hypot(X-x,Y-y)/R;f=np.clip(D,0,1)**3;T=f*1.2+(Y-y)/R*.25+x/500;B=np.stack([.5+.5*np.cos(2*np.pi*(T+p)) for p in(0,.30,.62)],-1);im=over(im,B*.9+.1,aa((1-D)*R)*f*.8);im=im+(np.exp(-(((X-x+R*.42)/(R*.16))**2+((Y-y+R*.45)/(R*.11))**2))*.9)[...,None]
    return bloom(im,.20,.85,hx('#E6DCFF'))
# 62 ZAEEMOTION: yana akan ışık izi
def motion():
    m=put(text('ZAEE','rubik-mono-one',900,-.03),1290,1330,1720,600);m=put(text('MOTION','rubik-mono-one',900,.02),1290,1830,1720,230,0,m);f=warp(m,X+(Y-1500)*.20,Y)
    ks=6;q=cv2.resize(f,(W//ks,H//ks),interpolation=cv2.INTER_AREA);t=np.zeros_like(q);acc=np.zeros(q.shape[0],'f4')
    for x in range(q.shape[1]-1,-1,-1):acc=np.maximum(acc*.9925,q[:,x]);t[:,x]=acc
    t=cv2.resize(t,(W,H),interpolation=cv2.INTER_LINEAR);t=t*(.62+.38*np.clip(.5+.5*cv2.resize(np.random.default_rng(5).normal(0,1,(H//7,1)).astype('f4'),(W,H),interpolation=cv2.INTER_LINEAR),0,1.4));t*=sm(X,40,520)
    c=I3(t,[0,.25,.5,.75,1.],['#0A0A0B','#2B0B5E','#B3127A','#FF5A1F','#FFD27A']);im=black(311,'#0A0A0B',.10);im=over(im,c,np.clip(t*1.5,0,1)*(1-f));im=im*(1-.75*soft(np.roll(f,-16,1),13)*(1-f))[...,None]
    return bloom(over(im,np.ones((H,W,1),'f4')*hx('#FBF4E6'),f),.16,.85,hx('#FFD0A0'))
# 63 ZAEEPARADISE: gün batımı dolgulu kalın el yazısı, uzun gölge
def paradise():
    m=put(text('Zaee','shrikhand',900,0),1200,1250,1720,None,-6);b=put(text('PARADISE','bowlby-one',900,.05),1200,1815,1640,235,-6);m=grow(m,3);a=np.maximum(m,b);im=black(321,'#0B0A10',.10)
    k=np.zeros_like(a)
    for i in range(1,111):k=np.maximum(k,np.roll(a,(i,i),(0,1)))
    o=grow(a,20);ks=grow(np.maximum(k,a),20);im=over(im,np.ones((H,W,1),'f4')*hx('#160B2E'),ks);sh=I3((Y-800)/1500,[0,.5,1.],['#FF2E7E','#8A1FB8','#2B1E9C']);im=over(im,sh,np.maximum(k,a));im=over(im,np.ones((H,W,1),'f4')*hx('#160B2E'),aa(sdf(a)+13))
    yy=Y+(X-1200)*.105;t=(yy-830)/860;C=I3(t,[0,.35,.62,.85,1.],['#FFE27A','#FF9A3C','#FF4E64','#C22BA0','#5B2BD0']);sun=np.hypot(X-1290,yy-1290);C=over(C,np.ones((H,W,1),'f4')*hx('#FFF3C4'),aa(330-sun)*np.where((yy-1290)<20,1,(((yy-1290)%52)>(8+(yy-1290)*.10)).astype('f4')))
    P=22.;u,v=(X+yy)/1.414/P,(X-yy)/1.414/P;dt=np.hypot((u%1)-.5,(v%1)-.5)*P;C=over(C,np.ones((H,W,1),'f4')*hx('#3A168F'),aa(np.clip((t-.62)*24,0,12)-dt)*.8)
    d=sdf(m);im=over(im,C,m);im=over(im,np.ones((H,W,1),'f4')*hx('#FFF6DC'),aa(8-np.abs(d-9))*np.clip(normal(gf(d.clip(-4,30),2),1.)@np.array([-.6,-.75,0]),0,1)**.4*(d>0));im=over(im,np.ones((H,W,1),'f4')*hx('#FFF0CF'),b);return im
if __name__=='__main__':
    for k in sys.argv[1:]:save(globals()[k](),k)
