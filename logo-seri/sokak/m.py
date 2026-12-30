# Sokak serisi, onuncu parti: kask, buji, çöl yolu, yarış lastiği (garaj yönünün devamı)
import sys
from s import *
from f import poly
from j import arc,yildiz
from l import K,mir,yr,eski
class B(K):
    """dolgu + koyu kontur biriktiren baskı"""
    def __init__(s,dk='#120F0E'):super().__init__();s.al=np.zeros((H,W),'f4');s.dk=dk
    def p(s,c,a,g=0):
        if g:s(s.dk,grow(a,g))
        s(c,a);s.al=np.maximum(s.al,grow(a,g) if g else a)
D1=lambda t:1+0*t
def kav(t,yc,am,hw):  # yazıyı yukarı kavisle
    u=(X-1200)/hw;return warp(t,X,Y-am*u*u+am*.45)
# 84 ZAEERIDERS: retro kask, çapraz damalı bayraklar
def riders():
    cx=1200;b=B();cr,mv,tr,sr='#F0E4CB','#6FB7A8','#D9532C','#E8B04A'
    for s in(-1,1):  # bayraklar
        a=np.radians(s*38);c,d=np.cos(a),np.sin(a);u=((X-cx)*c+(Y-1960)*d)*s;v=-(X-cx)*d+(Y-1960)*c;dl=26*np.sin(u/95)
        pole=aa(13-np.abs(u))*aa(v+1240)*aa(-330-v);fl=aa(u-8)*aa(560-u)*aa(v-dl+1200)*aa(-770-v+dl);ch=gf(((np.floor((u-8)/92.)+np.floor((v-dl+1200)/86.))%2).astype('f4'),1.);b.p(cr,fl,14);b(b.dk,fl*ch);b(b.dk,fl*(.28*np.clip(np.sin(u/95+1.2),0,1)));b.p(sr,pole,10);b.p(sr,aa(24-np.hypot(u,v+1250)),10)
    k=np.r_[bez([(745,1760),(660,1430),(690,960),(1200,935)],120),bez([(1200,935),(1710,960),(1740,1430),(1655,1760)],120),bez([(1655,1760),(1640,1860),(1560,1880),(1520,1850)],40),bez([(1520,1850),(1500,1640),(1480,1560),(1450,1500)],40),bez([(1450,1500),(1300,1455),(1100,1455),(950,1500)],60),bez([(950,1500),(920,1560),(900,1640),(880,1850)],40),bez([(880,1850),(840,1880),(760,1860),(745,1760)],40)];g=poly(k)
    ic=poly(np.r_[bez([(945,1490),(1100,1440),(1300,1440),(1455,1490)],60),[(1530,1850)],bez([(1530,1850),(1400,1935),(1000,1935),(870,1850)],60)]);b.p('#C9BFA8',ic,14);b('#2A2422',grow(ic,-20));b('#453B36',grow(ic,-20)*aa(1-np.hypot((X-cx)/230,(Y-1850)/330),.03)*.55)
    b.p(mv,g,16);b(cr,g*aa(118-np.abs(X-cx)));b(tr,g*aa(78-np.abs(X-cx)));b(b.dk,g*(aa(6-np.abs(np.abs(X-cx)-118))+aa(5-np.abs(np.abs(X-cx)-78))).clip(0,1))
    b('#9FD6C8',g*blade(bez([(770,1420),(760,1180),(860,1040),(1000,1000)],80),34));b('#3F7F77',g*blade(bez([(1690,1500),(1690,1240),(1600,1080),(1480,1010)],80),60));b(cr,g*aa(24-np.abs(np.hypot((X-cx)/1.35,Y-1240)*0+(Y-1470-.00016*(X-cx)**2*-1*0)))*0)
    # gözlük
    st=blade(bez([(690,1330),(900,1230),(1500,1230),(1710,1330)],100),96,None,D1)*np.maximum(g,0);b(b.dk,grow(st,12)*g);b('#4A3528',st);b('#8A6646',st*(aa(4-np.abs(((X+Y*0)/40)%1*40-20)))*aa(1-0*X)*.0)
    for s in(-1,1):
        L_=aa(1-np.hypot((X-cx-s*205)/215,(Y-1270)/150),.012);b.p('#C9BFA8',L_,14);i=aa(1-np.hypot((X-cx-s*205)/178,(Y-1270)/114),.014);b(b.dk,grow(i,8));t=np.clip((Y-1160)/220,0,1)[...,None];b(hx('#F2B23E')*(1-t)+hx('#C43D22')*t,i);b('#FBE7B8',i*(aa(26-np.abs((X-cx-s*205)+.8*(Y-1270)+40))+aa(9-np.abs((X-cx-s*205)+.8*(Y-1270)-20))).clip(0,1)*.85)
    b.p('#C9BFA8',yr(cx-34,1235,cx+34,1300,20),10)
    for s in(-1,1):
        for x,y in((s*430,1690),(s*470,1560)):b(b.dk,aa(24-np.hypot(X-cx-x,Y-y)));b('#C9BFA8',aa(17-np.hypot(X-cx-x,Y-y)))
    t=kav(put(text('ZAEE','bowlby-one',900,.02),cx,2120,1620,400),2120,-70,810);e=np.zeros((H,W),'f4')
    for i in range(0,34,3):e=np.maximum(e,np.roll(t,(i,0),(0,1)))
    b.p(tr,grow(e,14),16);b(b.dk,grow(t,6));b.p(cr,t);q=put(text('RIDERS','krona-one',900,.55),cx,2470,1080,92);b.p(sr,q)
    A=np.array([[.9,0,120],[0,.9,80]],'f4');return eski(cv2.warpAffine(b.C,A,(W,H),flags=cv2.INTER_AREA),cv2.warpAffine(b.al,A,(W,H),flags=cv2.INTER_AREA),701)
# 85 ZAEEIGNITION: buji ve şimşek
def ignition():
    cx=1200;b=B('#0D0E12');cr,sa,mv='#EFE6D2','#F4C430','#3F74C9'
    q=np.hypot(X-cx,Y-1430);th=np.arctan2(Y-1430,X-cx);ry=aa((np.sin(th*18)-.15)*q*.05)*aa(q-300)*aa(960+50*np.sin(th*9)-q)*aa(2215-Y);b.p(mv,ry)
    # buji (düşey)
    S=lambda L:poly(L+mir(L)[::-1])
    b.p('#A9A79F',S([(1166,470),(1160,560)]),12);b.p('#A9A79F',S([(1140,500),(1140,540)]),10)
    b.p(cr,S([(1130,560),(1112,640),(1112,900),(1085,960),(1085,1010)]),14)
    for i in range(5):b.p(cr,yr(1082,612+i*66,1318,646+i*66,17),9)
    b.p('#B9B7AE',S([(1010,1000),(990,1030),(990,1120),(1010,1150)]),14)
    for x in(-110,110):b(b.dk,aa(6-np.abs(X-cx-x))*aa(68-np.abs(Y-1075)))
    b('#E9E7DE',aa(28-np.abs(X-cx+30))*aa(58-np.abs(Y-1075)));b.p('#8F8D86',S([(1070,1160),(1070,1800),(1085,1815)]),14)
    for i in range(9):b.p('#C9C7BE',poly([(1060,1690+i*28),(1340,1676+i*28),(1340,1690+i*28),(1060,1704+i*28)]),7)
    b.p(cr,S([(1168,1955),(1176,2015)]),10);b.p('#C9C7BE',poly([(1312,1940),(1350,1940),(1350,2110),(1170,2110),(1170,2070),(1312,2070)]),12)
    z=[(1240,2010),(1180,2030),(1235,2042),(1170,2066)];
    # yazı bloğu + şimşek
    t=put(text('ZAEE','rammettoone',900,.0),cx,1420,1900,560);t=warp(t,X+(Y-1420)*.16,Y+(X-cx)*.075);bl=poly([(610,1950),(1130,1840),(1010,2030),(1690,1880),(1290,2170),(1370,2050),(860,2160),(1000,1990)]);e=np.zeros((H,W),'f4')
    for i in range(0,46,3):e=np.maximum(e,np.roll(t,(i,int(i*.55)),(0,1)))
    b.p(cr,grow(e,30),0);b.p(b.dk,grow(e,17));b('#B4561B',e*(1-grow(t,3)));g=np.clip((Y+(X-cx)*.075-1180)/480,0,1)[...,None];b(hx('#FFE27A')*(1-g)+hx('#F08A1D')*g,t);b('#FFF3C4',t*(1-np.roll(t,(12,9),(0,1))))
    b.p(sa,poly([(1960,560),(1660,900),(1800,915),(1600,1180),(2010,830),(1870,812),(2090,600)]),16);b.p(sa,poly([(2400-x,y+110) for x,y in((1960,560),(1660,900),(1800,915),(1600,1180),(2010,830),(1870,812),(2090,600))]),16)
    r=kav(put(text('IGNITION','bowlby-one',900,.10),cx,2370,1500,190),2370,-46,750);b.p(cr,r);return eski(b.C,b.al,721,bg='#0B0C10')
# 86 ZAEEHIGHWAY: çöl yolu arması
def highway():
    cx,cy=1200,1430;b=B('#17100F');cr,ko,mo,ko2='#F3E3C3','#E46A3A','#6B2D5C','#F2A341';R=900
    dm=lambda r:aa((r-np.power(np.power(np.abs(X-cx)/1.02,3.2)+np.power(np.abs(Y-cy),3.2),1/3.2)))
    b.p(cr,dm(R));b(b.dk,dm(R-22));b(cr,dm(R-44));i=dm(R-58);t=np.clip((Y-560)/900,0,1);t=t;cs=[hx(c) for c in('#4A2456','#8E2F5B','#D9503F','#F08A3C','#F7C35F')];n=(t*4.999).astype(int);b(np.stack(cs)[n],i)
    for j in range(1,5):b(cr,i*aa(4-np.abs(Y-560-j*180)))
    b('#FBE9B7',i*aa(250-np.hypot(X-cx,Y-1330)))
    def mesa(L,c,g=9):b(b.dk,grow(poly(L),g)*i);b(c,poly(L)*i)
    mesa([(200,1480),(300,1310),(420,1290),(440,1190),(700,1180),(730,1290),(860,1340),(980,1480)],'#7A2E47');mesa([(1450,1480),(1540,1380),(1600,1370),(1620,1230),(1840,1240),(1860,1350),(2010,1380),(2200,1480)],'#7A2E47')
    for L in([(440,1190),(560,1186),(520,1300),(430,1480),(300,1480),(420,1290)],[(1620,1230),(1720,1235),(1690,1360),(1640,1480),(1560,1480),(1600,1370)]):b('#A8434A',poly(L)*i)
    b(b.dk,i*aa(Y-1470));b('#B9502F',i*aa(Y-1480));r=np.random.default_rng(5)
    for _ in range(90):
        y=r.uniform(1500,2280);x=r.uniform(300,2100);l=(y-1450)*.14+10;b('#8C3727',blade(np.c_[np.linspace(x,x+l,8),np.full(8,y)],4+(y-1480)*.012)*i)
    b(b.dk,i*poly([(1178,1480),(1222,1480),(2030,2400),(370,2400)]));b('#3A2A2B',i*poly([(1182,1482),(1218,1482),(1960,2400),(440,2400)]))
    yy=1490.
    while yy<2300:
        h=(yy-1465)*.34+5;w0=(yy-1470)*.030+1.5;w1=(yy+h-1470)*.030+1.5;b(ko2,i*poly([(cx-w0,yy),(cx+w0,yy),(cx+w1,yy+h),(cx-w1,yy+h)]));yy+=h*1.95
    # kaktüs
    for x0,y0,k in((560,1990,1.),(1800,1880,.78)):
        c=blade([(x0,y0+i_*-3.6*k) for i_ in range(120)],78*k,None,D1);c=np.maximum(c,blade(bez([(x0,y0-150*k),(x0-150*k,y0-140*k),(x0-150*k,y0-190*k),(x0-150*k,y0-310*k)],60),50*k,None,D1));c=np.maximum(c,blade(bez([(x0,y0-210*k),(x0+140*k,y0-200*k),(x0+140*k,y0-250*k),(x0+140*k,y0-370*k)],60),50*k,None,D1));b(b.dk,grow(c,11)*i);b('#2F6B57',c*i);b('#5FA082',c*i*(1-np.roll(grow(c,-4),(3,int(16*k)),(0,1))))
    t=put(text('ZAEE','alfa-slab-one',900,.0),cx,905,1900,430);t=kav(t,905,90,950);e=np.zeros((H,W),'f4')
    for j in range(0,40,3):e=np.maximum(e,np.roll(t,(j,0),(0,1)))
    b.p(b.dk,grow(e,30));b(ko,grow(e,13));b(b.dk,grow(t,5));b(cr,t)
    y0=2260;ban=aa(112-np.abs(Y-y0))*aa(830-np.abs(X-cx)+.42*np.abs(Y-y0)*-1);b.p(cr,ban,16);b('#8E2F5B',ban*aa(97-np.abs(Y-y0))*aa(808-np.abs(X-cx)-.42*np.abs(Y-y0)));b(cr,put(text('HIGHWAY','bowlby-one',900,.16),cx,y0,1230,118));return eski(b.C,b.al,741)
# 87 ZAEETORQUE: beyaz yazılı yarış lastiği
def torque():
    cx,cy=1200,1480;b=B('#0A0A0B');q=np.hypot(X-cx,Y-cy);th=np.arctan2(Y-cy,X-cx);cr='#F1EADB'
    L=1+.30*np.cos(th+2.2)+.10*noise(5,761,2);r0=1030+16*np.sign(np.sin(th*64));ty=aa(r0-q);b.al=np.maximum(b.al,ty);prof=.105+.05*np.cos((q-820)/210*1.5)+.05*np.exp(-((q-985)/22)**2)+.06*np.exp(-((q-640)/14)**2);c=(np.array([1.,.98,.97],'f4')*((prof+.03*(q>985))*L)[...,None]).clip(0,1);b(c,ty);b('#050505',ty*aa(np.sin(th*64)*12)*aa(q-985)*.8)
    for r in(955,668):b('#050505',aa(5-np.abs(q-r)));b('#4A4848',aa(2.5-np.abs(q-r-7)))
    z=np.maximum(arc('ZAEE','bowlby-one',cx,cy,812,232,1.55,.04),arc('TORQUE','bowlby-one',cx,cy,812,200,1.85,.07,True));b('#000000',np.roll(grow(z,5),(7,5),(0,1))*.7);b(cr,z);b('#C9C0AC',z*(1-np.roll(z,(-9,-7),(0,1))))
    for s in(-1,1):
        for k in(-1,0,1):b('#D8402A',ty*blade([(cx+s*812-90,cy+k*62-8*0),(cx+s*812+90,cy+k*62)],26,None,D1))
    # jant
    ri=aa(620-q);b('#050505',ri);lit=lambda f_,s:hx('#C98A2C')*(.55+.75*np.clip(f_,0,1.4))[...,None]*s
    lip=ri*aa(q-535);b((hx('#E7E3DA')*(.42+.62*np.clip(.5+.5*np.cos(th*2+1.1)+.3*np.cos(th*5),0,1.3))[...,None]).clip(0,1),lip);b('#050505',aa(6-np.abs(q-535)));b('#171310',aa(529-q))
    JS=[]
    for k in range(5):
        a=-np.pi/2+k*2*np.pi/5;u=(X-cx)*np.cos(a)+(Y-cy)*np.sin(a);v=-(X-cx)*np.sin(a)+(Y-cy)*np.cos(a);w=78+62*np.clip((u-150)/390,0,1)**1.6+70*np.exp(-np.clip(u-110,0,None)/60);sp_=aa(w-np.abs(v))*aa(u-60)*aa(531-q);sh=.62+.45*np.cos(a+2.2)*np.sign(v)*0+.30*np.where(v*np.cos(a+np.pi/2+2.2)>0,1,-1)*sm(np.abs(v)/w,.35,.6);JS.append((sp_,sh,u,v,w));
    for J in JS:b(b.dk,grow(J[0],9)*aa(531-q))
    for sp_,sh,u,v,w in JS:b(lit(sh,1.),sp_);b('#F4CE7E',sp_*aa(u-190)*aa(4-np.abs(np.abs(v)-w*.48))*.8)
    b(b.dk,aa(158-q));b(lit(.62+.35*np.cos(th+2.2),1.),aa(146-q));
    for k in range(5):
        a=-np.pi/2+(k+.5)*2*np.pi/5;d=np.hypot(X-cx-108*np.cos(a),Y-cy-108*np.sin(a));b(b.dk,aa(23-d));b('#D9D4C8',aa(16-d))
    b(b.dk,aa(76-q));b('#D8402A',aa(68-q));b(cr,put(text('Z','bowlby-one',900),cx,cy,74,72))
    return over(black(763,'#0C0C0E',.13)+.05*np.exp(-(q/1300)**4)[...,None],b.C,b.al)
if __name__=='__main__':
    for k in sys.argv[1:]:save(globals()[k](),k)
