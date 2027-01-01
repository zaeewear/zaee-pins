exec(open('plc.py').read().split("if __name__=='__main__'")[0])
from scipy import ndimage as nd
import kagit as _k
_eski=_k.urunmaske
def _m(a,*q,**k):
    v=(255-a.min(2).astype(int))
    if np.median(v[:20])>0:return _eski(a,*q,**k)
    f=cv2.morphologyEx(np.uint8(v>3),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8));n,l,st,_=cv2.connectedComponentsWithStats(f);return np.uint8(nd.binary_fill_holes(l==1+st[1:,4].argmax()))
_k.urunmaske=_m
if hasattr(plb,'urunmaske'):plb.urunmaske=_m
T='star-tasli-oversize-tisort';G='legends-baskili-oversize-gomlek';FL4=FL
def u1():
    z=yeni(W,H,41);urun(z,T,100,1500,1750,480);bas(z,'star taşlı tişört',1350);z.logo(lg,2960,150,400,1.);yaz(z,'yıldızlar\ntaş işleme',180,820,150,-1);ok(z,[(720,960),(860,1000),(1090,960)]);yaz(z,'kolda da\nyıldız',2740,720,150,1);ok(z,[(2720,860),(2640,960),(2540,1080)]);yaz(z,'kol dirsekte\nbitiyor',2700,1560,140,1);ok(z,[(2690,1620),(2620,1600),(2540,1500)]);kay(z,'i4a')
def u2():
    z=yeni(W,H,42);bas(z,'beyazı',650);z.logo(lg,2960,150,400,1.)
    for i,(c,n) in enumerate((((24,24,27),'siyah'),((240,240,238),'beyaz'),((190,193,200),'gümüş taş'))):z.boya(2050,560+i*320,420,210,c,4+i);yaz(z,n,2600,590+i*320,150)
    yaz(z,'iki kumaşta da\naynı gümüş taş',2050,1680,170,-2);kay(z,'i4b');c=kirp(T,7,(.05,.27,.95,.93),1560);print(c.size);yapis('i4b',c.crop((0,0,1560,min(c.height,1700))),260,540)
def u3():
    z=yeni(H,W,43);bas(z,'yıldız yakın',950);z.logo(lg,1930,150,400,1.);yaz(z,'taşlar sık dizili',230,2650,170,-1);yaz(z,'yıldızın içi dolu',230,2900,170,-1);kay(z,'i4c');c=kirp(T,3,(.03,.0,.97,.50),1980);print(c.size);yapis('i4c',c.crop((0,0,1980,min(c.height,1950))),250,560)
def u4():
    z=yeni(H,W,44);urun(z,FL,0,820,1080,1560);urun(z,T,100,1120,1080,520);bas(z,'siyah takım',900);z.logo(lg,1930,150,400,1.);yaz(z,'bol paça\nFlash eşofman',1620,2420,160,1);ok(z,[(1680,2400),(1620,2330),(1500,2290)]);kay(z,'i4d')
def f1():
    z=yeni(W,H,51);urun(z,G,102,1120,1060,560);urun(z,G,103,1060,2250,580);bas(z,'legends gömlek',1300);z.logo(lg,2960,150,400,1.);yaz(z,'sırt',960,2040,170,-1);yaz(z,'ön',2200,2040,170,-1);yaz(z,'cepte küçük\nLegends',2880,620,130,1);ok(z,[(2960,880),(2900,1000),(2730,1060)]);kay(z,'j4a')
def f2():
    z=yeni(W,H,52);urun(z,G,110,1180,1000,520);bas(z,'beyazı',650);z.logo(lg,2960,150,400,1.)
    for i,(c,n) in enumerate((((24,24,27),'siyah'),((240,240,238),'beyaz'),((190,20,30),'kırmızı baskı'))):z.boya(2050,560+i*320,420,210,c,14+i);yaz(z,n,2600,590+i*320,150)
    yaz(z,'beyazda baskı\nkırmızı',2050,1680,170,-2);kay(z,'j4b')
def f3():
    z=yeni(H,W,53);bas(z,'sırt baskısı',1000);z.logo(lg,1930,150,400,1.);yaz(z,'üstte kavisli yazı',230,2450,170,-1);yaz(z,'ortada el yazısı satır',230,2700,170,-1);kay(z,'j4c');c=kirp(G,10,(.20,.34,.80,.66),1980);print(c.size);yapis('j4c',c.crop((0,0,1980,min(c.height,1780))),250,560)
def f4():
    z=yeni(H,W,54);bas(z,'cep yakın',850);z.logo(lg,1930,150,400,1.);yaz(z,'tek göğüs cebi',230,2650,170,-1);yaz(z,'yazı cebin üstünde',230,2900,170,-1);kay(z,'j4d');c=kirp(G,5,(.48,.34,.78,.56),1980);print(c.size);yapis('j4d',c.crop((0,0,1980,min(c.height,1950))),250,560)
k=sys.argv[1];[f() for f in {'i':(u1,u2,u3,u4),'j':(f1,f2,f3,f4)}[k]]
if k=='i':tablet_('i4t','Star taşlı oversize tişört',T,0,(.28,.34,.72,.66),'taş yıldızlar, yakından')
else:tablet_('j4t','Legends baskılı gömlek',G,2,(.20,.34,.80,.66),'sırt baskısı, yakından')
O=Image.new('RGB',(2010,1300),(90,90,90))
for n,x,y,w in((k+'4a',0,0,660),(k+'4b',670,0,660),(k+'4t',1340,0,660),(k+'4c',0,480,560),(k+'4d',670,480,560)):q=Image.open(f'tex/{n}.png').convert('RGB');q=q.resize((w,int(q.height*w/q.width)),3);O.paste(q,(x,y))
O.save(f'plc_{k}.jpg')
