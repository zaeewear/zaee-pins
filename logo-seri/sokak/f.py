# Sokak serisi, üçüncü parti: türetilmiş isimler
import sys
from s import *
from d import bloom,star
from e import I3,soft,yuv,krom,kenar
def poly(P):
    a=np.zeros((H,W),'u1');cv2.fillPoly(a,[np.round(np.array(P)*16).astype(np.int32)],255,cv2.LINE_AA,4);return (a/255.).astype('f4')
# 51 ZAEEWORLD: küreye sarılı buz camı
def world():
    R=930;cx,cy=1200,1500;m=put(text('ZAEE','anton',900,.0),1200,1155,1500,640);m=put(text('WORLD','anton',900,.0),1200,1855,1500,640,0,m)
    u,v=(X-cx)/R,(Y-cy)/R;q=np.hypot(u,v);k=np.where(q<1,np.arcsin(np.clip(q,0,.999))/np.maximum(q,1e-4),0)*.80;m=warp(m,cx+u*k*R*1.0,cy+v*k*R*.93)*(q<.985);m=yuv(m,5)
    d=sdf(m);z=np.sqrt(np.clip(1-q*q,0,1));h=gf(np.clip(gf(d,3),0,40)*1.0+inflate(m)*.35,7.5);n=normal(h,1.);n=n+np.stack([u,v,0*u],-1)*.55;n/=np.linalg.norm(n,axis=-1,keepdims=True)
    e=np.clip(chrome(n,3,.14),0,1.2);C=I3(e,[0,.12,.35,.6,.85,1.15],['#02101C','#0A3A5C','#2B8FC4','#8ED8F5','#DDF6FF','#FFFFFF'])*(1-.5*aa(d)*(1-aa(d-3)))[...,None]*(.45+.55*z)[...,None]
    im=black(201,'#07090B',.12);g=np.exp(-((q-1.0)/.05)**2)*(q>=.0)*sm(-u-v,-1.2,1.3);im=im+hx('#2B8FC4')*(np.exp(-((q-1)/.12)**2)*sm(-u-v,-.9,1.4)*.30+soft(m,150)*.18)[...,None];im=im+hx('#BFEAFF')*(np.exp(-((q-1.0)/.0032)**2)*sm(-u-v,-.6,1.2)*.9)[...,None]
    im=over(im,C,aa(d));im=bloom(im,.22,.85,hx('#CFEFFF'));return star(im,560,890,300,.9,20,hx('#DFF6FF'))
# 52 ZAEECULTURE: kızıl gotik üstünde fırça yazı
def culture():
    m=put(text('Zaee','manufacturing-consent',900,-.01),1200,1330,2080,1180);m=grow(m,7);f=worn(212,-.02,4.,8);im=over(black(211,'#0C0B0B',.14),hx('#B3121D')*(1+.06*noise(150,3,2))[...,None],m*f)
    g=put(text('Culture','kaushan-script',900,0),1290,1700,1560,None,-9);g=blade(bez([(700,2130),(1200,2060),(1700,1960),(2110,1830)],200),40,g,lambda t:np.sin(np.pi*np.clip(t*.92+.06,0,1))**.6);g=grow(g,4)
    im=over(im,hx('#0A0909'),aa(gf(grow(g,26),2)-.5,.3)*.96);dry=aa((1.75-noise(5,5,2,1)*.35-np.abs(noise(3.4,6,2,1))*.35-noise(120,7,2)*.55)*3);return over(im,hx('#EFE7D8')*(1+.03*noise(4,8))[...,None],g*dry)
# 53 ZAEECLUB: şişe yeşili kalkan
def club():
    cx=1200
    def kal(k):
        w,t,b=860*k,1500-1010*k,1500+1090*k;P=np.r_[bez([(cx-w,t+70*k),(cx-w*.5,t+150*k),(cx-160*k,t+90*k),(cx,t)],80),bez([(cx,t),(cx+160*k,t+90*k),(cx+w*.5,t+150*k),(cx+w,t+70*k)],80),bez([(cx+w,t+70*k),(cx+w*1.06,1500+240*k),(cx+w*.72,1500+720*k),(cx,b)],140),bez([(cx,b),(cx-w*.72,1500+720*k),(cx-w*1.06,1500+240*k),(cx-w,t+70*k)],140)];return poly(P)
    gr,cr,pk=hx('#0F4A33'),hx('#EFE4C8'),hx('#F08FB0');C=np.zeros((H,W,3),'f4')
    def f(c,a):
        nonlocal C;C=over(C,c,a)
    al=kal(1.);f(cr,al);f(gr,kal(.965));f(pk,kal(.925));f(gr,kal(.905));ic=kal(.905);alt=ic*aa(Y-1690);st=aa((np.abs(((X-cx)/150+.5)%1-.5)-.25)*150);f(cr,alt*st);f(pk,ic*aa(13-np.abs(Y-1690)));f(cr,ic*aa(11-np.abs(Y-1655)))
    t=put(text('ZAEE','rye',900,.02),cx,1235,1330,560);x=(X-cx)/700;t=warp(t,X,1235+(Y-1235)/(1.0+.22*(1-x*x)));f(hx('#08281C'),np.maximum(grow(t,10),np.roll(grow(t,8),(18,18),(0,1)))*ic);f(cr,t)
    s=np.array([[np.cos(-np.pi/2+i*np.pi/5)*(105 if i%2==0 else 42)+cx,np.sin(-np.pi/2+i*np.pi/5)*(105 if i%2==0 else 42)+715] for i in range(10)]);f(pk,poly(s))
    y0=2010;r=poly([(cx-690,y0-130),(cx+690,y0-130),(cx+690,y0+130),(cx-690,y0+130)]);r=np.clip(r,0,1)*ic;f(gr,grow(r,16)*ic);f(pk,r);g=put(text('CLUB','rye',900,.16),cx,y0,860,190);f(gr,grow(g,7))
    k_,l=crackp(221,.36);w=worn(222,-.05,1.6,12);return over(black(223,'#0A0B0A',.12),C*l[...,None]*(1+.07*noise(140,8,3))[...,None]*.96,al*k_*w)
# 54 ZAEESOUND: harfleri yükselten ses çizgileri
def sound():
    m=put(text('ZAEE','anton',900,.02),1200,1130,1900,760);m=put(text('SOUND','anton',900,.02),1200,1900,1900,560,0,m);h=gf(m,13);h2=gf(m,2);im=black(231,'#0A090B',.12);r=np.random.default_rng(3);A=np.zeros((H,W),'f4');x=np.arange(0,2401,3)
    def n1(s,sd):
        q=np.random.default_rng(sd).normal(0,1,int(2400/s)+4);return np.interp(x/s,np.arange(len(q)),q)
    C=np.zeros((H,W,3),'f4')
    for i,y in enumerate(np.arange(610,2330,25)):
        yy=min(y,2999);e=np.exp(-((x-1200)/900)**6);d_=h[yy,np.minimum(x,2399)];yl=y-d_*58-e*(np.abs(n1(26,i))*5*(1-d_)+n1(90,i+99)*3)-d_*n1(14,i+500)*4;P=np.c_[x,yl]
        P=P[(x>120)&(x<2280)];q=poly(np.r_[P,[(2280,y+40),(120,y+40)]]);A*=(1-q);a=np.zeros((H,W),'u1');cv2.polylines(a,[np.round(P*16).astype(np.int32)],False,255,3,cv2.LINE_AA,4);a=a/255.;b=np.zeros((H,W),'u1');cv2.polylines(b,[np.round(P*16).astype(np.int32)],False,255,11,cv2.LINE_AA,4);wt=np.maximum(a*.55,b/255.*sm(h2,.3,.7));A=np.maximum(A,wt)
    c=I3((Y-600)/1730,[0,.35,.7,1],['#FFE14A','#FF7A2F','#F0246E','#7A1FE0']);im=im+c*(soft(A,40)*.35)[...,None];return bloom(over(im,c,np.clip(A,0,1)),.10,.9)
# 55 ZAEEATHLETIC: tek renk, solmuş okul baskısı
def athletic():
    c=text('ATHLETIC','graduate',600,.06).astype('f4')/255;gh,gw=c.shape;R=1500;y0=835;cy=y0+R;th=np.arctan2(X-1200,cy-Y);q=np.hypot(X-1200,Y-cy);an=.90;A=cv2.remap(c,((th/an+.5)*gw).astype('f4'),((.5-(q-R)/215)*gh).astype('f4'),cv2.INTER_LINEAR,borderValue=0);A=grow(A,5)
    z=put(text('ZAEE','graduate',900,.01),1200,1560,1720,700);x=(X-1200)/860;z=warp(z,X,1910+(Y-1910)/(1.20-.20*x*x));z=grow(z,14);o=np.clip(grow(z,40)-grow(z,18),0,1);m=np.maximum(A,np.maximum(z,o));
    m=np.maximum(m,poly([(340,2050),(2060,2050),(2060,2078),(340,2078)]));m=np.maximum(m,poly([(440,2104),(1960,2104),(1960,2114),(440,2114)]))
    ic=np.clip(grow(z,-16)-grow(z,-24),0,1);m=m*(1-ic)
    f=worn(242,.18,1.3,6);gr=aa((1.5-noise(2.6,5)*.55-noise(90,6,3)*.45)*2.5);return over(black(241,'#101011',.16),hx('#E8792B')*(1+.05*noise(120,7,2))[...,None],m*f*(.55+.45*gr))
# 56 ZAEESOCIETY: şarap rengi saten serif, inci el yazısı
def society():
    m=put(text('ZAEE','playfair-display',900,-.03),1200,1360,2040,1060);m=grow(m,8);m=yuv(m,3);C,a,n=krom(m,[0,.12,.35,.6,.85,1.15],['#120006','#4A0418','#A01238','#E0527A','#FFC4D4','#FFFFFF'],44,.35,4,.10,5)
    im=black(251,'#0B0809',.12);im=im+hx('#A01238')*(soft(m,160)*.22)[...,None];im=over(im,C,a)
    g=put(text('Society','mr-dafoe',900,0),1230,1760,1760,None,-7);g=grow(g,7);g=yuv(g,3);sh=gf(np.roll(g,(36,20),(0,1)),16);im=im*(1-.75*sh)[...,None];h=gf(inflate(g)*1.35,2.5);nn=normal(h,1.);e=np.clip(chrome(nn,2,.1),0,1.2);t=nn[...,0]*.7-nn[...,1]*.6+X/1900
    ir=np.stack([.5+.5*np.cos(2*np.pi*(t+p)) for p in(0,.33,.67)],-1);K=(hx('#F3E9E4')*(.42+.50*np.clip(nn@np.array([-.4,-.6,.69]),0,1))[...,None]+.13*(ir-.5)+.36*np.clip(e-.35,0,1)[...,None]);d=sdf(g);K=K*(1-.45*np.exp(-((d-2)/3)**2))[...,None]
    im=over(im,K,aa(d));im=bloom(im,.22,.86,hx('#FFE0E8'));return star(star(im,470,960,260,.8,10),1960,1600,190,.7,10)
# 57 ZAEEARCHIVE: sprey şablon
def archive():
    m=put(text('ZAEE','saira-stencil-one',900,.02),1200,1240,1980,860,-3);m=put(text('ARCHIVE','saira-stencil-one',900,.05),1215,1880,1940,300,-3,m);r=np.random.default_rng(4)
    ys=noise(230,3,2);s=.72+.13*ys;f1=gf(m,2.2)*.60+gf(m,9)*.40;gr=r.random((H,W)).astype('f4');gr=gf(gr,.9);gr=(gr-gr.min())/(gr.max()-gr.min());den=np.clip(f1*(1.25+.25*ys),0,1);a=aa((den-gr*.62-.10)*5,1.);fog=soft(np.clip(m,0,1),60)*.16+soft(m,190)*.12;a=np.maximum(a,(gr<fog*.75+.17)*(fog>.02)*.75*np.clip(fog*7,0,1))
    dr=np.zeros((H,W),'f4')
    for x,y0,l,w in((520,1610,330,13),(1110,1590,430,14),(1500,1570,240,11),(1830,1560,520,14),(980,2010,260,10),(1660,1985,330,12)):dr=blade(np.c_[x+3*np.sin(np.linspace(0,6,90)),np.linspace(y0-40,y0+l,90)],w,dr,lambda t:.8+.2*t);dr=np.maximum(dr,aa(w*.75-np.hypot(X-x-3*np.sin(6),(Y-y0-l)*.75)))
    im=black(261,'#121213',.2);im=im*(1+.10*noise(7,8,2))[...,None];c=hx('#FF5A14')*(1+.05*ys)[...,None];sp_=np.zeros((H,W),'f4')
    for q in range(420):
        x,y=r.normal(1200,620),r.normal(1500,420);s=r.gamma(1.4,1.3)+.6;x0,y0=int(x),int(y)
        if 20<x0<2380 and 20<y0<2980:sp_[y0-16:y0+16,x0-16:x0+16]=np.maximum(sp_[y0-16:y0+16,x0-16:x0+16],aa(s-np.hypot(X[y0-16:y0+16,x0-16:x0+16]-x,Y[y0-16:y0+16,x0-16:x0+16]-y)))
    return over(over(over(im,c*.92,sp_*.9),c*.95,dr),c,a)
# 58 ZAEERIOT: kobalt alevli hot rod
def riot():
    m=put(text('ZAEE','racing-sans-one',900,.0),1240,1300,1760,560);m=put(text('RIOT','racing-sans-one',900,.0),1240,1890,1760,560,0,m);m=warp(m,X+(Y-1600)*.12,Y);r=np.random.default_rng(8);F=np.zeros((H,W),'f4');core=grow(m,44);b=core>.5;tp=lambda t:np.clip(1-t,0,1)**.75*(1-.25*np.sin(np.pi*t))
    T_=[(x,None,l,w) for x,l,w in((700,420,130),(860,300,110),(1040,520,150),(1210,330,110),(1390,560,155),(1560,350,110),(1740,540,150),(1900,360,120),(2070,430,130))]+[(None,y,l,w) for y,l,w in((1120,330,120),(1330,460,140),(1560,340,120),(1760,470,140),(1980,360,130),(2110,480,130))]
    for x,y,l,w in T_:
        if y is None:
            y=np.where(b[:,min(x,2399)])[0].min()+70;P=[(x,y),(x+40,y-l*.42),(x-l*.62,y-l*.45),(x-l*.42,y-l*1.02)]
        else:x=np.where(b[y])[0].min()+80;P=[(x,y),(x-l*.45,y+45),(x-l*.5,y-l*.28),(x-l*1.05,y-l*.22)]
        F=blade(bez(P,200),w,F,tp)
    F=np.maximum(F,core);F=warp(F,1200+(X-1290+90)/.88+0*X,1560+(Y-1600)/.92);m=warp(m,1200+(X-1200)/.88,1560+(Y-1600)/.92);F=yuv(F,7);d=sdf(F);tz=.04*noise(1.6,3);v=np.clip(d/95+tz*1.6+.06*noise(120,4,2),0,1.1)
    C=I3(v,[0,.16,.5,1.05],['#E8FBFF','#6FD0FF','#1F55F0','#0B1470']);im=black(271,'#08080C',.12);im=im+hx('#1F55F0')*(soft(F,110)*.38*np.clip(1+.3*noise(1.7,5),0,2))[...,None];im=over(im,hx('#FFFFFF'),aa(d+5));im=over(im,C,aa(d-3));dm=sdf(m)
    im=over(im,hx('#06071A'),aa(dm+17));y=np.where(Y<1595,(Y-1300)/290,(Y-1845)/290);T=I3(np.clip(y+tz,-1,1),[-1,-.05,.0,.12,1],['#FFFFFF','#FFE9A0','#6A2A00','#F07A12','#FFE46A']);n=normal(gf(np.clip(dm,0,16)*1.1,2),1.);L=n@np.array([-.45,-.68,.58]);T=T*(.70+.52*np.clip(L,0,1))[...,None];im=over(im,T,aa(dm));im=bloom(im,.12,.9);return star(star(im,520,1130,220,.8,0),1950,1700,180,.7,0)
if __name__=='__main__':
    for k in sys.argv[1:]:save(globals()[k](),k)
