# 11 ZAEE GRAVÜR: banknot kazıma tekniği; harf kendi çizimimiz, gölge yalnız çizgi kalınlığıyla. GEN=4000 YUK=6000 gravur.py cikti.jpg
from lib import *
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
from shapely.affinity import translate
K=N/2000
def letter(ch):
    """0-100 yükseklik, y aşağı; kalın gövde, ince bağ, kavisli tırnak"""
    P=Polygon;br=lambda g,r:g.buffer(r,32).buffer(-r,32)
    if ch=='Z':
        g=[P([(3,100),(60,0),(97,0),(40,100)]),box(6,0,97,5.5),box(3,94.5,100,100),P([(6,0),(13,0),(10,33),(5,33)]),P([(6,0),(36,0),(11,20)]),P([(100,100),(93,100),(96,64),(101,64)]),P([(100,100),(68,100),(95,79)])]
        return br(unary_union(g),6)
    if ch=='A':
        o=P([(45,-3),(63,-3),(101,100),(66,100)]);h=P([(45,-3),(52,-3),(19,100),(12,100)]);b=box(27,65,80,70.5)
        return br(unary_union([o,h,b,box(-1,94.5,33,100),box(57,94.5,110,100)]),4)
    g=[box(11,0,43,100),box(0,0,90,5.5),box(0,94.5,94,100),P([(90,0),(83,0),(86,30),(91,30)]),P([(90,0),(60,0),(85,18)]),P([(94,100),(87,100),(90,65),(95,65)]),P([(94,100),(62,100),(89,81)]),box(38,46.5,66,52),P([(64,49.2),(68,34),(72,34),(72,64.5),(68,64.5)])]
    return br(unary_union(g),5)
def word():
    x=0;o=[]
    for c,gap in zip('ZAEE',(0,3,5,9)):
        g=letter(c);b=g.bounds;x+=gap;g=translate(g,x-b[0]);x+=b[2]-b[0];o.append(g)
    return o,x
def raster(gs,W,x0,x1,top,bot):
    m=np.zeros((M,N),'u1')
    for g in gs:
        R=[]
        for q in getattr(g,'geoms',[g]):
            for r in [q.exterior]+list(q.interiors):
                n=int(r.length/.25);p=np.array([r.interpolate(i/n,True).coords[0] for i in range(n)]);u=p[:,0]/W;t,b=top(u),bot(u);R.append(np.round(np.c_[x0+u*(x1-x0),t+(b-t)*p[:,1]/100]*K*16).astype(np.int32))
        q=np.zeros_like(m);cv2.fillPoly(q,R,255,cv2.LINE_AA,4);m=np.maximum(m,q)
    return m/255.
def curve(I,p,w):cv2.polylines(I,[np.round(p*K*16).astype(np.int32)],True,255,max(1,int(round(w*K))),cv2.LINE_AA,4)
def ring(I,r0,r1,n,J,w,cx,cy,ex,ey,mod=lambda t:1.,ph=0,tw=0,sc=0,ns=0):
    t=np.linspace(0,2*np.pi,9000,endpoint=False);rm,am=(r0+r1)/2,(r1-r0)/2;S=sc*np.cos(ns*t)
    for j in range(J):
        q=2*np.pi*j/J;r=rm+am*mod(t)*np.cos(n*t+q+ph)*(1 if not tw else np.cos(tw*t+q))+S;curve(I,np.c_[cx+r*ex*np.cos(t),cy+r*ey*np.sin(t)],w)
def main(out):
    cx,cy=1000,1500;gs,W=word();u0=lambda u:np.cos((u-.5)*np.pi*.92)
    top=lambda u:cy-300-130*u0(u);bot=lambda u:cy+300+130*u0(u);L=raster(gs,W,118,1908,top,bot);d=sdf(L)/K
    # derinlik
    D=np.zeros_like(L);dx,dy=-34,58
    for k in range(1,63):D=np.maximum(D,np.roll(L,(int(dy*k/62*K),int(dx*k/62*K)),(0,1)))
    dD=sdf(np.maximum(D,L))/K
    # zemin rozeti
    R=np.zeros((M,N),'u1');ex,ey=1.,1.42
    lob=lambda n,a:(lambda t:1-a+a*np.cos(n*t))
    for r0,r1,n,J,w in((838,900,96,8,1.5),(690,828,36,28,1.35),(640,680,120,6,1.4),(470,630,22,36,1.3),(424,460,96,6,1.4),(200,414,12,44,1.25),(4,190,8,30,1.2)):ring(R,r0,r1,n,J,w,cx,cy,ex,ey,sc=24*(r0+r1)/1740,ns=20)
    R=R/255.;hole=aa((dD+20)*K);R*=1-hole
    # derinlik yüzü: dik sık çizgi, aşağı doğru koyulaşan
    per=7.2;s=np.abs(((X/K+Y/K*.0)/per)%1-.5)*2
    side=(1-aa((d+3.2)*K))*aa((dD)*K);wt=.50+.22*np.sin(X/K/1700*9);Hs=aa((wt-s)*per/2*K)*side
    # harf yüzü
    bev=15.;gy,gx=np.gradient(gf(d,2*K));nn=np.hypot(gx,gy)+1e-6;lit=(-gx*-.55-gy*-.83)/nn          # + : ışığa bakan pah
    face=aa((d-bev)*K);bv=aa((d-0)*K)*(1-aa((d-bev+2.2)*K))
    tone=np.clip(.50+.44*lit,.07,.96);sb=np.abs((d/5.6)%1-.5)*2;B=aa((tone-sb)*5.6/2*K)*bv
    out_=aa(d*K)*(1-aa((d-3.6)*K));inl=aa((d-bev)*K)*(1-aa((d-bev-3.4)*K))
    u=np.clip((X/K-118)/1790,0,1);v=(Y/K-top(u))/(bot(u)-top(u));pf=8.6
    ton=.72+.25*np.cos(np.clip(v,0,1)*np.pi*2.0)*np.where(v>.5,.75,1.);inner=np.clip((d-bev)/46,0,1);ton=ton*(.72+.28*inner)
    wv=(Y/K+7*np.sin(X/K/27)*np.sin(np.pi*np.clip(v,0,1)))/pf;sf=np.abs(wv%1-.5)*2;F=aa((ton-sf)*pf/2*K)*aa((d-bev-9)*K)
    Lk=np.clip(np.maximum.reduce([B,out_,inl,F]),0,1)
    edge=aa((dD+4.5)*K)*(1-aa((dD+.3)*K))
    Dk=np.maximum(Hs,edge*(1-aa(d*K)))
    # kumaş ve mürekkep
    im=cv2.resize(np.dstack([R,Lk,Dk]).astype('f4'),(2000,3000),interpolation=cv2.INTER_AREA);yy,xx=np.mgrid[:3000,:2000].astype('f4')
    r=rng(5);n1=gf(r.normal(0,1,(3000,2000)),1.1);n1/=n1.std();n2=cv2.resize(r.normal(0,1,(60,40)).astype('f4'),(2000,3000),interpolation=cv2.INTER_CUBIC)
    knit=np.sin(xx*2*np.pi/6)*np.sin(yy*2*np.pi/7+np.pi*(np.floor(xx/6)%2))
    base=hx('#250B16')*(1+.05*n1+.035*n2+.055*knit)[...,None]
    g=np.clip((yy-150+xx*.12)/2850,0,1)[...,None];iris=np.where(g<.5,hx('#FF7A45')*(1-g*2)+hx('#F0B95E')*g*2,hx('#F0B95E')*(2-g*2)+hx('#3FC0A8')*(g*2-1))
    wear=np.clip(1-.16*np.clip(n1-.6,0,2)-.05*knit,0,1)
    o=mix(base,iris*(1+.03*n1)[...,None],im[...,0]*wear*np.clip(.34+.62*np.hypot((xx-1000)/900,(yy-1500)/1280)**1.5,0,.95));o=mix(o,iris,im[...,2]*wear*.97);o=mix(o,hx('#FFF3DE')*(1+.02*n1)[...,None],im[...,1]*wear)
    Image.fromarray((np.clip(o,0,1)*255).astype('u1')).save(out,quality=95)
main(sys.argv[1])
