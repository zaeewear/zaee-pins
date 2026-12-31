import k44;from k44 import *
P.clear()
B='boydan'
def zip_(d,im):
    d.rectangle((1625,800,1655,2500),fill=255)
    for i in range(38): y=812+i*44;d.rectangle((1540 if i%2 else 1655,y,1625 if i%2 else 1740,y+24),fill=255)
def gunes(d,im):
    cx,cy=1000,1250
    for i in range(24):
        a=i*np.pi/12;r=980 if i%2 else 700;p=.035;d.polygon([(cx,cy),(cx+r*.55*np.cos(a-p*2),cy+r*.55*np.sin(a-p*2)),(cx+r*np.cos(a),cy+r*np.sin(a)),(cx+r*.55*np.cos(a+p*2),cy+r*.55*np.sin(a+p*2))],fill=255)
def batis(d,im):
    d.pieslice((250,640,1750,2140),180,360,fill=255)
    for i in range(6): d.rectangle((250+i*50,1440+i*105,1750-i*50,1500+i*105-i*7),fill=255)
zb=basl('Syne',['Oversize Basic','Zip Hoodie'],['Kışlık Kumaş'],1000,170,None,None,84)
zn=N('Kışa hazır','Kalın 3 iplik, şardonlu kumaş. İçi yumuşak, dışı tok; sıcak tutuyor.')
Z='077-basic-zip-hoodie_'
ekle(Z+'siyah',B,'77/01','77/02',(.0,.1,.8),(196,188,176),baslik=zb,grafik=zip_,**zn)
for r,n,d,k,t in [('gumus-gri','04','77/05',(.0,.2,.8),(150,160,176)),('bordo','07','77/07',(.34,.2,.38),(206,186,176)),('gece-mavi','09','77/09',(.34,.2,.38),(176,190,204)),('baby-blue','10','77/12',(.0,.2,.8),(214,204,190)),('beyaz','13','77/13',(.34,.2,.38),(150,158,150)),('mavi','15','77/15',(.34,.2,.38),(208,198,178)),('fume','17','77/18',(.1,.2,.8),(188,180,190))]:
    ekle(Z+r,D,'77/'+n,d,k,t,baslik=zb,grafik=zip_,**zn)
wb_=basl('Graduate','WESTERN',['Oversize Triko Kazak'],1000,220,None,None,88)
wn=N('Kolda 23','Göğüste kavisli Western yazısı, kollarda 23. Yumuşak ve sıcak tutan premium triko.')
wg=yz('23','Graduate',1700,1950);Q='083-western-triko_'
ekle(Q+'siyah',B,'83/00','83/01',(.1,.18,.5),(200,186,170),baslik=wb_,grafik=wg,cok=True,cx=880,bas_y=760,ayak=2700,**wn)
ekle(Q+'bordo',B,'83/05','83/04',(.18,.3,.62),(206,190,182),baslik=wb_,grafik=wg,**wn)
ekle(Q+'gece-mavi',D,'83/08','83/09',(.1,.42,.8),(170,186,206),baslik=wb_,grafik=wg,**wn)
ekle(Q+'gumus-gri',D,'83/12','83/14',(.1,.3,.8),(186,170,160),baslik=wb_,grafik=wg,**wn)
ekle(Q+'sutlu-kahve',D,'83/15','83/18',(.05,.3,.9),(150,160,148),baslik=wb_,grafik=wg,**wn)
ab=basl('BigShouldersDisplay','AGE BASKILI',['OVERSIZE HOODIE'],1000,270,[900],[700],130)
an=N('Kendi çağın','Göğüste kontrast çerçeveli AGE harfleri. Yumuşak, pamuk karışımlı kumaş.')
ekle('087-age-hoodie_siyah',B,'87/01','87/00',(.24,.26,.52),(204,178,172),baslik=ab,grafik=yz('AGE','BigShouldersDisplay',1750,2050,1000,[900]),**an)
ekle('087-age-hoodie_gumus-gri',B,'87/06','87/08',(.0,.2,.8),(160,178,206),baslik=ab,grafik=yz('AGE','BigShouldersDisplay',1750,2050,1000,[900]),**an)
sb_=basl('Shrikhand','Sunset',['Baskılı Oversize Hoodie'],860,280,None,None,92)
sn_=N('Gün batımı','Göğüste Sunset Valley ve “Another day for happiness”. Pamuk karışımlı, geniş ön cepli.')
S_='089-sunset-hoodie_'
ekle(S_+'beyaz',B,'89/01','89/03',(.04,.22,.72),(226,178,146),baslik=sb_,grafik=batis,**sn_)
ekle(S_+'cikolata',B,'89/07','89/09',(.0,.26,.7),(222,196,160),baslik=sb_,grafik=batis,**sn_)
ekle(S_+'siyah',D,'89/12','89/14',(.0,.3,.7),(206,164,150),baslik=sb_,grafik=batis,**sn_)
cb=basl('PirataOne',['Taşlı Kanatlı'],['Oversize Zip Hoodie'],900,250,None,None,120)
cn=N('Sırtında kanat','Önde gotik harfler, sırtta taşlarla çizilmiş kanatlar. Fermuarlı, oversize kalıp.')
C_='098-tasli-kanatli_'
ekle(C_+'beyaz',"dism",'98/02','98/05',(.12,.2,.74),GRI,baslik=cb,**cn)
ekle(C_+'siyah',"dism",'98/10','98/12',(.12,.2,.74),GRI,baslik=cb,**cn)
ekle(C_+'baby-blue',"dism",'98/20','98/22',(.12,.2,.74),GRI,baslik=cb,cx=860,ayak=2560,**cn)
ekle(C_+'bordo',"dism",'98/24','98/28',(.12,.2,.74),GRI,baslik=cb,cx=860,ayak=2560,**cn)
db=basl('BodoniModa',['Nakışlı Özel Seri','Deri Ceket'],['Premium Oversize Unisex'],1080,170,None,None,74)
dn=N('Sırtında güneş','Sırtta özel seri güneş nakışı, önde ince işlemeler. Mat suni deri, ribana bilek.')
E_='099-nakisli-deri-ceket_'
ekle(E_+'koyu-kahverengi',D,'99/01','99/00',(.26,.2,.6),(204,188,166),baslik=db,grafik=gunes,**dn)
ekle(E_+'lacivert',B,'99/09','99/11',(.12,.28,.72),(170,182,200),baslik=db,grafik=gunes,cok=True,cx=800,bas_y=760,ayak=2640,**dn)
ekle(E_+'siyah',B,'99/22','99/21',(.15,.2,.82),(196,190,182),baslik=db,grafik=gunes,**dn)
ekle(E_+'bugday',D,'99/25','99/28',(.24,.2,.66),(172,160,146),baslik=db,grafik=gunes,**dn)
if __name__=='__main__':
    from multiprocessing import Pool
    q=sys.argv[1:];J=[k for k in P if not q or any(k.startswith(x) for x in q)]
    with Pool(4) as p:
        for r in p.imap_unordered(yap,J):
            if 'HATA' in r: print(r)
    print(len(J))
