import sys
from ust import *
import ust,gece
G=json.load(open(B+'yeni/G.json')); U=json.load(open(B+'yeni/u.json'))
TK='taştişört'; PN={'tis':'984247762254046103','zip':'984247762253757338','taş':'984247762254046104','ceket':'984247762253771720','es':'984247762253762109'}
b1=lambda s:[k for k in U if k.startswith(s)][0]
# slug, (site rengi, kare, etiket), (..), soru|None, ad, metin, etiketler, pano, zemin tonlari
W=lambda k,q,e=None:(k,q,e or k)
P2=[
('cherry-kiss',W('Siyah',0),W('Beyaz',0),None,'Cherry Kiss Taşlı Oversize Tişört','Dudak ve arasındaki kiraz taşlarla işlenmiş, tek grafik göğüste.','taşlıtişört','tis','pembe','kirmizi'),
('cherry-tasli',W('Siyah',0),W('Beyaz',0),None,'Cherry Taşlı Oversize Tişört','Yeşil yapraklı iki kiraz, parlak taşlarla. Kollar ve sırt boş.','taşlıtişört','tis','yesil','kirmizi'),
('diva-tasli',W('Siyah',0),W('Beyaz',0),None,'Diva Taşlı Oversize Tişört','Göğüste taşlarla yazılmış kıvrımlı bir Diva yazısı.','taşlıtişört','tis','duman','bebek'),
('inferno-tribal',W('Siyah',0),W('Beyaz',0),None,'Inferno Tribal Oversize Tişört','Tribal çizgiler önde iki yandan aşağı iniyor, ortası boş kalıyor.','tribal','tis','gri','duman'),
('hrdstudios-baskili',W('Siyah',1),W('Beyaz',1),None,'HrdStudios Baskılı Oversize Tişört','Sırtta kırmızı mavi HrdStudios baskısı ve altında ince yazılar. Önde küçük bir şerit var.','baskılıtişört','tis','kirmizi','mavi'),
('sneak-tasli',W('Siyah',0),W('Lacivert',0),None,'Sneak Taşlı Oversize Tişört','Gotik harfler, arasından geçen bir yılan. Taş işleme göğüste.','taşlıtişört','tis','duman','mavi'),
('sneak-tasli',W('Beyaz',0),W('Siyah',0),None,'Sneak Taşlı Oversize Tişört','Yılanlı Sneak yazısı beyazda ışıkla beliriyor, siyahta daha net.','taşlıtişört','tis','krem','gri'),
('star-arc',W('Siyah',0),W('Beyaz',0),None,'Star Arc Baskılı Oversize Tişört','Kırmızı yıldızlar göğüste bir kavis çiziyor, altında küçük bir yazı var.','baskılıtişört','tis','kirmizi','gri'),
('tasli-kanat',W('Siyah',7),W('Beyaz',0),None,'Taşlı Kanat Oversize Tişört','Omurga ve ondan açılan kanatlar, sırtın tamamında taş işleme.','taşlıtişört','tis','gri','duman'),
('tasli-kanat',W('Pembe',0),W('Lacivert',7),'Pembe taş mı,|lacivert taş mı?','Taşlı Kanat Oversize Tişört','Siyah tişörtün sırtında renkli taşlardan kanat ve omurga.','taşlıtişört','tis','pembe','mavi'),
('tasli-kanat',W('Pembe 02',0,'Pembe'),W('Mavi',0),'Pembe taş mı,|mavi taş mı?','Taşlı Kanat Oversize Tişört, Beyaz','Beyaz zeminde renkli taşlar. Sırtta kanat, önde ZAEESTUDIO yazısı.','taşlıtişört','tis','pembe','mavi'),
('tasli-kanat',W('Kırmızı',0),W('Koyu Kırmızı',0),'Siyahta mı,|beyazda mı?','Taşlı Kanat Oversize Tişört','Kanatlar iki tişörtte de kırmızı taş, değişen zemin.','taşlıtişört','tis','kirmizi','krem'),
('tribal-heart',W('Siyah',0),W('Beyaz',0),None,'Tribal Heart Taşlı Oversize Tişört','Kalbin çevresini saran tribal çizgiler, kırmızı taşlarla.','taşlıtişört','tis','kirmizi','bebek'),
('vnm-premium-tasli',W('Siyah',1),W('Beyaz',1),None,'VNM Taşlı Oversize Tişört','Büyük VNM amblemi bir yüzde, küçüğü diğerinde. İkisi de taş işleme.','taşlıtişört','tis','duman','gri'),
('vnm-premium-tasli',W('Pembe',1),W('Lacivert',1),'Pembe taş mı,|lacivert taş mı?','VNM Taşlı Oversize Tişört','Siyah tişört üzerinde geniş VNM kanatları, renkli taşlarla.','taşlıtişört','tis','pembe','mavi'),
('vnm-premium-tasli',W('Pembe 02',2,'Pembe'),W('Beyaz / Mavi',1,'Mavi'),'Pembe taş mı,|mavi taş mı?','VNM Taşlı Oversize Tişört, Beyaz','Beyaz tişörtte VNM amblemi, taşların rengi sana kalmış.','taşlıtişört','tis','bebek','baby'),
('zaee-culture-baskili',W('Siyah',6),W('Kırık Beyaz',6),None,'ZAEE Culture Baskılı Oversize Tişört','Zaee Culture yazısının ortasında pembe bir çiçek açıyor.','baskılıtişört','tis','pembe','krem'),
('zaee-culture-script',W('Siyah',0),W('Beyaz',0),None,'ZAEE Culture Script Oversize Tişört','El yazısı baskı yatay değil, göğsün yanından aşağı iniyor.','baskılıtişört','tis','mavi','gri'),
('zaee-studio-script',W('Siyah',0),W('Beyaz',0),None,'ZAEE Studio Script Oversize Tişört','Kahve tonlarında süslü ZAEESTUDIO yazısı, göğsü boydan geçiyor.','baskılıtişört','tis','kahve','krem'),
('zaeestudio-logo',W('Siyah',0),W('Beyaz',0),None,'Zaeestudio Logo Oversize Tişört','Kalın zaeestudio logosu ve üzerinde küçük bir yıldız.','baskılıtişört','tis','gri','duman'),
('script-baskili-raglan',W('Siyah',2),W('Saks Mavi',2),None,'Script Baskılı Raglan Uzun Kollu Tişört','Beyaz gövde, renkli raglan kol. Kollarda boydan el yazısı var.','uzunkollutişört','tis','gri','mavi'),
('script-baskili-raglan',W('Pembe',2),W('Bordo',2),None,'Script Baskılı Raglan Uzun Kollu Tişört','Kol ve yaka aynı renk, gövde beyaz. Yazı omuzdan bileğe iniyor.','uzunkollutişört','tis','pembe','kirmizi'),
('on-siparis-kamuflaj',W('Siyah',1),W('Beyaz',1),None,'Kamuflaj Kollu Uzun Kollu Tişört','Düz gövdeye kamuflaj desenli raglan kollar.','kamuflaj','tis','haki','krem'),
('on-siparis-brush',W('Siyah',0),W('Bordo',0),None,'Brush Script Baskılı Oversize Hoodie','Yıkamalı kumaş, tek kolda fırça yazısı, cep kenarlarında metal detaylar.','hoodie','zip','duman','kirmizi'),
('on-siparis-brush',W('Lacivert',0),W('Siyah',0),None,'Brush Script Baskılı Oversize Hoodie','Göğüste küçük bir yıldız, kolda büyük bir yazı. Dikiş yerleri yıkamayla açılmış.','hoodie','zip','mavi','gri'),
('on-siparis-ful',W('Beyaz',1),W('Saks Mavi',1),None,'Ful Taşlı Oversize Hoodie','Taşlar kapüşondan eteğe kadar serpilmiş, üzerinde yazı yok.','taşlıhoodie','taş','krem','mavi'),
('on-siparis-ful',W('Siyah',1),W('Kırmızı',1),None,'Ful Taşlı Oversize Hoodie','Dağınık yerleşen taşlar, düz renk kumaşta tek detay.','taşlıhoodie','taş','gri','kirmizi'),
('ekose-oversize',W('Gri',0),W('Bordo',0),None,'Ekose Oversize Gömlek','İçinden beyaz tişört görünen ekose gömlek. Eteği büzgülü, kolu bol.','ekose','ceket','duman','kirmizi'),
('ekose-oversize',W('Haki Yeşil',0),W('Lacivert',0),None,'Ekose Oversize Gömlek','Küçük kareli dokuma, kalın duruş, ceket gibi giyilen bir kalıp.','ekose','ceket','haki','mavi'),
]
E=[
(10,'Krem','Kahverengi','Ne nakış ne baskı, iki toprak tonu. Paça iple ayarlanıyor.'),(10,'Gri','Pembe','Düz kumaş, bol kesim, ipli paça.'),
(108,'Siyah','Pembe','Üst bacakta gülümseyen küçük bir kurukafa.'),(108,'Gri','Bordo','Yuvarlak kurukafa nakışı bozuk para kadar, gerisi düz.'),
(0,'Gri','Lacivert','444 burada küçük ve beyaz. Kumaşın gerisinde başka hiçbir şey yok.'),(1,'Lacivert','Pembe','Üç rakam, tek küçük nakış. Kesim baggy, paça ayarlı.'),
(18,'Lacivert','Pembe','Parmak uçları neredeyse değen iki el, minik bir nakışta.'),(26,'Lacivert','Bordo','İnternet gidince çıkan dinozoru üst bacağa taşıdık.'),
(29,'Bordo','Gri','Ejderha küçük bir dairenin içinde kıvrılıyor.'),(30,'Lacivert','Pembe','Tek renk nakışla çizilmiş kıvrımlı ejderha.'),
(36,'Lacivert','Pembe','Mısır\'dan gelen göz sembolü, ince beyaz çizgiyle.'),(40,'Lacivert','Pembe','Küçük alev iki renkte de beyaz iplikle işlendi.'),
(46,'Haki Yeşil','Saks Mavi','Aynı küçük VNM nakışı, iki canlı renk.'),(46,'Çam Yeşili','Pembe','VNM nakışı önde, kesim bol, kumaş mevsimlik değil.'),
(81,'Bordo','Siyah','NMT yazısı belden paçaya tek çizgide akıyor.'),(85,'Bordo','Pembe','Nakış bu kez kumaşa dikilmiş bir etiket gibi duruyor.'),
(93,'Lacivert','Bordo','Kuzgun üst bacakta, tek renk ve küçük.'),(104,'Lacivert','Kahverengi','Scuba kumaş kırışmıyor, paça düz ve geniş iniyor.'),
(104,'Siyah','Mürdüm','Dikişi az, yüzeyi pürüzsüz, paçası bol.'),(114,'Gri','Pembe','Street Alien nakışı açık renkte daha yumuşak duruyor.'),
(133,'Lacivert','Pembe','İnce çizgili kurt nakışı, bol baggy kesim.'),(135,'Füme','Haki Yeşil','İnce kumaşlı basic, ipli bel, ayarlı paça.'),
(138,'Haki Yeşil','Pembe','Logo silikon, kumaştan hafifçe yükseliyor.'),(139,'Gri','Bordo','Küçük ZAEE FC arması, forma mantığıyla üst bacakta.'),(142,'Siyah','Bordo','Taşlı yazı koyu renkte ışık aldıkça ortaya çıkıyor.')]
ADE={10:('Basic Baggy Eşofman Altı','','baggyeşofman'),108:('Skull Smile Nakışlı Eşofman Altı','','nakışlıeşofman')}
gece.A.update(ADE)
P=[];TN=[]
for s,a,b,so,ad,me,tg,pn,ta,tb in P2:
    i=len(ust.c); sl_=b1(s); ust.c.append([sl_,[]]); r=U[sl_]['renk']; UU[sl_+f'#{i}']=dict(renk={a[2]:r[a[0]],b[2]:r[b[0]]}); ust.c[i][0]=sl_+f'#{i}'
    P.append((i,a[2],a[1],b[2],b[1],so,ad,me,tg,pn)); TN.append((ta,tb))
ku_=lambda p:f'yeni-{sl(p[6])}-{sl(p[1])}-{sl(p[3])}.jpg'
def yap(j):
    if j<len(P):
        p=P[j]; o=dict(ust.TO); ust.TO.update({p[1]:TN[j][0],p[3]:TN[j][1]}); h=kart2(p); ust.TO.clear(); ust.TO.update(o); return ku_(p),h
    n,a,b,_=E[j-len(P)]; return f'yeni-{n:03d}-{sl(a)}-{sl(b)}.jpg',gece.kart(n,a,b)
N=len(P)+len(E)
if __name__=='__main__':
    if sys.argv[1]=='kes':
        J=sorted({(p[0],p[1],p[2]) for p in P}|{(p[0],p[3],p[4]) for p in P})
        with T(6) as t: list(t.map(kes,J)); print(len(J),N)
    else:
        i,m=map(int,sys.argv[1].split('/')); Q=[yap(j) for j in range(N)[i::m]]; ciz([(B+'yeni/out/'+a,h,1620) for a,h in Q])
