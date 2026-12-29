# Sokak serisi, altıncı parti: belli bir tekniğe dayanan işler
import sys
from s import *
from d import bloom
from e import I3,soft,yuv
def full(c):return np.ones((H,W,1),'f4')*hx(c)
def two(a,b,f,ya,ha,yb,hb,w=1960,ta=0,tb=.05,g=None):
    m=put(text(a,f,900,ta),1200,ya,w,ha);return put(text(b,g or f,900,tb),1200,yb,w,hb,0,m)
# 67 ZAEEFLOW: taraklı ebru
def flow():
    m=yuv(two('ZAEE','FLOW','gasoek-one',1260,760,1935,420,1900,.02,.04),4);d=sdf(m);wx=noise(420,71,2)*46;wy=noise(420,72,2)*70+noise(130,73,2)*10
    x=X+wx;y=Y+wy;P=92.;u=x/P;f=u-np.floor(u);alt=np.where(np.floor(u)%2<1,1.,-1.);disp=alt*(1-np.abs(2*f-1)**.75)*120;t=(y+disp+noise(46,74,2)*3.5)/27.
    k=np.floor(t).astype(int);r=np.random.default_rng(75);pal=np.array([hx(c) for c in('#F3E9D6','#0E2A5A','#D8432B','#F3E9D6','#1B7F8C','#E9A93A','#0E2A5A','#F3E9D6','#C22E4B','#7FC3BE')]);C=pal[k%10];e=np.minimum(t-k,1-(t-k))*27;gy,gx=np.gradient(t);e=np.minimum(t-k,1-(t-k))/np.maximum(np.hypot(gx,gy),1e-3)
    C=over(C,full('#0B1020'),np.clip(1.7-e,0,1)*.75);C=C*(1+.05*noise(3,76)+.05*noise(60,77,2))[...,None];sh=np.clip(d/16,0,1);C=C*(.72+.28*sh)[...,None]
    im=black(361,'#0A0B0E',.10);return over(over(im,full('#F3E9D6'),aa(d+13)),C,aa(d))if 0 else over(im,C,aa(d))
# 68 ZAEERITUAL: vitray
def ritual():
    m=yuv(two('ZAEE','RITUAL','germania-one',1270,800,1960,400,1900,.03,.05),2);d=sdf(m);a,i=vor(128,82,.12);b,j=vor(128,83,.1);r=np.random.default_rng(84);pal=np.array([hx(c) for c in('#C4122F','#1B3FB8','#E8A21C','#0F8A5F','#7A1FA2','#E4572E','#1593C9')]);id=r.integers(0,7,i.max()+1);cy=(Y-900)/1300
    C=pal[id[i]]*(.75+.5*r.random(i.max()+1))[i][...,None];g=noise(26,85,3)*.5+noise(7,86,2)*.35;gy,gx=np.gradient(gf(g,1.5));L=.55*np.exp(-(((X-1150)/1050)**2+((Y-1380)/760)**2))+.52;C=C*(L*(1+.16*g+(-gx-gy)*2.2))[...,None];C=C
    ld=np.minimum(a-7,d-17);le=aa(-ld)*aa(d+3);hgt=np.clip(9-np.abs(np.minimum(a,np.abs(d-7)*1.)),0,9);n=normal(gf(hgt,1.5),1.);lc=hx('#23252B')*(1+.12*noise(4,87))[...,None]+(spec(n,(-.5,-.7,.5),12)*.55)[...,None]*hx('#C9D2E0');im=black(371,'#08080B',.10);cg=np.stack([soft(np.where(m>.5,C[...,q],0),70) for q in range(3)],-1);im=im+cg*.28;im=over(im,C,aa(d));return bloom(over(im,lc,le),.10,.9)
# 69 ZAEETERRITORY: yükselti haritası
def territory():
    m=two('ZAEE','TERRITORY','anton',1290,860,1960,280,1900,.03,.09);d=sdf(m);b=noise(520,91,3);h=b*2.6+6.5*sm(d,-26,30)+gf(np.clip(d,0,60),6)/60*2.4;h=gf(h,2.2);gy,gx=np.gradient(h);g=np.hypot(gx,gy)+1e-4;q=np.abs((h+.5)%1-.5)/g;kk=np.round(h);w=np.where(kk%5==0,2.6,1.5);ln=np.clip(w-q+.5,0,1)*np.clip(.055/g,0,1)**.0
    ins=sm(d,-24,4);col=I3(np.clip((h+4)/16,0,1),[0,.35,.6,.8,1.],['#24443C','#3C6B58','#FF6A2B','#FFB23F','#FFF1C9']);im=black(381,'#0B0D0C',.08);im=over(im,full('#1D0F08'),ins*.85);return bloom(over(im,col,ln*(.42+.58*ins)),.10,.8,hx('#FFB070'))
# 70 ZAEEHEAT: termal kamera
def heat():
    m=two('ZAEE','HEAT','climate-crisis',1250,640,1910,500,1960,0,.02) if 0 else two('ZAEE','HEAT','rammetto-one',1260,700,1920,440,1900,.01,.03);m=yuv(m,6);d=sdf(m);core=gf(np.clip(d,0,75),10)/75;t=.10+.05*noise(300,95,3)+.16*soft(m,120)+.12*soft(m,36)+sm(d,-10,14)*(.34+.42*core)+m*.06*noise(170,96,3)
    s=6;t=cv2.resize(cv2.resize(t.astype('f4'),(W//s,H//s),interpolation=cv2.INTER_AREA)+np.random.default_rng(9).normal(0,.007,(H//s,W//s)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC);q=t*15;t2=(np.floor(q)+sm(q-np.floor(q),.35,.65))/15;t=.35*t+.65*t2
    return I3(t,[.08,.20,.32,.45,.60,.74,.88,1.],['#07060F','#170B3B','#4A0F86','#B01A8C','#F0453A','#FF9A1F','#FFE65A','#FFFFF2'])
# 71 ZAEETAPE: bozulmuş kaset görüntüsü
def tape():
    m=two('ZAEE','TAPE','bowlby-one',1230,860,1960,480,1840,.03,.06);r=np.random.default_rng(97);rows=H//10;j=gf(r.normal(0,1,rows),1.2)*5;yy=np.arange(rows)*10
    for c,a,wd in((1170,120,20),(1590,-70,18),(2090,130,16)):j+=a*np.exp(-((yy-c)/wd)**2)*(1+.6*r.normal(0,1,rows))
    j=cv2.resize(j.astype('f4')[:,None],(1,H),interpolation=cv2.INTER_LINEAR)[:,0][:,None]+14*np.sin(Y/210.);g=lambda o,b:cv2.GaussianBlur(warp(m,X+j+o,Y+0.),(0,0),sigmaX=b,sigmaY=.8);A,B,C=g(-20,6),g(2,2.5),g(22,7);im=black(391,'#0A0A0D',.10);R=np.stack([A*.98+B*.10,B*.92,C*.95+B*.10],-1);T=np.zeros((H,W),'f4')
    for o in range(1,12):T=np.maximum(T,g(-26-o*16,8)*(.42*(1-o/12)))
    im=im+T[...,None]*hx('#D01345')*(1-B)[...,None];im=im*(1-np.maximum(np.maximum(A,B),C)[...,None])+R*(1+.07*cv2.resize(r.normal(0,1,(H//4,W//40)).astype('f4'),(W,H),interpolation=cv2.INTER_NEAREST))[...,None]
    n=cv2.resize((r.random((H//6,W//70))>.93).astype('f4'),(W,H),interpolation=cv2.INTER_NEAREST);bd=sum(np.exp(-((Y-c)/w)**2) for c,w in((1170,22),(1590,20),(2090,18)));im=im+(n*bd*.8)[...,None];im=im*(.80+.20*np.cos(Y*2*np.pi/10))[...,None];return bloom(im,.18,.75)
if __name__=='__main__':
    for k in sys.argv[1:]:save(globals()[k](),k)
