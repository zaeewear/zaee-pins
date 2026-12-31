# konsept 1 çizim kâğıtları: 2M taşlı zip ve Cherry tişört
import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
def koy(z,S,i,w_,x,y,b1,b2,sd):
    a,m,L,R=hazir(S,i,w_,3,seed=sd);m=np.uint8(nd.binary_fill_holes(m));L,R=bolge(a,m,3,seed=sd);t=np.uint8(255*(np.clip(a/255.,0,1)**.5*.66+.30));h_,ww=m.shape
    z.gecis(t,m,L,R,x,y,b1=b1,b2=b2,eg_=.10,seed=sd);z.F[y:y+h_,x:x+ww,:3]=a/255.;print(i,m.shape);return h_
def son(z,n,q):z.leke();A,F_=z.bas();Image.fromarray(A).save(f'tex/{n}.png');Image.fromarray(F_).save(f'tex/{n}f.png');Image.fromarray(A).resize((880,int(880*A.shape[0]/A.shape[1]))).save(q)
def k74():
    S='2m-motive-tasli-oversize-zip-hoodie';W,H=3350,2700;z=Kagit(W,H,seed=741)
    koy(z,S,2,1900,170,520,.22,.40,21)
    for j,i in enumerate((3,4,6)):koy(z,S,i,560,2600,430+j*690,.0,.02,30+j)
    z.yazi('2M taşlı zip',150,95,250,rot=2,kal=700,koyu=1);z.cizgi([(160,400),(700,385),(1250,352)],6,.95,tek=2);z.logo(lg,2790,130,400)
    z.yazi('yıldız taşları\ntek tek dizili',1960,470,112,rot=2);z.cizgi([(2300,740),(2400,800),(2570,770)],5,.8,ok=True)
    z.yazi('sırtı baştan\nbaşa yıldız',2080,1330,112,rot=-1);z.cizgi([(2060,1420),(2000,1430),(1900,1410)],5,.8,ok=True)
    z.yazi('yarasa gibi\ngeniş kol',1990,2150,112,rot=-2) if 0 else z.yazi('kol bol,\nmanşet dar',2060,2170,112,rot=-2);z.cizgi([(2050,2230),(1990,2240),(1950,2200)],5,.8,ok=True)
    son(z,'k74','p2.jpg')
def k75():
    S='cherry-tasli-oversize-tisort';W,H=2700,3350;z=Kagit(W,H,seed=752)
    koy(z,S,0,1760,240,820,.34,.52,41);koy(z,S,3,880,1690,2380,.0,.02,42)
    z.yazi('cherry tişört',150,110,250,rot=-2,kal=700,koyu=1);z.cizgi([(160,440),(700,400),(1250,372)],6,.95,tek=2);z.logo(lg,2150,170,390)
    z.yazi('kol geniş',2130,1130,112,rot=2);z.cizgi([(2210,1290),(2200,1400),(2020,1540)],5,.8,ok=True)
    z.yazi('düşük omuz',90,760,112,rot=-2);z.cizgi([(330,900),(380,990),(520,1090)],5,.8,ok=True)
    z.yazi('yaprak yeşil,\nkiraz kırmızı',480,2830,120,rot=-3);z.cizgi([(1220,2930),(1420,2920),(1680,2860)],5,.8,ok=True)
    son(z,'k75','p3.jpg')
{'74':k74,'75':k75}[sys.argv[1]]()
