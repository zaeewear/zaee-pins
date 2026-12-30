"""Pin listesi. python3 plan.py -> pinler.csv yazar ve kontrol eder. Yayın yalnızca kullanıcı onayından sonra, yarım saatte bir."""
import csv,os
S='https://zaeegiyim.com.tr/';H=S
URT,SCR,HOD,OUT,JEAN,GT='984247762254047991','984247762253761185','984247762253757338','984247762253750373','984247762253790846','984247762254046103'
KIZ,STO,BER,SW,DROP='984247762253903880','984247762253751919','984247762254046171','984247762253762109','984247762253756652'
GB=S+'on-siparis-godbless-nakis-detayli-premium-oversize-hoodie';SP=S+'on-siparis-zaee-script-nakisli-baggy-esofman-alti'
P=[
('09-zemin-kombin.jpg', '984247762253750373', 'https://zaeegiyim.com.tr/union-jack-desenli-premium-beanie', 'Union Jack Bere, Siyah Ceket ve Gri Zip | ZAEE', 'Büzgülü kollu siyah ceket, içinde gri zip hoodie, altta soluk siyah baggy jean. Yanında Union Jack bere. #zaee #kombin #unionjack #baggyjean'),
('20-kizilay.jpg', '984247762253903880', 'https://zaeegiyim.com.tr/', 'ZAEE Kızılay, Her Gün 10:00 - 20:00 | ZAEE', 'Kızılay mağazasının girişi: krom ZAEE tabelası, yılbaşı süsü ve kırmızı halı. #zaee #kızılay #ankara #mağaza'),
('v1-godbless.mp4', '984247762254047991', 'https://zaeegiyim.com.tr/on-siparis-godbless-nakis-detayli-premium-oversize-hoodie', 'GodBless Hoodie Nakış Makinesinde | ZAEE', 'Ön parçalar henüz dikilmeden makineye giriyor, GodBless yazısı siyah kumaşa beyaz iplikle işleniyor. #zaee #nakış #embroidery #hoodie'),
('04-godbless-nakis.jpg', '984247762254047991', 'https://zaeegiyim.com.tr/on-siparis-godbless-nakis-detayli-premium-oversize-hoodie', 'GodBless Oversize Hoodie, Göğüs Nakışı | ZAEE', 'Siyah kumaşın üstünde krem beyaz iplikle işlenmiş el yazısı. İlmekler yakından tek tek görünüyor. #zaee #godbless #nakış #detay'),
('23-vitrin-script.jpg', '984247762253761185', 'https://zaeegiyim.com.tr/on-siparis-zaee-script-nakisli-baggy-esofman-alti', 'Script Eşofman ve Beyaz Uzun Kollu Kombini | ZAEE', 'Sarı nakışlı siyah eşofman, ince çizgi baskılı beyaz üst ve sarı yazılı bere. #zaee #kombin #script #bere'),
('25-jeans-duvar.jpg', '984247762253751919', 'https://zaeegiyim.com.tr/', 'ZAEE Jeans Duvarı | ZAEE', 'Açık maviden siyaha katlanmış denimler, önde dikey metal çıtalı tezgâh. #zaee #denim #baggyjean #mağaza'),
('07-zimba-cep.jpg', '984247762254047991', 'https://zaeegiyim.com.tr/', 'Zımbalı Arka Cepli Eşofman, Lacivert | ZAEE', 'Yıkama efektli lacivert kumaş, tek arka cep ve cebin ağzında beş metal zımba. #zaee #eşofman #zımba #detay'),
('28-zaee-studio-duvar.jpg', '984247762253751919', 'https://zaeegiyim.com.tr/', 'ZAEE Studio Duvarı ve Nakışlı Hoodie’ler | ZAEE', 'Fırçalanmış metal harflerin altında çiçek nakışlı hoodie’ler ve kamuflaj zip askısı. #zaee #zaeestudio #nakış #mağaza'),
('24-script-aski.jpg', '984247762253761185', 'https://zaeegiyim.com.tr/on-siparis-zaee-script-nakisli-baggy-esofman-alti', 'ZAEE Script Eşofman, Sarı ve Kırmızı Nakış | ZAEE', 'Bacak boyunca inen “Be different with Zaee” yazısı. Askıda sarı ve kırmızı iplikli olanlar yan yana. #zaee #script #baggyeşofman #nakış'),
('32-dark-ronin.jpg', '984247762253762109', 'https://zaeegiyim.com.tr/zaee-ozel-seri-deri-aplikeli-ayarlanabilir-paca-baggy-esofman-alti', 'Dark Ronin Deri Aplikeli Baggy Eşofman | ZAEE', 'İki bacak boyunca inen deri aplike karakterler, diz üstünde soluk yıkama. Paçası ayarlanabiliyor. #zaee #darkronin #baggyeşofman #aplike'),
('26-star-duvar.jpg', '984247762253751919', 'https://zaeegiyim.com.tr/', 'Taşlı Star Zip ve Hoodie Askısı | ZAEE', 'Ortada yıldızları taş işli siyah zip hoodie, altta script yazılı füme ve bordo parçalar. #zaee #rhinestone #ziphoodie #mağaza'),
('05-kapuson-motif.jpg', '984247762254047991', 'https://zaeegiyim.com.tr/on-siparis-godbless-nakis-detayli-premium-oversize-hoodie', 'GodBless Kapüşon Motifi, Yakından | ZAEE', 'Dikilmeden önceki kapüşon parçası. İplik kalın yerden inceye dönerek ortada düğümleniyor. #zaee #godbless #nakış #detay'),
('22-vnm-flame.jpg', '984247762254046103', 'https://zaeegiyim.com.tr/vnm-flame-baskili-oversize-uzun-kollu-tisort', 'VNM Flame Uzun Kollu Tişört, Siyah | ZAEE', 'Kollarda çatlak dokulu beyaz alev baskısı, göğüste kanat grafiği. Oversize kesim, düşük omuz. #zaee #longsleeve #flame #oversize'),
('27-ulus.jpg', '984247762253751919', 'https://zaeegiyim.com.tr/', 'ZAEE Ulus, Her Gün 10:00 - 19:00 | ZAEE', 'Ulus mağazasının vitrini. İçeride deri ceketler, kamuflaj altlar ve hoodie askıları. #zaee #ulus #ankara #mağaza'),
('31-track-star.jpg', '984247762253762109', 'https://zaeegiyim.com.tr/track-star-baggy-esofman-alti', 'Track Star Baggy Eşofman, Siyah ve Gri | ZAEE', 'Siyahta koyu, gride beyaz yan şeritler; ikisinde de bacakta yıldız nakışı. Lastikli bel, kalın bağcık. #zaee #trackstar #baggyeşofman #eşofman'),
('30-bereler.jpg', '984247762254046171', 'https://zaeegiyim.com.tr/zaeestudio-premium-beanie', 'ZAEE Bereler, Varil Üstünde | ZAEE', 'Pembe, kırmızı ve siyah örgü bereler, ZAEE Studio yazısı ve yıldız desenleriyle. #zaee #bere #beanie #aksesuar'),
('03-with-zaee-kol.jpg', '984247762253761185', 'https://zaeegiyim.com.tr/zaee-be-different-baskili-oversize-uzun-kollu-tisort', 'Be Different Uzun Kollu, Kol Yazısı | ZAEE', 'Bileğe yakın duran “with zaee” yazısı. Siyah kumaş, beyaz baskı, çift dikiş manşet. #zaee #bedifferent #longsleeve #detay'),
('29-zaeeculture-duvar.jpg', '984247762253751919', 'https://zaeegiyim.com.tr/', 'zaeeculture Duvarı | ZAEE', 'Metal harflerin altında raglan tişörtler, lekeli denim ve yazı baskılı eşofmanlar. #zaee #zaeeculture #streetwear #mağaza'),
('06-ham-paca.jpg', '984247762254047991', 'https://zaeegiyim.com.tr/', 'Ham Kesim Paça Detayı, Lacivert Eşofman | ZAEE', 'Kenarı dikilmeden bırakılmış paça, içeride kumaşın örgü yüzü görünüyor. #zaee #hamkesim #eşofman #detay'),
('33-zaee-studio-magaza.jpg', '984247762253751919', 'https://zaeegiyim.com.tr/', 'ZAEE Studio, Nakışlı Hoodie’ler Duvarda | ZAEE', 'Duvarda üç çiçek nakışlı hoodie, altında script takımlar ve pembe baggy eşofmanlar. #zaee #zaeestudio #hoodie #mağaza'),
('11-mavi-nakis.jpg', '984247762254047991', 'https://zaeegiyim.com.tr/', 'Saks Mavi Kumaşta Siyah Yıldız Nakışı | ZAEE', 'Saks mavi parçanın üstünde siyah iplikle işlenmiş köşeli yıldız. #zaee #nakış #yıldız #detay'),
('10-kot-masasi.jpg', '984247762253790846', 'https://zaeegiyim.com.tr/shadow-script-baggy-denim-pantolon', 'Shadow Script Baggy Denim, Baskı Detayı | ZAEE', 'Önde ağaç siluetli kahve denim, arkada kırmızı beyaz nakışlı siyah jean ve açık mavi kotlar. #zaee #denim #baggyjean #detay'),
('21-magaza-ekip.jpg', '984247762253751919', 'https://zaeegiyim.com.tr/', 'ZAEE Mağazada Bir An | ZAEE', 'Askılarda sakura nakışlı hoodie ve şişme montlar, elde ejderha nakışlı eşofman. #zaee #mağaza #ankara #streetwear'),
('01-kamuflaj.jpg', '984247762253790846', 'https://zaeegiyim.com.tr/kamuflaj-desenli-ekstra-baggy-kargo-pantolon', 'Kamuflaj Baggy Pantolonlar Depoda | ZAEE', 'Yeşil, gri ve kahve kamuflaj desenleri, şeffaf paketlerinde üst üste. #zaee #kamuflaj #baggypantolon #yenigelen'),
]
if __name__=='__main__':
  d=os.path.dirname(os.path.abspath(__file__));assert len({p[0] for p in P})==len(P)
  with open(d+'/pinler.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['sira','dosya','pano_id','urun_linki','baslik','aciklama','durum'])
    for n,(a,b,l,t,x) in enumerate(P,1):
      assert os.path.exists(f'{d}/{a}'),a;assert len(t)<=100 and len(x)<=800
      w.writerow([n,a,b,l,t,x,'siraya_alindi'])
  print(len(P))
