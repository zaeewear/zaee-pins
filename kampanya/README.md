# Kampanya kolajları

3x3 ürün kolajları, 1080x1350. Her akşam 19:00'da en çok 20 pin, ürünler en eskiden en yeniye, her renk ayrı kolaj.

- `kayit.csv`: sıra ve durum. `bekliyor`, `hazir` (kolaj depoda, henüz yayınlanmadı; önce bunlar yayınlanır), `onay_bekliyor`, `yayinlandi`, `atlandi`. Kalınan yer buradan bulunur. Bir ürüne gelince satırı renk başına bir satıra açılır.
- Sıra 25 Aralık 2026 tarihli site haritasından. İlk ürün sitenin "ilk eklenen" sıralı Alt Giyim sayfasıyla doğrulandı; sonrakilerde birkaç sıralık kayma olabilir.

## Akşam çalışması

1. `kayit.csv` içindeki ilk işlenmemiş renkten başla, sırayla ilerle. 20 renge ulaşınca dur; ürünün kalan renkleri ertesi akşamın başına kalır, yer kaldıysa sonraki ürüne geç.
2. Stok önemli değil (kullanıcı, 25 Aralık 2026): tükenmiş renkler de yapılır ve paylaşılır; tükenmişse açıklamada "Stok durumu için linke dokun" yaz. Üzerinde başka marka, kulüp, karakter ya da sanatçı logosu/adı olan, marka veya telif ihlali olabilecek ürün: `atlandi`, 20'ye sayılmaz. Şüphede kalırsan paylaşma, kullanıcıya sor. Karede arka planda veya kombinde görünen başka marka logosunu da kadraj dışı bırak.
3. `araclar/indir.py <slug> <klasör>` fotoğrafları, renk ve stok bilgisini indirir. `sheet-*.jpg` dosyalarına bakıp dokuz kareyi seç.
4. Maske: `seg.py` (çalışma klasöründe `src/`, `m/`, `biref.onnx` ister). Model: `https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx`. Paketler: `opencv-python-headless onnxruntime numpy pillow`. Aynı anda yalnızca bir kopya, çağrı başına en çok 7 fotoğraf (bellek).
5. Kolaj: `renk.py` içindeki `K` sözlüğüne renk başına ayar ekle (kareler, fon, hedef renk, başlık). `comp.py` Çikolata örneğidir. Açık renkli kumaşta maske eşiklerini ayarla. Dokuz ayrı fotoğraf yoksa aynı fotoğraftan farklı yakın çekimler al.
6. Yazılar `txt.py`: ortada özgün başlık ve renk adı, solda dikey ürün adı, sağda dikey bedenler, altta ZAEE ve zaeegiyim.com.tr.
7. Her kolaja tam boyda bak: renk gerçeğe uygun mu, leke, hale, ayna yansıması, kesik ayakkabı, okunmayan yazı var mı. Kusurluysa düzelt, düzelmiyorsa yayınlama.

Ürün yapay olarak üretilmez veya değiştirilmez; fotoğrafta olmayan detay eklenmez. Her rengin fonu ve başlığı kendine özgü olur.

## Her ürünün kendi karakteri (kullanıcı, 25 Aralık 2026)

Sade kolaj klasik, düz ürünler içindir (kumaş pantolon gibi). Diğerlerinde yazı, yerleşim, renk ve ek detaylar ürünün tasarımına göre kurulur; her ürün aynı şablona dökülmez.

- Önce ürüne bak: baskı mı, nakış mı, taş mı, yıkama mı, kesim mi öne çıkıyor? Kolajın en büyük karesi o detay olsun.
- Yazı karakteri ve başlık ürünün havasına uysun: gotik/tribal, kolej, minimal, sokak, romantik gibi.
- Fon ve renk paleti üründen gelsin. Kareler eşit olmak zorunda değil; büyük kare, taşan ürün, detay etiketi, numara, ince çizgi kullanılabilir.
- Detay etiketleri yalnızca fotoğrafta görünen veya ürün sayfasında yazan bilgiyi söylesin.
- Aynı ürünün renkleri bir seri gibi dursun, farklı ürünler birbirinden ayrılsın.
- Değişmeyen: gerçek ürün, küçük site adresi, premium ve temiz görünüm, 1080x1350.

Notlar: Ninja Beyaz ve Lacivert fotoğraflarında Porsche tabelası var; yalnızca ürünü ayırıp fonu değiştirerek kullan. Başka marka işareti taşıyan ayakkabıda `marka_sil.py` kullan. Ninja serisi örneği: `araclar/ninja.py` (kareler `u2/` klasöründe, yazı tipi `fnt/`).

Grafiti baskılı zip: `araclar/grafiti.py` (`u4/`). Star Taşlı Zipp: `araclar/yildiz.py` (`u5/`), kalan renkler Bordo ve Kırmızı aynı düzende. 3. ürün (Scream) film markası olabileceği için atlandı, kullanıcıya soruldu.

Akşam sınırı 27 Aralık 2026'dan itibaren 20 pin (kullanıcı 10'dan çıkardı). Aylık hak bitince mevcut 1500 ek krediden devam edilebilir (kullanıcı iade istemiyor); yeni kredi veya paket alma.

## 27 Aralik seti (26 Aralik gecesi hazirlandi)
20 gorsel `hazir`: Star Tasli (2), Desenli Triko (4), Motive 2M (12), Star Acid Wash (2). Once bunlar yayinlanir, `yayinlandi` yapilir.
Kaynak: `yildiz.py`, `triko.py`, `motive.py`, `asit.py` (ortak kisim `ortak.py`).
Atlananlar: 8 Dracula (karakter adi), 10 Goodrich Sportive (marka adi ve kanatli at logosu).
Star Acid Wash'ta kalan 4 renk sonraki aksama. Bazi karelerde pantolonda NFL takim logolari var, o kareler kullanilmaz.

## 28 Aralik seti (26 Aralik gecesi hazirlandi)
20 gorsel `hazir`: Star Acid Wash (4), Vegas (3), Kareli Pijama (7), Cappadocia (2), Fitilli Atlet (4). `kayit.csv` sirasiyla, aksam basina 20 pin: 27 Aralik setinden sonra yayinlanir.
Atlananlar: 14 Giants San (spor kulubu), 15 Yellowstone (dizi/park adi), 16 Spalding (marka).
Kullanilmayan kareler: Vegas'ta cicekli kot, pijamada Nike logosu gorunen ayakkabilar, atlette ok isaretli 16 ve 18.
Kullanici 26 Aralik gecesi: birkac gun yazmayacak, soru sorulmasin, is her aksam ayni kurallarla devam etsin.

## 29 Aralik seti (27 Aralik sabahi hazirlandi)
22 gorsel `hazir`: Fitilli Atlet (3), Puffer Mont (2), Kapusonlu Puffer (2), From The Future (4), Sunset Valley (3), Keten Gomlek (8). Aksam basina 20: son 2 gomlek 30 Aralik'a kalir.
Keten gomlek icin ayri pano yok, ZAEESTUDIO panosuna (984247762253750254) konur. 27 Aralik: diger panolar akşam gorevinin metnindeki yeni listeye gore (tisort 984247762254046103, tasli 984247762254046104, Art Collection 984247762254046105).
Atlananlar: 20-24, 26, 31 (HRD / HRDSTNWYRK / HRS yazisi, baska bir markaya benziyor; 26 ve 31 yalniz adindan), 25 ("1989" ve OFF yazisi, Off-White diline benziyor), 28 One Piece (anime), 30 Look Around (gogusteki yildiz 1984 Olimpiyat amblemine benziyor).

## HRD duzeltmesi ve 18 yeni gorsel (27 Aralik)
Kullanici: "hrdstn bizim". HRD / HRDSTN / HRDSTNWYRK / HRS / Hardstone kendi markasi, marka riski diye ATLANMAZ. Yukaridaki 29 Aralik notundaki HRD atlamalari gecersiz.
Yeni `hazir`: 20 Migrants (2), 21 HRDSTNWYRK (2), 22 HRDSTQG (3), 24 Sarmasik (1), 26 HRS Tasli (2), 31 HRS Sarmasik (2), 33 Keten Pantolon (6).
23 yine atlandi: gogsunde Alpinestars yildiz logosu var (baska marka).
Yayin sirasi `kayit.csv` satir sirasidir, aksam basina 20.

22 HRDSTQG (3 renk) kullanicinin istegiyle siradan cikarildi (27 Aralik): gogus baskisinda kufur var. Gorseller klasorde duruyor, kullanici isterse `hazir` yapilir.

## 34-42 arasi, 20 gorsel (27 Aralik'ta hazirlandi)
Tek betik: `araclar/seri31.py <sira>-<renk>` (scipy gerekir). 34 Sandstorm kum firtinasi, 35 Cherry puantiye, 36 HS Basic sade blok, 37 Taslı Kopekli tas noktali gotik yazi, 39 Stillgood cift serit ve elips, 40 Keep Ready kolej kemeri, 41 Quiet Place otel kapi askisi, 42 98 catlak rakam.
Atlananlar: 38 (sirtindaki nal deseni Chrome Hearts logosuna cok benziyor), 43 (NFL armasi ve Raiders / Giants / Chiefs adlari).
u40/m/00 maskesinde duvar golgesi elle silindi.

Durum `gonderildi`: PinBridge kabul etti ama yayin dogrulanmadi. list_pins ile bak; `published` ise `yayinlandi` yap, yeniden gonderme.

## 44-55 arasi, 20 gorsel (27 Aralik'ta hazirlandi)
Tek betik: `araclar/seri01.py <sira>-<renk>`. 44 cim saha, 45 imza yazisi, 46 futbolcu karti, 47 film seridi, 49 dev ZAEE yazisi, 51 nakistaki yildizin buyugu, 52 kemerli avlu, 54 biyenin kavisi, 55 yakin plan nakis.
Atlananlar: 48 MatchaStory (omuzda uc serit, Adidas), 50 S. Baskili Takim (Synaworld yazisi).
Bakilacak: 53, 57, 59 adlarina gore riskli (Sp5der, Denim Tears, Synaworld); fotografa bakip karar ver. 56 ve 58 temiz gorunuyor.
Pano: 52 sort icin ayri pano yok, pantolon panosu. 47 ceket mont panosu.
52'de ayakkabi ve corap logolari kadraj disinda birakildi.

## Pin aciklamasi dili (27 Aralik aksami yenilendi, 28 Aralik paylasimindan itibaren)
Kaynak: hafizadaki `pinterest-dili` notu (kullanicinin marka kilavuzu); pano duzeni sohbeti de iletti. Onceki "kisa vurus + Ingilizce kapanis" kalibi BIRAKILDI.
- Urunun gercek kesimini, dokusunu, grafigini, tasini, rengini anlat; gorsele bakip yaz. 1-2 dogal cumle.
- Ton: genc, premium, ozguvenli, minimal, tasarim odakli. Ana dil Turkce; Ingilizce yalniz urun adi, moda terimi, koleksiyon adi.
- Yok: zorlama sokak jargonu, slogan, edebi anlatim, anahtar kelime doldurma, tekrar eden kalip, dogrulanmamis bilgi, emoji, fiyat, indirim.
- 3-4 ilgili etiket. Ornek: "Yildizin tamami tas kapli, zemin bordo orgu. #zaee #taslibere #beanie #bordo"
- Baslik "Urun, Renk | ZAEE" kalir. Cift kontrolu baslikla degil link ya da gorsel adresiyle yapilir (basliklar degismis olabilir).
- Planli bere pinlerinin metinlerini pano duzeni sohbeti yeniledi, tekrar dokunma.

## Star Premium Beanie, gunde 1 ek pin (ONAYLI)
Betik `araclar/bere.py`. Gunluk ek bere onayli (asagidaki guncellemelere bak).
Guncelleme (27 Aralik 20:16): kullanici magaza fotograflari sohbetinde "bu aksam bu berelerin hepsini paylasalim" yazdi (kayittan dogrulandi). 6 renk PinBridge'de planli (`planlandi`): 21:42 Lacivert, 22:02 Pembe, 22:22 Pembe 02, 22:42 Siyah / Tasli, 23:02 Tasli, 23:22 Vintage Lacivert. Bordo ve Siyah izin kontrolunde reddedildi, planlanmadi; kullanici onayi bekleniyor. Gunluk ek bere gorev metnine EKLENMEDI, o da onay bekliyor.
Guncelleme (27 Aralik 20:20): kullanici onayladi, "kendi gorevlerimiz degismiyor, sadece ek olarak ekliyoruz". Her aksam 20 pine EK 1 Star Premium Beanie, her aksam yeni tasarim ve baska renk (karli dag gorselleri tekrar atilmaz). Gorev metnine eklendi. Ilk iki aksam: Bordo, Siyah (bu aksam planlanamadilarsa).
Siyah bere 21:22 icin planlandi. Bordo bu aksam planlanmadi; 28 Aralik gunluk ek beresi BORDO, yeni tasarimla.
Pano (27 Aralik 21:10, kullanici pano sohbetinde istedi): tek bere pini (tasli ve Star dahil) ZAEE Beanies 984247762254046171; tek cap ZAEE Caps 984247762254046172; tek bardak ZAEE Mugs 984247762254046173; coklu/karsilastirma pinleri ile canta, bileklik, parfum ZAEE Accessories 984247762253782496. Ayni pin iki panoya atilmaz. Planli bereleri pano sohbeti tasidi.
27 Aralik: 7 bere (Bordo haric) yayinlandi, liste ile dogrulandi.

## Yayin hizi (28 Aralik'tan itibaren; gorev metnindeki "tek create_pins_batch" ve "en cok 4 cagri" yerine gecer)
Neden: 27 Aralik gecesi baska bir sohbet 28 pini birden gonderdi, Pinterest `rate_limited` verdi. Pano sohbeti kullanicinin "yavas yavas, sirayla, spam yemeyelim" dedigini iletti (bu sozu kayitta kendim gormedim).
1. Once list_pins (silinen, failed, queued, deferred) ve list_schedules (status=scheduled, o aksam). Spam uyarisi ya da silinen pin varsa dur, kullaniciya yaz. Kuyrukta bekleyen varsa bosalmasini bekle.
2. 20 kolaj + 1 bereyi create_schedule ile 10 dakika arayla, bos dakikalara diz (yaklasik 19:10-22:30). Sayi degismez.
3. create_schedule tekrar gonderilirse cift olur: zaman asiminda once list_schedules'a bak. rate_limited olani yeniden gonderme.
4. csv'de once `planlandi`, son pinden sonra tek list_pins ile dogrulayip `yayinlandi`.
5. Gunluk sayi siniri YOK: kullanici 28 Aralik 09:52 "sayiya falan takilmayin ... normal gunluk rutininize geri donun" dedi, 65 siniri kalkti. Aksam isi 20 kolaj + 1 bere. Hiz kurali surer: en az 10 dakika ara, toplu gonderme yok; rate_limited birikirse kullaniciya yaz.
6. Kullanici (28 Aralik 00:46, bu sohbette): bu gece durduralim, kuyruktakiler ciksin, gerisi yarina; yarin gun icinde once bekleyen paylasimlar devam etsin, aksam yeniden denensin, "gittigi kadar"; hiz siniri gelirse yine durdurulur. Yani 28 Aralik 18:59: once bekleyenler bitti mi bak, sonra 10 dakika arayla planla; rate_limited gorulurse kalanlari iptal edip ertesi aksama birak ve yaz.
7. 28 Aralik paylari ve saatleri: `kampanya/GUNLUK_PLAN_2026-12-28.md`. Paylar 09:52de kalkti: o aksam da 20+1.
8. 28 Aralik aksami 18:49'da PLANLANDI (20 kolaj + Bordo bere, hepsi create_schedule "scheduled"): 20:22-23:52 arasi 12, 29 Aralik 02:45-08:45 arasi 9. Saat 18:59 gorevi o gun TEKRAR PLANLAMAZ, yalniz dogrular. 10 dakikalik bos yer kalmadigi icin aksamkiler komsu pinlere 7-8 dakika (kombin pinleri butun gun bu aralikla sorunsuz cikti). rate_limited gorulurse kalanlar iptal, ertesi aksama.
9. Fitilli atlet panosu: ZAEE Essentials 984247762253757337 (duz basic).

29 Aralik aksami: 20 kolaj + Lacivert bere (gokyuzu haritasi, `araclar/bere3.py`) 29 Ara 21:50 - 30 Ara 10:22 arasina bos dakikalara takvimlendi (`planlandi`). Yayinlaninca `yayinlandi` yapilir.

30 Aralik 02:49'da hesaptaki gece pinleri baska bir sohbetce 10 dakikalik duzene cekildi; bizim 8 kolaj 31 Ara 20:55 - 1 Oca 04:55 arasina kaydi (iptal degil, TEKRAR PLANLAMA).

30 Aralik aksami: 20 kolaj (29 Bugday, 31, 32, 33, 34, 35 Siyah) + Pembe bere (cikartma sayfasi, `araclar/bere4.py`) 30 Ara 22:50 - 31 Ara 23:32 arasina takvimlendi (`planlandi`). Siradaki: 35 Cherry Beyaz, 36 Basic. PinBridge asistan istegi 1762/2000, 4 Ocak 03:00te sifirlanir: az cagri yap.

## YENI TARZ (30 Aralik 2026 aksami; eski kolaj tarzinin yerine gecer)
Kullanici kolajlara "cok cirkin" dedi: yazi bari, detay karesi, yarim gorunen urun, duzeltilmemis foto olmaz.
- Tek gercek fotograf, 2000x3000 (2:3), urun TAM gorunur. Slogan, bar, desenli fon, kesip yapistirma, detay karesi YOK. Yalniz minik ZAEE ve site adresi.
- Isik, beyaz dengesi, renk, netlik duzeltilir (`araclar/sade.py`; bere icin `araclar/sadebere.py`). Urunun gercek rengi ve mankenin yuzu/bedeni degismez.
- Her renkte farkli poz sec; urunun baskisi sirttaysa arkadan kare.
- csv'de `yeniden` = eski tarzda hazirlanmisti, bu tarzda bastan yapilip paylasilacak. Dosyalar `kampanya/sade/`.
- 30 Aralik'ta takvimdeki 29 pinin gorseli yenisiyle degistirildi, saatleri ayni.

PinBridge asistan istegi HAFTALIK 2000 (Growth); 31 Aralik sabahi bitti, 4 Ocak 03:00te acilir. Agency paketi haftada 10.000 (hata mesajindan). Bitince de pinler takvimden cikiyor; istek harcamadan kontrol: https://www.pinterest.com/zaeewear/feed.rss

31 Aralik aksami: PinBridge istegi bittigi icin pin takvimlenemedi. 37 yeni tarz gorsel + Siyah bere `hazir` (kampanya/sade/, liste araclar/l2.txt). 4 Ocak 03:00ten sonra aksam basina 20 + 1 bere takvimlenir; ondan once acilmazsa bosuna deneme.

31 Aralik 20:05: kullanici Agency aldi (haftada 10.000 istek, ayda 5.000 pin; ustteki istek engeli kalkti). 35-45 arasi 20 pin + Siyah bere 1 Ocak 20:00 - 2 Ocak 12:25 arasina dizildi. Siradaki: 46dan itibaren 17 `hazir`.

## KATALOG DUZENI (31 Aralik 2026 gecesi, kullanicinin yeni standardi; "sade" ve kolaj birakildi)
`araclar/katalog.py` + urun basina `kNN.py`, cikti `katalog/`. Kullanicinin kurallari:
1. Butun kareler incelenir; once dis mekan boydan, yoksa studyo boydan. Isik, renk, netlik duzeltilir, fondaki kusur temizlenir; urunun rengi, baskisi, kalibi degismez.
2. Sol alt gercek ZAEE logosu, ust sol urunun gercek adi ve bedenleri, sag ust detay yakin cekimi, sag alt kumas / hikaye / baski anlami. Detay yoksa grafik ya da slogan. Her urune ayri yazi tipi ve duvar grafigi.
3. Dogru urun linki, gercek ad baslik, aramaya uygun aciklama. Paylasmadan once gorsel, baslik, metin, link kontrol. Bilgi uydurulmaz.
Bundan sonraki urunlere otomatik uygulanir (Pinterest). Eski 27 pin 31 Ocak 2027'ye ertelendi, silinmedi; kullanici "yaptigini tekrar yapma" dedi.
Atlananlar: 57, 59 (marka), 61 (Yankees logosu). 56'nin site aciklamasi yanlis (pelus mont yaziyor), kumas bilgisi yazilmadi.
Sirada: 63 (sort; kareler belden asagi, corapta marka logosu var), 65, 66, 67, 69. 68 ve 70-71 marka adi.

### 1 Ocak 2027 eki: katalog.py kipleri
- `duvar`: dizden yukarı stüdyo kareleri, manken temiz duvar + kendi gölgesi.
- `boydan`: boydan stüdyo kareleri (güneş lekeli olanlar dahil), sonsuz fon + yere değen gölge. Boydan stüdyo için varsayılan bu.
- `dis`: dış mekân boydan; mekân kalır, ışık/renk düzeltilir, `sil` ile yazının altındaki dikkat dağıtan parça silinir.
- Örnek ve ayarlar: `araclar/k44.py`, `araclar/ayar44.json`, bere: `araclar/k1020.py`.
- 19-55 arasındaki bekleyen 44 görsel bu düzene çevrildi, 3-7 Ocak'a planlandı. Sıradaki yeni ürün 64'ten sonra.
- `dism`: dış mekân ama arka plan kalabalıksa; mekân bulanıklaşır, mankenler net kalır. Çift mankenli kareler için `cok=True`. Örnek: `araclar/k77.py`.
- 77, 83, 87, 89, 98, 99 yapıldı. Belden aşağı çekilmiş altlar (63, 65, 66, 67, 69, 100) sırada.

## 1 Ocak 2027: DURDURULDU
Kullanici katalog duzenini begenmedi ("Cok cirkin yapiyosn durdur"). Aksam gorevi kapali, 85 pin 1-6 Mart 2027ye alindi (bekletildi). Kullanici yeni duzeni onaylamadan uretme, paylasma.
