# Sokak serisi, dokuzuncu parti: eski garaj, motor ve yarış armaları (kullanıcının 30 Aralık 11:21 ekran görüntüsü yönünde)
import sys
from s import *
from f import poly
from j import full,arc,yildiz
def mir(P):return [(2400-a,b) for a,b in P]
def yr(x0,y0,x1,y1,r):  # yuvarlak dikdörtgen
    cx,cy=(x0+x1)/2,(y0+y1)/2;q=np.maximum(np.abs(X-cx)-(x1-x0)/2+r,0);p=np.maximum(np.abs(Y-cy)-(y1-y0)/2+r,0);return aa(r-np.hypot(q,p))
class K:
    def __init__(s):s.C=np.zeros((H,W,3),'f4')
    def __call__(s,c,a):s.C=over(s.C,hx(c) if isinstance(c,str) else c,a)
def eski(C,al,seed,k=.32,bg='#0C0B0A',a=.05,leke=2.1):
    """yumuşak baskı aşınması: ince tuz biber, az lif"""
    w=worn(seed,a,1.7,9)*aa((leke-noise(2.4,seed+1)-.75*noise(150,seed+2,2))*2);return over(black(seed+3,bg,.13),C*(1+.07*noise(120,seed+4,3))[...,None],al*w)
# 79 ZAEEGARAGE: paslı emaye tabela
def garage():
    cx,cy,A_,B_=1200,1480,1070,665;rr=np.hypot((X-cx)/A_,(Y-cy)/B_);E=lambda k:aa((k-rr)*B_*.9);f=K();t=np.clip((Y-cy+B_)/(2*B_),0,1)[...,None]
    g=hx('#123C8C')*(1-t)+hx('#2FB7B0')*t;f('#F2E8D0',E(1));f('#10131C',E(.975));f('#F2E8D0',E(.93));f(g,E(.905))
    m=put(text('ZAEE','alfa-slab-one',900,.0),cx-20,cy-70,1560,520);u=(X-cx)/900;m=warp(m,X,cy-70+(Y-cy+70)/(1+.22*(1-u*u)).clip(.7,2));ex=np.zeros((H,W),'f4')
    for i in range(0,62,3):ex=np.maximum(ex,np.roll(m,(i,int(i*.8)),(0,1)))
    f('#10131C',grow(ex,15));f('#F2E8D0',ex);f('#10131C',ex*(1-grow(m,7))*aa((np.abs(((X+Y)/19)%1-.5)-.23)*19));f('#10131C',grow(m,8));f('#F2E8D0',m)
    b=put(text('GARAGE','krona-one',900,.30),cx,cy+400,760,92);f('#F2E8D0',b)
    # emaye atıkları: kenarda ve vida çevresinde daha çok
    n=noise(75,601,5);n2=noise(16,602,3);v=np.hypot(np.abs(X-cx)-930,Y-cy);p=n+.30*n2+1.5*np.exp(-(1-rr).clip(0)*9)+1.7*np.exp(-(v/95)**2)-2.05;ch=aa(p*26,1.6);rim=aa((p+.13)*26,1.6)*(1-ch)
    rust=(hx('#5A2A14')*(1+.35*noise(9,603,3))[...,None]+hx('#9C4B1C')*np.clip(noise(40,604,3),0,1.3)[...,None]*.5).clip(0,1);f('#E9DCC0',rim*.9);f(rust,ch)
    ak=np.zeros((H,W),'f4');s=cv2.blur(np.roll(ch,60,0),(5,161));f('#7A3B1B',np.clip(s*1.2-.12,0,.5)*(1-ch))
    vq=v;f('#1A1512',aa(30-vq));f('#8E8276',aa(23-vq));f('#1A1512',aa(23-vq)*aa(4-np.abs((X-1200)*.5*np.sign(X-1200)-465+(Y-cy)*.9)))
    h=gf(1-.55*ch-.12*rim,2.2);nn=normal(h,9);L=.82+.42*(nn[...,0]*-.5+nn[...,1]*-.6)+.10*np.exp(-((Y-cy+430)/150)**2)*(1-ch)
    C=f.C*L[...,None]*(1+.03*noise(5,605,2))[...,None];return over(black(606,'#0B0B0C',.10),C,E(1))
# 80 ZAEEMOTORS: hız çizgili italik
def motors():
    cx,cy=1330,1420;m=put(text('ZAEE','bowlby-one',900,-.015),cx,cy,1480,560);m=warp(m,X+(Y-cy)*.30,Y);b=m>.5;f=K();al=np.zeros((H,W),'f4')
    c=['#F1E5C9','#EDB23F','#E27A2B','#C8402B','#8E2436'];n=5;top,bt=cy-280,cy+280;h=(bt-top)/n;xz=lambda y:cx-740-(y-cy)*.30
    S=[]
    for i in range(n):
        y0,y1=top+i*h+9,top+(i+1)*h-9;ym=(y0+y1)/2;L_=[1.,.80,.62,.46,.32][i]*560;x1=1000;xl=xz(ym)-L_+60
        S.append((c[i],poly([(xl+90,y0),(x1,y0),(x1,y1),(xl-10+0*i,y1)])))
    out=grow(m,30)
    for col,s in S:
        s=s*aa(xz(Y)+190-X);f(col,s);al=np.maximum(al,s*(1-out))
    f('#0F0D0D',out);f('#F1E5C9',grow(m,17));f('#0F0D0D',grow(m,7));t=np.clip((Y-top)/(bt-top),0,.999);k=(t*5).astype(int)
    cols=np.stack([hx(q) for q in ['#D8432C','#D8432C','#C93A29','#BB3228','#A92B27']]);f(cols[k],m)
    f('#F1E5C9',m*aa(9-np.abs(Y-(cy-150)))*.0);al=np.maximum(al,grow(m,17))
    t2=put(text('MOTORS','krona-one',900,.62),cx-40,cy+430,1330,92);t2=warp(t2,X+(Y-cy-430)*.30,Y);f('#F1E5C9',t2);al=np.maximum(al,t2);r=aa(7-np.abs(Y-cy-545))*aa(700-np.abs(X-cx+75));f('#EDB23F',r);al=np.maximum(al,r)
    q=put(text('built for the long road','yellowtail',900),cx-60,cy+650,900);f('#EDB23F',q);al=np.maximum(al,q);return eski(f.C,al,621,bg='#1A1312')
# 81 ZAEESPEEDWAY: damalı Z ve yay yazı
def speedway():
    cx,cy=1200,1480;f=K();al=np.zeros((H,W),'f4');q=np.hypot((X-cx)/1.12,Y-cy)
    def p(c,a):
        nonlocal al;f(c,a);al=np.maximum(al,a)
    p('#C4462A',aa(520-q)*(1-aa((np.abs(((Y-cy)/46+.5)%1-.5)-.36)*46)*sm(Y,cy-60,cy-40)*0))
    z=put(text('Z','racing-sans-one',900),cx,cy,900,860);dz=np.maximum(z,np.roll(z,(34,30),(0,1)));o=grow(dz,34);p('#100E0D',o);p('#EFE3CB',grow(z,14));p('#100E0D',grow(z,4))
    u,v=(X-cx)+(Y-cy)*.22,Y-cy;ch=((np.floor(u/74)+np.floor(v/74))%2);low=aa(v-100-26*np.sin(u/170));p('#EFE3CB',z*(1-low));p('#EFE3CB',z*low*gf(ch,1.));p('#100E0D',z*aa(9-np.abs(v-100-26*np.sin(u/170))))
    p('#EFE3CB',arc('ZAEE SPEEDWAY','bowlby-one',cx,cy,800,205,2.62,.04));p('#C4462A',arc('OPEN ROAD CLUB','krona-one',cx,cy,770,104,1.72,.12,True))
    for s in(-1,1):
        for i in(-1,0,1):p('#EFE3CB',yildiz(cx+s*(822-10*abs(i)),cy+225+i*92+90,34 if i else 46))
    return eski(f.C,al,641)
# 82 ZAEECUSTOMS: önden klasik otomobil
def customs():
    cx=1200;f=K();al=np.zeros((H,W),'f4');dk,cr,mu,bd,b2='#15100F','#F2E6CC','#E3A534','#8C2230','#C2404A'
    def p(c,a,g=0):
        nonlocal al
        if g:f(dk,grow(a,g))
        f(c,a);al=np.maximum(al,grow(a,g) if g else a)
    cyb=1400;q=np.hypot(X-cx,Y-cyb);sl=1-aa(((np.abs((Y-1000)/92%1-.5))-.5+.05+.30*sm(Y,1050,1750))*92*-1)*0;gun=aa(690-q)*aa(1830-Y);band=np.zeros((H,W),'f4')
    for i in range(8):band=np.maximum(band,aa(5+3.2*i-np.abs(Y-1130-i*92)))
    p(mu,gun*(1-band))
    P=lambda L:poly(L+mir(L)[::-1])
    p('#4B4440',yr(560,1700,800,2000,46),10);p('#4B4440',yr(1600,1700,1840,2000,46),10)
    for i in range(7):
        for x0 in(575,1615):f('#1B1715',yr(x0,1795+i*28,x0+210,1807+i*28,3))
    p(bd,poly(np.r_[bez([(760,1400),(850,1120),(930,1070),(1200,1062)],60),bez([(1200,1062),(1470,1070),(1550,1120),(1640,1400)],60)]),13)   # tavan
    ws=poly(np.r_[bez([(842,1385),(900,1175),(960,1136),(1200,1130)],50),bez([(1200,1130),(1440,1136),(1500,1175),(1558,1385)],50)]);p('#26303A',ws,10)
    for a,b in((930,60),(1040,26)):f('#B9C9CC',ws*poly([(a+130,1100),(a+130+b,1100),(a-30+b,1400),(a-30,1400)])*.85)
    for s in(-1,1):p(b2,aa(1-np.hypot((X-cx-s*515)/62,(Y-1372)/36),.04),10)
    gv=np.r_[bez([(545,1790),(505,1560),(560,1420),(760,1392)],70),bez([(760,1392),(980,1362),(1420,1362),(1640,1392)],70),bez([(1640,1392),(1840,1420),(1895,1560),(1855,1790)],70)];g=poly(gv);p(bd,g,14)
    f(b2,g*aa(poly(np.r_[bez([(780,1412),(980,1385),(1420,1385),(1620,1412)],70),bez([(1560,1500),(1400,1480),(1000,1480),(840,1500)],70)])-.5,1.));
    for s in(-1,1):
        f(dk,blade(bez([(cx+s*330,1385),(cx+s*390,1450),(cx+s*400,1540)],50),11,None,lambda t:1+0*t));f(dk,blade(bez([(cx+s*120,1372),(cx+s*150,1440),(cx+s*160,1520)],50),8,None,lambda t:1+0*t))
        f('#E98A7C',blade(bez([(cx+s*650,1600),(cx+s*668,1500),(cx+s*560,1430)],50),13))
    p(dk,yr(cx-660,1535,cx+660,1690,70));f(cr,yr(cx-648,1547,cx+648,1678,60));f(dk,yr(cx-636,1559,cx+636,1666,50))
    for i in range(4):f(cr,yr(cx-430,1573+i*24,cx+430,1583+i*24,4))
    for i in range(-5,6):f(dk,aa(3-np.abs(X-cx-i*78))*aa(56-np.abs(Y-1612)))
    f(dk,aa(66-np.hypot((X-cx)/1.6,Y-1612)));f(cr,aa(56-np.hypot((X-cx)/1.6,Y-1612)));f(bd,aa(48-np.hypot((X-cx)/1.6,Y-1612)));f(cr,put(text('Z','racing-sans-one',900),cx,1612,64,62))
    for s in(-1,1):
        d=np.hypot(X-cx-s*535,Y-1612);p(dk,aa(98-d));f(cr,aa(88-d));f(dk,aa(72-d));f('#F6D98A',aa(65-d));f('#FFF6DC',aa(26-np.hypot(X-cx-s*535+18,Y-1594)))
        for k in(-1,0,1):f('#B98A2E',aa(65-d)*aa(2.5-np.abs(X-cx-s*535-k*26)))
    p(cr,yr(cx-705,1722,cx+705,1800,38),12);f('#A99C84',yr(cx-690,1768,cx+690,1790,11))
    for s in(-1,1):p(cr,yr(cx+s*330-24,1700,cx+s*330+24,1826,20),10)
    p(cr,yr(cx-150,1818,cx+150,1912,14),10);f(dk,yr(cx-140,1828,cx+140,1902,10));f(mu,put(text('ZAEE','krona-one',900,.06),cx,1865,220,48))
    t=put(text('ZAEE','bowlby-one',900,.03),cx,760,1560,400);u=(X-cx)/900;sh=170*u*u;t=warp(t,X,760+(Y-sh+40-760)/(1+.10*(1-u*u)));e=np.zeros((H,W),'f4')
    for i in range(0,34,3):e=np.maximum(e,np.roll(t,(i,0),(0,1)))
    p(dk,grow(e,24));p(b2,grow(e,12));p(dk,grow(t,5));p(cr,t)
    y0=2170;yk=y0+34*((X-cx)/800)**2*-1;ban=aa(105-np.abs(Y-yk))*aa(800-np.abs(X-cx)-.45*np.abs(Y-yk));p(cr,ban,13);f(bd,ban*aa(91-np.abs(Y-yk))*aa(780-np.abs(X-cx)-.45*np.abs(Y-yk)))
    t=put(text('CUSTOMS','bowlby-one',900,.16),cx,1500,1180,112);t=warp(t,X,Y-yk+1500);f(cr,t);return eski(np.roll(f.C,60,0),np.roll(al,60,0),661)
# 83 ZAEEWORKS: çapraz pistonlar
def works():
    cx,cy=1200,1400;bn,dk,tu='#E7DCC6','#0E0D0D','#E0672B';f=K();al=np.zeros((H,W),'f4')
    def p(c,a,g=0):
        nonlocal al
        if g:f(dk,grow(a,g))
        f(c,a);al=np.maximum(al,grow(a,g) if g else a)
    q=np.hypot(X-cx,Y-cy);th=np.arctan2(Y-cy,X-cx);r=640+58*np.clip(np.sin(th*22)*3.2,-1,1);p(tu,aa(r-q));f(dk,aa(560-q));f(tu,aa(9-np.abs(q-520)))
    for s in(-1,1):
        a=np.radians(45*s);c,d=np.cos(a),np.sin(a);u=(X-cx)*c+(Y-cy)*d;v=-(X-cx)*d+(Y-cy)*c  # v: piston ekseni, yukarı eksi
        bx=lambda x0,x1,y0,y1,rr=8:aa(rr-np.hypot(np.maximum(np.abs(u-(x0+x1)/2)-(x1-x0)/2+rr,0),np.maximum(np.abs(v-(y0+y1)/2)-(y1-y0)/2+rr,0)))
        w=70+45*np.clip((v+500)/1100,0,1);rod=aa(w-np.abs(u))*aa(v+725)*aa(560-v);big=aa(185-np.hypot(u,v-640));kap=bx(-215,215,600,700,18);p(bn,np.maximum(np.maximum(rod,big),kap),16);f(dk,aa(w-34-np.abs(u))*aa(v+520)*aa(400-v));f('#8F8573',aa(w-44-np.abs(u))*aa(v+508)*aa(388-v));f(dk,aa(116-np.hypot(u,v-640)));f(dk,aa(6-np.abs(v-648))*aa(np.abs(u)-116)*aa(215-np.abs(u)))
        for e in(-1,1):f(dk,aa(17-np.hypot(u-e*170,v-625)))
        ba=np.maximum(bx(-235,235,-960,-640,22),0)*(1-aa(120-np.hypot(u,(v+600)*1.0)));p(bn,ba,16)
        for i in range(3):f(dk,bx(-240,240,-915+i*46,-899+i*46,3))
        f(dk,aa(58-np.hypot(u,v+735)));f(bn,aa(44-np.hypot(u,v+735)));f(dk,aa(26-np.hypot(u,v+735)))
    bw,bh=1090,250;P=np.r_[bez([(cx-bw,cy-bh+70),(cx,cy-bh-60),(cx+bw,cy-bh+70)],80),bez([(cx+bw,cy+bh-70),(cx,cy+bh+60),(cx-bw,cy+bh-70)],80)];b=poly(P);p(tu,b,24);f(dk,grow(b,-15))
    t=put(text('ZAEE','holtwoodonesc',900,.04),cx,cy,1700,330);t=warp(t,X,cy+(Y-cy)/(1+.20*(1-((X-cx)/900)**2)).clip(.8,2));p(bn,t)
    g=arc('ENGINE','bowlby-one',cx,cy,425,92,.86,.10);f(dk,grow(g,26)*aa(cy-300-Y));p(bn,g);g=put(text('WORKS','bowlby-one',900,.12),cx,cy+402,400,92);f(dk,grow(g,26));p(bn,g)
    return eski(f.C,al,681)
if __name__=='__main__':
    for k in sys.argv[1:]:save(globals()[k](),k)
