"""Pin listesi. python3 plan.py -> pinler.csv yazar ve kontrol eder. Yayın yalnızca kullanıcı onayından sonra, yarım saatte bir."""
import csv,os
S='https://zaeegiyim.com.tr/';H=S
URT,SCR,HOD,OUT,JEAN,GT='984247762254047991','984247762253761185','984247762253757338','984247762253750373','984247762253790846','984247762254046103'
KIZ,STO,BER,SW,DROP='984247762253903880','984247762253751919','984247762254046171','984247762253762109','984247762253756652'
GB=S+'on-siparis-godbless-nakis-detayli-premium-oversize-hoodie';SP=S+'on-siparis-zaee-script-nakisli-baggy-esofman-alti'
P=[
('13-makine-godbless.jpg',URT,GB,'GodBless Hoodie Nakış Makinesinde | ZAEE','Ön parçalar henüz dikilmeden makineye giriyor. GodBless yazısı siyah kumaşın üstüne beyaz iplikle işleniyor. #zaee #nakış #embroidery #hoodie'),
('25-jeans-duvar.jpg',STO,H,'ZAEE Jeans Duvarı | ZAEE','Açık maviden siyaha katlanmış denimler, önde dikey metal çıtalı tezgâh. #zaee #denim #baggyjean #mağaza'),
('04-godbless-nakis.jpg',URT,GB,'GodBless Nakışı, Göğüs ve Kapüşon | ZAEE','Üstte göğüsteki el yazısı, altta kapüşona gelen kıvrımlı motif. İkisi de krem beyaz iplik, siyah kumaş. #zaee #godbless #nakış #detay'),
('24-script-aski.jpg',SCR,SP,'ZAEE Script Eşofman, Sarı ve Kırmızı Nakış | ZAEE','Bacak boyunca inen “Be different with Zaee” yazısı. Askıda sarı ve kırmızı iplikli olanlar yan yana. #zaee #script #baggyeşofman #nakış'),
('07-zimba-cep.jpg',URT,H,'Zımbalı Arka Cepli Eşofman, Lacivert | ZAEE','Yıkama efektli lacivert kumaş, tek arka cep ve cebin ağzında beş metal zımba. #zaee #eşofman #zımba #detay'),
('20-kizilay.jpg',KIZ,H,'ZAEE Kızılay, Her Gün 10:00 - 20:00 | ZAEE','Kızılay mağazasının girişi: krom ZAEE tabelası, yılbaşı süsü ve kırmızı halı. #zaee #kızılay #ankara #mağaza'),
('16-sari-nakis.jpg',URT,SP,'Script Eşofmanın İlk Dikişleri, Sarı İplik | ZAEE','Makine önce yazının ince yolunu çiziyor, sonra üstünü sarı iplikle dolduruyor. #zaee #nakış #embroidery #üretim'),
('22-vnm-flame.jpg',GT,S+'vnm-flame-baskili-oversize-uzun-kollu-tisort','VNM Flame Uzun Kollu Tişört, Siyah | ZAEE','Kollarda çatlak dokulu beyaz alev baskısı, göğüste kanat grafiği. Oversize kesim, düşük omuz. #zaee #longsleeve #flame #oversize'),
('v1-godbless.mp4',URT,GB,'GodBless Hoodie Nasıl İşleniyor | ZAEE','Kapüşon motifinden göğüs yazısına, GodBless hoodie’nin nakış makinesindeki hali. #zaee #nakış #madeinankara #hoodie'),
('30-bereler.jpg',BER,S+'zaeestudio-premium-beanie','ZAEE Bereler, Varil Üstünde | ZAEE','Pembe, kırmızı ve siyah örgü bereler, ZAEE Studio yazısı ve yıldız desenleriyle. #zaee #bere #beanie #aksesuar'),
('03-with-zaee-kol.jpg',SCR,S+'zaee-be-different-baskili-oversize-uzun-kollu-tisort','Be Different Uzun Kollu, Kol Yazısı | ZAEE','Bileğe yakın duran “with zaee” yazısı. Siyah kumaş, beyaz baskı, çift dikiş manşet. #zaee #bedifferent #longsleeve #detay'),
('28-zaee-studio-duvar.jpg',STO,H,'ZAEE Studio Duvarı ve Nakışlı Hoodie’ler | ZAEE','Fırçalanmış metal harflerin altında çiçek nakışlı hoodie’ler ve kamuflaj zip askısı. #zaee #zaeestudio #nakış #mağaza'),
('08-zimba-yakin.jpg',URT,H,'Zımba ve Ham Kenar, Arka Cep Detayı | ZAEE','Cebin üstünde beş zımba, alt ucunda ham bırakılmış kumaş kenarı. #zaee #detay #lacivert #streetwear'),
('32-dark-ronin.jpg',SW,S+'zaee-ozel-seri-deri-aplikeli-ayarlanabilir-paca-baggy-esofman-alti','Dark Ronin Deri Aplikeli Baggy Eşofman | ZAEE','İki bacak boyunca inen deri aplike karakterler, diz üstünde soluk yıkama. Paçası ayarlanabiliyor. #zaee #darkronin #baggyeşofman #aplike'),
('12-makine-motif.jpg',URT,GB,'Kapüşon Motifi İğnenin Altında | ZAEE','GodBless hoodie’nin kapüşon parçası. Kıvrımlı motifin ilk halkası yeni işlenmiş. #zaee #nakış #embroidery #üretim'),
('26-star-duvar.jpg',STO,H,'Taşlı Star Zip ve Hoodie Askısı | ZAEE','Ortada yıldızları taş işli siyah zip hoodie, altta script yazılı füme ve bordo parçalar. #zaee #rhinestone #ziphoodie #mağaza'),
('10-kot-masasi.jpg',JEAN,S+'shadow-script-baggy-denim-pantolon','Shadow Script Baggy Denim, Baskı Detayı | ZAEE','Kahve tonlu denimin üstünde ağaç siluetleri. Arkada kırmızı beyaz nakışlı siyah jean. #zaee #denim #baggyjean #detay'),
('31-track-star-gri.jpg',SW,S+'track-star-baggy-esofman-alti','Track Star Baggy Eşofman, Gri | ZAEE','Yanlarda beyaz şeritler, bacakta yıldız nakışı. Lastikli bel, kalın bağcık. #zaee #trackstar #baggyeşofman #gri'),
('14-script-masa.jpg',URT,SP,'Script Eşofmanlar Dikiş Masasında | ZAEE','Beyaz, sarı ve bordo nakışlı bacak parçaları üst üste, arkada ZAEE yazılı bel lastikleri sırada. #zaee #dikiş #script #üretim'),
('27-ulus.jpg',STO,H,'ZAEE Ulus, Her Gün 10:00 - 19:00 | ZAEE','Ulus mağazasının vitrini. İçeride deri ceketler, kamuflaj altlar ve hoodie askıları. #zaee #ulus #ankara #mağaza'),
('06-ham-paca.jpg',URT,H,'Ham Kesim Paça Detayı, Lacivert Eşofman | ZAEE','Kenarı dikilmeden bırakılmış paça, içeride kumaşın örgü yüzü görünüyor. #zaee #hamkesim #eşofman #detay'),
('29-zaeeculture-duvar.jpg',STO,H,'zaeeculture Duvarı | ZAEE','Metal harflerin altında raglan tişörtler, lekeli denim ve yazı baskılı eşofmanlar. #zaee #zaeeculture #streetwear #mağaza'),
('v2-script.mp4',URT,SP,'Script Eşofman, Nakıştan Dikişe | ZAEE','Sarı iplikle başlayan yazı, dikiş masasında birleşen parçalar. #zaee #nakış #dikiş #üretim'),
('23-vitrin-script.jpg',SCR,SP,'Script Eşofman ve Beyaz Uzun Kollu Kombini | ZAEE','Sarı nakışlı siyah eşofman, ince çizgi baskılı beyaz üst ve sarı yazılı bere. #zaee #kombin #script #bere'),
('05-kapuson-motif.jpg',URT,GB,'GodBless Kapüşon Motifi, Yakından | ZAEE','Dikilmeden önceki kapüşon parçası. İplik kalın yerden inceye dönerek ortada düğümleniyor. #zaee #godbless #nakış #detay'),
('33-zaee-studio-magaza.jpg',STO,H,'ZAEE Studio, Nakışlı Hoodie’ler Duvarda | ZAEE','Duvarda üç çiçek nakışlı hoodie, altında script takımlar ve pembe baggy eşofmanlar. #zaee #zaeestudio #hoodie #mağaza'),
('11-mavi-nakis.jpg',URT,H,'Saks Mavi Kumaşta Siyah Yıldız Nakışı | ZAEE','Saks mavi parçanın üstünde siyah iplikle işlenmiş köşeli yıldız. #zaee #nakış #yıldız #detay'),
('09-zemin-kombin.jpg',OUT,S+'union-jack-desenli-premium-beanie','Union Jack Bere, Siyah Ceket ve Gri Zip | ZAEE','Büzgülü kollu siyah ceketin içinde gri zip hoodie, altta soluk siyah jean, üstte Union Jack bere. #zaee #kombin #unionjack #bere'),
('01-kamuflaj.jpg',JEAN,S+'kamuflaj-desenli-ekstra-baggy-kargo-pantolon','Kamuflaj Baggy Pantolonlar Depoda | ZAEE','Yeşil, gri ve kahve kamuflaj desenleri, şeffaf paketlerinde üst üste. #zaee #kamuflaj #baggypantolon #yenigelen'),
('21-magaza-ekip.jpg',STO,H,'ZAEE Mağazada Bir An | ZAEE','Askılarda sakura nakışlı hoodie ve şişme montlar, elde ejderha nakışlı eşofman. #zaee #mağaza #ankara #streetwear'),
]
if __name__=='__main__':
  d=os.path.dirname(os.path.abspath(__file__));assert len({p[0] for p in P})==len(P)
  with open(d+'/pinler.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['sira','dosya','pano_id','urun_linki','baslik','aciklama','durum'])
    for n,(a,b,l,t,x) in enumerate(P,1):
      assert os.path.exists(f'{d}/{a}'),a;assert len(t)<=100 and len(x)<=800
      w.writerow([n,a,b,l,t,x,'onay_bekliyor'])
  print(len(P))
