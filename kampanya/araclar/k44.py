from katalog import *
import cv2
cv2.setNumThreads(2)
BD='Beden: S, M, L, XL'
def yz(t,fn,w,y,x=1000,ax=None):      # duvara buyuk yazi
    def g(d,im):
        s=100*w/F(fn,100,ax).getlength(t);d.text((x,y),t,font=F(fn,s,ax),fill=255,anchor='ms')
    return g
def serit(d,im):
    for i in range(2): d.polygon([(0,1500+i*230),(W,950+i*230),(W,1080+i*230),(0,1630+i*230)],fill=255)
def kavis(d,im):
    for a,b in((120,300),(1880,1700)): d.polygon([(a,560),(b,560)]+[(b+(1 if a<500 else -1)*int(190*np.sin((y-560)/1700*np.pi)),y) for y in range(560,2261,20)]+[(a,2260)],fill=255)
def panel(d,im): d.rounded_rectangle((250,700,1750,2700),50,fill=255)
def daire(d,im): d.ellipse((180,640,1820,2280),fill=255)
def kare_(d,im): d.rectangle((230,740,1000,2560),fill=255)
def baklava(d,im): d.polygon([(1000,560),(1880,1500),(1000,2440),(120,1500)],fill=255)
def kemer(d,im): d.pieslice((250,620,1750,2120),180,360,fill=255);d.rectangle((250,1370,1750,2900),fill=255)
def cizgi(d,im):
    for i in range(12): d.rectangle((90+i*160,560,90+i*160+44,2900),fill=255)
def yildiz(d,im):
    from k60 import g;g(d,im)
def kavis2(d,im):
    d.arc((-300,700,2300,2700),180,360,fill=255,width=70)
P={}
def ekle(ad,tur,foto,detay,kirp,ton,**k): P[ad]=dict(tur=tur,foto=foto,detay=detay,kirp=kirp,ton=ton,gton=tuple(int(v*.905) for v in ton),beden=BD,**k)
def N(b,t): return {'nbas':b,'not':t}
KUM,GRI,MAVI,YES,LILA,TAS=(206,196,180),(186,188,190),(168,181,198),(178,188,174),(192,186,202),(160,155,148)
D='duvar'
ekle('019-kapusonlu-puffer_cam-yesili',D,'19/06','19/08',(.1,.12,.8),(212,203,186),baslik=basl('Syne',['Kapüşonlu Oversize','Premium Puffer Mont'],[],1240,130),grafik=cizgi,**N('Soğuğa hazır','Rüzgâra karşı koruyucu dış yüzey, ısı tutan dolgu. Yüksek yaka ve sabit kapüşon.'))
ekle('021-h-baskili_beyaz',D,'21/03','21/04',(.14,.12,.72),(158,162,166),baslik=basl('BigShouldersDisplay','H BASKILI',['OVERSIZE TİŞÖRT'],900,300,[800],[700],130),grafik=yz('H','Anton-Regular',1250,2500),**N('Küçük H, büyük sırt','Önde küçük H, sırtta HRDSTNWYRK Manhattan yazısı. %100 pamuk, yumuşak kumaş.'))
ekle('026-hrs-tasli_siyah',D,'26/01','26/00',(.42,.22,.42),KUM,baslik=basl('Shrikhand','HRS Taşlı',['Oversize Premium Tişört'],860,240,None,None,92),grafik=daire,**N('Işıkla çıkan yazı','Siyah kumaşta siyah taşlar. %100 pamuk, ağır gramajlı premium kumaş.'))
fb=basl('Michroma-Regular',['FROM THE','FUTURE'],['Parçalı Baskılı Oversize Tişört'],760,150,None,None,54)
ekle('027-from-the-future_siyah',D,'27/05','27/07',(.12,.02,.78),MAVI,baslik=fb,grafik=kavis,**N('Gelecekten','Beyaz paneller omuzdan yana kavisle iniyor. %100 premium pamuk, formunu koruyan kumaş.'))
ekle('027-from-the-future_beyaz','boy','27/17','27/13',(.18,.14,.66),(186,180,196),baslik=fb,grafik=kavis,**N('Gelecekten','Siyah paneller omuzdan yana kavisle iniyor. %100 premium pamuk, formunu koruyan kumaş.'))
ekle('032-keten-gomlek_bordo','boy','32/52','32/51',(.3,.17,.42),(205,186,178),baslik=basl('BodoniModa',['Oversize','Keten Gömlek'],[],1000,175),grafik=kemer,**N('Yumuşak keten','Yumuşak dokulu keten karışımı. Hafif, nefes alıyor, dört mevsim giyiliyor.'))
ekle('035-cherry_beyaz',D,'35/05','35/04',(.28,.2,.44),(206,178,174),baslik=basl('Shrikhand','Cherry',['Baskılı Oversize Tişört'],760,270,None,None,92),grafik=lambda d,im:(d.ellipse((60,1300,1060,2300),fill=255),d.ellipse((960,1300,1960,2300),fill=255),d.arc((500,560,1700,2100),190,262,fill=255,width=36),d.arc((-300,560,1480,2000),278,350,fill=255,width=36)),**N('İki kiraz','Önde küçük, sırtta büyük kiraz baskısı. %100 premium pamuk.'))
hb=basl('InterDisplay-Black' if 0 else 'Bricolage','HS Basic',['Oversize Premium','Basic Tişört'],900,230,None,None,96)
ekle('036-hs-basic_siyah',D,'36/00','36/01',(.3,.06,.5),(200,195,188),baslik=hb,grafik=kare_,**N('Az, öz','Baskı yok, kalıp var. %100 premium pamuk, çift dikiş, ribana yaka.'))
ekle('036-hs-basic_beyaz',D,'36/03','36/05',(.3,.08,.5),(150,152,156),baslik=hb,grafik=kare_,**N('Az, öz','Baskı yok, kalıp var. %100 premium pamuk, çift dikiş, ribana yaka.'))
kb=basl('PirataOne','Taşlı Köpekli',['Oversize Premium Tişört'],1000,250,None,None,110)
ekle('037-tasli-kopekli_beyaz',D,'37/00','37/04',(.08,.16,.84),(150,146,144),baslik=kb,grafik=lambda d,im:[d.polygon([(x,2700),(x+90,900-abs(1-i)*-160),(x+300,1300),(x+510,900-abs(1-i)*-160),(x+600,2700)],fill=255) for i,x in enumerate((40,700,1360))],**N('Üç bekçi','Sırtta taşla işlenmiş üç köpek, göğüste HRDSTN yazısı. %100 premium pamuk.'))
ekle('037-tasli-kopekli_siyah',D,'37/05','37/07',(.24,.3,.52),(196,186,172),baslik=kb,grafik=P['037-tasli-kopekli_beyaz']['grafik'],**N('Üç bekçi','Siyah üstüne siyah taş: ışık vurunca parlıyor. %100 premium pamuk.'))
sb=basl('Unbounded','STILLGOOD',['Şeritli Baskılı','Oversize Tişört'],1120,170,[900],[600],72)
sn=lambda r:N('Hâlâ iyi',f'Göğüste Stillgood grafiği, omuzdan kola inen {r} şeritler. %100 pamuk.')
ekle('039-stillgood_gumus-gri',D,'39/00','39/02',(.06,.18,.8),(170,176,186),baslik=sb,grafik=serit,**sn('siyah'))
ekle('039-stillgood_siyah',D,'39/10','39/12',(.06,.18,.8),(204,198,188),baslik=sb,grafik=serit,**sn('beyaz'))
ekle('039-stillgood_beyaz',D,'39/05','39/07',(.06,.18,.8),(140,154,176),baslik=sb,grafik=serit,**sn('siyah'))
ekle('039-stillgood_kobalt-mavi',D,'39/15','39/18',(.06,.18,.8),(200,192,176),baslik=sb,grafik=serit,**sn('beyaz'))
rb=basl('Graduate','KEEP READY',['Baskılı Oversize Tişört'],1160,190,None,None,82)
ekle('040-keep-ready_beyaz',D,'40/00','40/04',(.14,.0,.76),(166,60,52) if 0 else (168,150,140),baslik=rb,grafik=yz('K','Graduate',1500,2500),**N('Hep hazır','Çizgili V yaka, göğüste kolej harfleri. Pamuk ağırlıklı premium kumaş.'))
ekle('040-keep-ready_siyah',D,'40/07','40/10',(.22,.16,.56),(208,198,178),baslik=rb,grafik=yz('K','Graduate',1500,2500),**N('Hep hazır','Çizgili V yaka, göğüste kolej harfleri. Pamuk ağırlıklı premium kumaş.'))
qb=basl('Parisienne','Quiet Place',[],1000,290)
qb[-1]=qb[-1][:3]+(74,);qb+=[('Baskılı Oversize Premium',F('Inter-SemiBold',62),0,28),('Polo Yaka',F('Inter-SemiBold',62),0,58)]
qn=N('Sessiz bir yer','Göğüste el yazısı gibi akan baskı. Tok ve nefes alan premium pamuk, düğmesiz polo yaka.')
ekle('041-quiet-place_cam-yesili',D,'41/10','41/14',(.1,.04,.8),(196,200,182),baslik=qb,grafik=baklava,**qn)
ekle('041-quiet-place_siyah',D,'41/00','41/00',(.3,.24,.4),(202,194,184),baslik=qb,grafik=baklava,**qn)
ekle('041-quiet-place_beyaz','boy','41/19','41/18',(.06,.12,.86),(164,176,192),baslik=qb,grafik=baklava,**qn)
ekle('041-quiet-place_kobalt-mavi',D,'41/06','41/06',(.3,.24,.4),(184,190,204),baslik=qb,grafik=baklava,**qn)
nb=basl('Anton-Regular','98 BASKILI',['OVERSIZE TİŞÖRT'],900,260,None,None,120)
ekle('042-98_siyah',D,'42/00','42/01',(.32,.2,.44),(204,192,184),baslik=nb,grafik=yz('98','Graduate',1900,2300),**N('Gülün gölgesi','Sırtta çatlak dokulu 98, arkasında bir gül. Göğüste küçük 98. Premium pamuklu kumaş.'))
ekle('042-98_beyaz',D,'42/04','42/05',(.32,.2,.44),(158,152,156),baslik=nb,grafik=yz('98','Graduate',1900,2300),**N('Gülün gölgesi','Sırtta çatlak dokulu 98, arkasında bir gül. Göğüste küçük 98. Premium pamuklu kumaş.'))
gb=basl('Graduate','85 BASKILI',['Oversize Premium Forma'],1040,200,None,None,82)
ekle('044-85-forma_siyah','boy','44/05','44/02',(.12,.12,.8),(198,192,184),baslik=gb,grafik=yz('85','Graduate',1700,1900),**N('Forma no. 85','V yaka, kolda çift şerit, önde büyük 85. Esnek ve nefes alan spor kumaşı.'))
ekle('044-85-forma_beyaz','boy','44/11','44/09',(.12,.12,.8),(160,172,190),baslik=gb,grafik=yz('85','Graduate',1700,1900),**N('Forma no. 85','V yaka, kolda çift şerit, önde büyük 85. Esnek ve nefes alan spor kumaşı.'))
ekle('045-nakis-detay-zipp_siyah','boy','45/03','45/01',(.3,.1,.44),(198,190,180),baslik=basl('Bricolage',['Nakış Detay','Mevsimlik'],['Oversize Zipp Hoodie'],760,150,None,None,88),grafik=kemer,**N('Dört mevsim','Üç iplik, şardonsuz kumaş; serin havaya göre. Göğüste ince bir nakış.'))
lb=basl('BigShouldersDisplay','SPORTS LEAGUE',['BASKILI PARÇALI OVERSIZE TİŞÖRT'],1160,230,[900],[700],92)
ln=N('Saha kenarı','Omuzdan yana inen kontrast paneller, göğüste futbol arması. %100 pamuk.')
ekle('046-sports-league_gumus-gri','boy','46/07','46/01',(.1,.05,.86),(182,190,180),baslik=lb,grafik=kavis,**ln)
ekle('046-sports-league_siyah','boy','46/16','46/10',(.26,.17,.5),(204,196,184),baslik=lb,grafik=kavis,**ln)
ekle('046-sports-league_krem',D,'46/19','46/21',(.05,.1,.86),(150,164,186),baslik=lb,grafik=kavis,**ln)
ekle('046-sports-league_kobalt-mavi',D,'46/23','46/25',(.05,.1,.86),(206,198,180),baslik=lb,grafik=kavis,**ln)
ekle('047-deri-ceket_siyah',D,'47/00','47/01',(.2,.08,.6),(188,180,172),baslik=basl('BodoniModa',['Yazlık Oversize','Vintage İnce','Deri Ceket'],[],900,135),grafik=panel,**N('Yaz akşamı','İnce ve esnek deri dokusu, vintage efekt. Astarsız ve hafif, akşam serinliği için.'))
zb=basl('Anton-Regular','ZAEE NAKIŞLI',['OVERSIZE PREMIUM TİŞÖRT'],1080,230,None,None,96)
ekle('049-zaee-nakisli_siyah','boy','49/07','49/02',(.12,.18,.76),(196,190,184),baslik=zb,grafik=yz('ZAEE','Anton-Regular',1900,2050),**N('İmza göğüste','Küçük ZAEE nakışı. %100 pamuk, yumuşak ve nefes alan premium kumaş.'))
ekle('049-zaee-nakisli_beyaz','boy','49/15','49/10',(.12,.22,.76),(158,166,176),baslik=zb,grafik=yz('ZAEE','Anton-Regular',1900,2050),**N('İmza göğüste','Küçük ZAEE nakışı. %100 pamuk, yumuşak ve nefes alan premium kumaş.'))
yb=basl('Unbounded','Star Nakışlı',['Oversize Tişört'],1100,150,[800],[600],80)
yn=N('Tek yıldız','Göğüste ince işçilikli yıldız nakışı. %100 pamuk, yumuşak ve nefes alan kumaş.')
ekle('051-star-nakisli_beyaz','boy','51/05','51/01',(.08,.2,.78),(154,164,182),baslik=yb,grafik=yildiz,**yn)
ekle('051-star-nakisli_siyah','boy','51/11','51/13',(.08,.2,.78),(204,190,170),baslik=yb,grafik=yildiz,**yn)
kt=basl('BodoniModa',['Premium','Keten Şort'],[],690,150);kn=N('Doğal keten','%100 doğal keten. Hafif, nefes alıyor, sıcak günde ferah tutuyor.')
ekle('052-keten-sort_siyah','dis','52/04','52/00',(.22,.02,.6),GRI,baslik=kt,**kn)
ekle('052-keten-sort_bugday','dis','52/09','52/05',(.2,.13,.6),GRI,baslik=kt,**kn)
ekle('052-keten-sort_koyu-kahverengi','dis','52/14','52/10',(.2,.1,.6),GRI,baslik=kt,**kn)
ekle('052-keten-sort_kobalt-mavi','dis','52/18','52/15',(.2,.1,.6),GRI,baslik=kt,**kn)
bb=basl('Syne','Biye Geçişli',['Oversize Premium Tişört'],1060,170,None,None,78)
bn=N('Koldan kola','İnce biye göğsün üstünden koldan kola geçiyor. %100 pamuk premium kumaş.')
ekle('054-biye-gecisli_siyah','boy','54/02','54/00',(.2,.13,.62),(190,196,188),baslik=bb,grafik=kavis2,**bn)
ekle('054-biye-gecisli_beyaz','boy','54/09','54/06',(.2,.13,.62),(166,160,176),baslik=bb,grafik=kavis2,**bn)
nk=basl('Gloock','Nakışlı',['Oversize Premium Tişört'],760,240,None,None,88)
nn=N('Omuzda bir dal','Omuzdan göğse uzanan yaprak nakışı. %100 pamuk premium kumaş.')
ekle('055-nakisli_beyaz',D,'55/00','55/01',(.05,.05,.92),(170,158,150),baslik=nk,grafik=daire,**nn)
ekle('055-nakisli_siyah',D,'55/05','55/06',(.05,.05,.92),(190,196,204),baslik=nk,grafik=daire,**nn)
AY=json.load(open('ayar44.json')) if __import__('os').path.exists('ayar44.json') else {}
def yap(k):
    c=dict(P[k]);t=c.pop('tur');a=AY.get(k,{});t=a.get('tur',t);c.update(a)
    try: {'duvar':duvar,'boy':kare,'dis':dis,'boydan':boydan,'dism':dism}[t](c,f'k44/{k}.jpg');return k
    except Exception as e: import traceback;return k+' HATA '+traceback.format_exc()[-400:]
if __name__=='__main__':
    from multiprocessing import Pool;import os;os.makedirs('k44',exist_ok=True)
    q=sys.argv[1:];J=[k for k in P if not q or any(k.startswith(x) for x in q)]
    with Pool(4) as p:
        for r in p.imap_unordered(yap,J):
            if 'HATA' in r: print(r)
    print(len(J))
