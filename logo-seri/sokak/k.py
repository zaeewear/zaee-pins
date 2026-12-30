# Sokak serisi, sekizinci parti: referans yönünün devamı (gotik kilit, yuvarlak çatlak arma, kanatlı mühür)
import sys,os
from s import *
from f import poly
from e import yuv
from j import full,arc,yildiz
# 76 ZAEEDYNASTY: iç içe geçen iki katlı gotik
def dynasty():
    m=np.zeros((H,W),'f4')
    for c,x,y,h,w,a in(('Z',450,1120,1000,600,-4),('A',985,1090,980,610,3),('E',1500,1110,980,545,-3),('E',1985,1125,1000,545,4)):m=put(text(c,'manufacturing-consent',900),x,y,w,h,a,m)
    n=np.zeros((H,W),'f4')
    for i,c in enumerate('DYNASTY'):n=put(text(c,'pirata-one',900),345+i*285,1900+[10,-14,12,-8,12,-14,10][i],268,560,[-3,3,-2,2,-3,3,-3][i],n)
    m=yuv(grow(m,6),5);n=yuv(grow(n,4),4);im=black(501,'#111110',.07);w=worn(502,.12,5.,6)*aa((2.-noise(3,507,1,3)-.25*noise(120,508,2))*2)
    im=over(im,full('#1FA873'),m*w*(1-grow(n,20)));return over(im,full('#F0E4CF'),n*np.roll(w[:,::-1],411,0))
# 77 ZAEEUNION: yuvarlak çatlak arma
def union():
    cx,cy=1200,1480;q=np.hypot(X-cx,Y-cy);D=lambda r:aa(r-q);tl,mu,cr,dk=hx('#0E5A5E'),hx('#E2A93B'),hx('#F1E6CD'),hx('#0B2224');C=np.zeros((H,W,3),'f4')
    def f(c,a):
        nonlocal C;C=over(C,c,a)
    bw,bh=1080,285;ban=poly(np.r_[bez([(cx-bw,cy-bh+60),(cx,cy-bh-70),(cx+bw,cy-bh+60)],80),bez([(cx+bw,cy+bh-60),(cx,cy+bh+70),(cx-bw,cy+bh-60)],80)]);al=np.maximum(D(960),grow(ban,14))
    f(mu,al);f(dk,D(930));f(cr,D(905));f(tl,D(885));f(cr,D(640));f(dk,D(622));ic=D(605);f(cr,ic);f(tl,ic*aa((np.abs(((X-cx)/172+.5)%1-.5)-.25)*172))
    f(cr,arc('CREATIVE','graduate',cx,cy,762,172,1.75,.10));f(cr,arc('UNION','graduate',cx,cy,762,172,1.15,.14,True))
    for s in(-1,1):
        for v in(-1,1):f(mu,yildiz(cx+s*762*np.sin(1.0),cy+v*762*np.cos(1.0),50,.45))
    f(dk,grow(ban,30));f(mu,ban);f(dk,grow(ban,-20));b=grow(ban,-38);f(mu,b*0)
    t=put(text('ZAEE','rubik-mono-one' if os.path.exists('../fontlar/rubik-mono-one.ttf') else 'krona-one',900,.02),cx,cy,1730,350);t=warp(t,X,cy+(Y-cy)/(1+.22*(1-((X-cx)/900)**2)).clip(.8,2));f(cr,t)
    k_,l=crackp(521,.40);w=worn(522,-.08,1.8,12);return over(black(523,'#0A0A0B',.10),C*l[...,None]*(1+.08*noise(140,524,3))[...,None]*.96,al*k_*w)
# 78 ZAEENOMAD: kanatlı tek renk mühür
def nomad():
    cx,cy=1200,1330;m=np.zeros((H,W),'f4')
    def tuy(p,w):
        nonlocal m
        b=blade(bez(p,90),w,None,lambda t:np.clip(t*9,0,1)*np.clip((1-t)*3.2,0,1)**.6);h=blade(bez(p,90),5,None,lambda t:(t>.12)*(t<.80)*1.);m=np.maximum(m*(1-grow(b,11)),b*(1-h))
    for k,(n,r0,r1,w,a0,a1) in enumerate(((9,300,1080,47,8,-46),(8,260,790,40,10,-52),(6,210,520,34,12,-58))):
        for i in range(n):
            u=i/(n-1);a=np.radians(a0+(a1-a0)*u);L_=(r1-(r1-r0)*0)*(1-.42*(1-u)**1.0);x0,y0=cx-190-20*u,cy+190-330*u;p=[(x0,y0),(x0-.5*L_*np.cos(a)-0,y0+.5*L_*np.sin(a)-70),(x0-L_*np.cos(a),y0+L_*np.sin(a))];tuy(p,w)
    m=np.maximum(m*(X<=cx),(m*(X<=cx))[:,::-1])
    q=np.hypot(X-cx,Y-cy);m=m*(1-aa(395-q));m=np.maximum(m,aa(375-q));m=m*(1-aa(347-q));m=np.maximum(m,aa(7-np.abs(q-322)));z=put(text('Z','manufacturing-consent',900),cx,cy,400,455);m=np.maximum(m,grow(z,4))
    y=cy+690;b=np.minimum(265-np.abs(Y-y),985-np.abs(X-cx)-.35*np.abs(Y-y));m=m*(1-aa(b+30));t=put(text('ZAEE','rye',900,.03),cx,y-30,1480,330);m=np.maximum(m,t);t2=put(text('NOMAD','graduate',900,.55),cx,y+250,900,105);m=np.maximum(m,t2)
    for s in(-1,1):m=np.maximum(m,np.maximum(aa(6-np.abs(Y-y-250))*aa(140-np.abs(X-cx-s*690)),0));m=np.maximum(m,yildiz(cx+s*880,y+250,34))
    m=np.roll(m,-30,0);e=gf(m,2.2)+.12*noise(5,532,2)+.07*noise(16,533,2);m=aa((e-.5)*9)*aa(sdf(m)+9);w=worn(534,.22,1.2,7)*aa((1.85-noise(2.2,535)-.6*noise(190,536,2))*2)
    return over(black(537,'#0E0F11',.10),full('#B9C7D6')*(1+.06*noise(140,538,2))[...,None],m*w)
if __name__=='__main__':
    for k in sys.argv[1:]:save(globals()[k](),k)
