# Günlük ürün Reels'i (@zaeestudio ve @zaeeculture)
**Her Reels iki hesapta aynı anda çıkar** (kullanıcı, 27 Aralık 2026: "zaeeculture'de de yayınlamak lazım, ikisini aynı anda yap"). Pinterest'e bir kez.
Kullanıcı 27 Aralık 2026'da C tasarımını seçti. Her gün 09:00, 13:00, 19:00 (İstanbul), her seferinde bir ürün, ayrıca onay sorulmaz. "Durdur" derse biter. zaeeculture kaydırmalı görevine dokunma.

## Kalıcı görsel standardı (kullanıcı, 27 Aralık 2026)
- İlk numune (`numune.png`, poz veren model ve kamuflaj) reddedildi.
- Tek kaynak sitedeki en büyük boy gerçek fotoğraf (`image_3840`). Renk, baskı, yazı, dikiş, yaka, kol, kesim değişmez.
- Ön ve arka: mankensiz (ghost), simetrik, aynı ölçek, düz etek ucu, temiz kenar, siyahta detay görünür. Aşırı pürüzsüz veya 3D görünüm yok.
- Manken: yüzsüz, mat, tam boy, düz duruş, kollar aşağıda. Eli boyunda, yüzde veya ürünün üstünde olmaz.
- Kombin stoktaki ZAEE ürünlerinden bilinçli seçilir; yoğun baskıya sade alt. Görünür başka marka logosu yok.
- Zemin açık gri veya kırık beyaz, yumuşak ışık, hafif gölge. Fiyat, slogan yok; marka logosu ve ürün adı var (kullanıcı 27 Aralık'ta "bomboş, bize ait olduğu belli olsun" dedi). 1080x1920, altta ve üstte arayüz payı.
- Sitedeki bazı tam boy fotoğraflarda baskı yazısı kırık; yazıyı yakın çekimle karşılaştır, düzgün kareyi kullan.
- Puan: sadakat 25, retouch 20, kombin 20, kompozisyon 15, manken 10, ışık 10. 90 altı yayınlanmaz; baskı veya renk hatasında doğrudan ret.
- OpenAI anahtarı yok; kullanıcı formu reddetti, tekrar isteme.

## Referans: C (`001-be-different-siyah/C.png`)
Sıcak kırık beyaz zemin; solda baskılı yüz (genelde arka) üstte, diğer yüz altta, sağda tek yüzsüz manken. Sadece ürün ve kombin değişir; yerleşim, zemin, ışık, gölge, manken aynı kalır. Manken üstüne de yakın çekimden gelen net ürün giydirilir (`001-manken.py` içindeki `F2n`), böylece tam boy fotoğraf şart değil.

**27 Aralık akşamı:** günün kalan 2 Reels'i (002, 003) bu akşam çıkar (kullanıcı: "bugün paylaşılacakların hepsini bu akşam paylaşalım, bana başka şey sorma, sürekli devam et"). Kullanıcıya soru sorma; karar ver, sonucu yaz.

**Seçilen (kullanıcı, 27 Aralık 2026): büyük logolu, `yazili-2.png`** (`araclar/001-yazili.py` içindeki `Y2`): ZAEE logosu arkada boydan boya, manken önünde (boyun logodaki E'ler arasındaki boşluğu kapatır), altta ürün adı ve site adresi. Her üründe aynı düzen; açık renkli üründe okunurluğa bak. Günde 3: 09:00, 13:00, 19:00 (kullanıcı, 27 Aralık 2026).

## Her gün
1. `kayit.csv`: son 30 günde çıkan ürünü alma, aynı kombin altını arka arkaya kullanma. Hesaptaki son gönderilere bak: n8n `yjwnZAR26Q0PenTx` (manual, webhook, body `ara: ["lofi"]`, yalnızca "Yalnızca Gönderiler" düğümünü oku). O saatin Reels'i çıktıysa bitir. Aynı gün üç farklı ürün ve kategori.
2. Ürün: `products.xml` ve ürün sayfası; ön siparişte olmayan, en az 3 bedeni stokta, net ön ve arka fotoğrafı olan, başka marka, kulüp, sanatçı, karakter veya film logosu taşımayan ürün.
3. Görsel: `bash araclar/kurulum.sh <boş scratchpad klasörü>`, sonra o klasörde: `tara.py` (yeni ürünler, renk başına stoklu beden ve fotoğraf sayısı), `sheetk.py çıktı.png <sıra...>` (fotoğraf tablosu). **Önce beyaz zeminli hazır ön VE arka çekimi olan ürünleri seç** (Angel Pullu, Desert Soul Füme, NMT CLTIVE Siyah/Füme vb.). Ön/arka `image_3840` dosyasını `k/<ad>_3840.webp` olarak indir, `k/` içinde `python3 ../cut.py ../isnet.onnx <ad...>`, `kur.py` içindeki U'ya ürünü ekle (V = ön yaka iç kenarı, ızgaralı yakın çekimle oku), `python3 kur.py <no>`. Kot: buz veya gri; stokta olanı kullan, dönüşümlü. Yeni alt parça gerekirse n/ altına aynı kesimden ekle. Tam boyda ve yakından bak (yaka, eller, kot kalçası, baskı), kaynakla karşılaştır, puanla. 90 altı veya baskı/renk hatası varsa başka ürüne geç; olmuyorsa o saat paylaşma ve kullanıcıya yaz. Armalı/kulüp logolu ürünleri alma (Kontrast Dikiş hoodie dahil).
   n8n akışında Instagram işleme beklemesi 150 sn (60 yetmedi, 27 Aralık); sonucu ~175 sn sonra oku.
4. Müzik (kullanıcı 27 Aralık akşamı: "Instagram'daki seslerden seç, aynı sesi iki kere tekrar etme"): Instagram'ın resmi ses servisinden, `audio_id` ile. `araclar/ses.py` sıradaki kullanılmamış sesi verir; ürünün havasına göre üçünden birini seç. HER REELS'TE FARKLI SES, bir kez kullanılan bir daha asla kullanılmaz: yayından sonra `ses.py <audio_id> <Reels no>` ile işaretle, push et. 8'den az kalınca n8n `yjwnZAR26Q0PenTx` ile yeni ara (body: {"ara":["trap","..."]}, yalnız "Müzik Ara" düğümünü oku, erişim anahtarı içeren adresleri yazma) ve sesler.csv'ye ekle: sözsüz/instrumental, daha önce zaeeculture kaydırmalı görevinin kullandığı Drift Skunk, Phonk, Boom Bap hariç. Ses kabul edilmezse sıradakine geç. `muzik.py` artık kullanılmaz. Video sessizdir, Pinterest'e de sessiz gider (Instagram müziğinin izni Pinterest'i kapsamaz).
5. `reel.py gorsel.png reel.mp4`: 10 sn, 1080x1920, 10 MB altı. İlk ve son kareye bak. `NNN-konu/` altına push et, commit numaralı raw adresin aynı bayt olduğunu doğrula.
6. Açıklama: bir kısa doğal cümle, 3-5 hashtag, her gün farklı. Fiyat, mağaza stoğu ve uydurma bilgi yok.
7. Saatinde, hemen öncesinde `stok.py <ürün ve kombin linki>`; ana ürün tükendiyse paylaşma. Yayın: n8n `Ep1SJEwG6eDhBRJi` (manual, webhook, body: publish true, hesaplar ["zaeestudio","zaeeculture"], video_url, caption, audio_id; iki taslak da hazır olmadan hiçbiri yayınlanmaz). publish true değilse yalnızca taslak dener. Hata veya belirsizlikte önce iki hesaba da bak (zaeeculture: n8n `KaW07cMi6zVVe90b`), yalnızca eksik olana gönder.
8. `kayit.csv` ve push; kullanıcıya görsel ve link, 2-4 satır.
9. Pinterest (kullanıcı: "Pinterest'e de eklemeyi unutma"): Instagram linki doğrulandıktan sonra aynı mp4 `upload_asset` (video, 10 MB altı), `create_pin`: hesap 9009be79-ad9f-43f2-975a-e09d59cd17d5, ürüne uygun pano (tişört 984247762253750254, hoodie ve zip 984247762253757338, kazak ve mont 984247762253771720, pantolon 984247762253790846, eşofman 984247762253762109), ürün linki, kapak = görselin raw adresi, idempotency_key `reels-<media_id>`. Fiyat yok. Sonra n8n tablosu ngGQX2g5B7erXKF5'e (projectId cqXJCquYSIPMkXL8) `paylasildi` satırı ekle; Reels pin görevi aynı videoyu ikinci kez atmasın.

## Pinterest metin dili (27 Aralık 2026 akşamı)
Kaynak: pano düzeni oturumunun ilettiği marka kılavuzu ve hafızadaki `pinterest-dili` notu. Görev metnindeki "bir küçük İngilizce ifade, sokak markası dili" satırının yerine geçer; yalnız Pinterest başlık ve açıklamaları için.
- Görsele bakıp ürünün gerçek tasarımını, kesimini, dokusunu, nakışını, rengini anlat. 1-2 doğal cümle, 3-4 ilgili etiket.
- İngilizce yalnız ürün adı, moda terimi, koleksiyon adı. Slogan, zorlama jargon, edebi anlatım, doğrulanmamış bilgi, tekrar eden kalıp yok.
- Örnek: "Star Taşlı Beanie, Bordo | ZAEE" / "Yıldızın tamamı taş kaplı, zemin bordo örgü."
- Bekleyen pinlerin başlıkları değişti: çift kontrolünü başlıkla değil görsel adresi veya ürün linkiyle yap.

## Pinterest hızı (27 Aralık 2026 gecesi)
Pano düzeni oturumunun ilettiği kullanıcı isteği: "yavaş yavaş sırayla yapsınlar, spam falan yemeyelim". Pin atmadan önce bir kez list_pins (status deferred, sonra queued) bak; bekleyen varsa doğrudan atma, create_schedule ile en az 10 dakika aralıklı boş bir saate koy. rate_limited olan pini yeniden gönderme, PinBridge kendisi dener. Spam uyarısı veya silinmiş pin görürsen dur, kullanıcıya yaz. Instagram paylaşımını bu bekletmez.
Pano (kullanıcının 27 Aralık pano düzeni; görev metnindeki Accessories kuralının yerine geçer): günlük tek bere pini ZAEE Beanies 984247762254046171 panosuna gider, Accessories'e değil. Tişört 984247762254046103, taşlı hoodie/zip/eşofman 984247762254046104, Art Collection 984247762254046105.
Not: 27 Aralık'ta Signature Premium Beanie'nin 10'dan fazla renk pini çıktı; yeni bereden önce list_pins ile çıkan renklere bak, gerekirse başka bere modeline geç.

## Pinterest sınırı kalktı (28 Aralık 09:52)
Kampanya sohbeti, kullanıcının "herkes normal günlük rutinine dönsün, sayıya takılmayın" dediğini iletti: 65'lik günlük pay bitti. Her Reels'in pini ve günlük bere yine atılır; create_schedule ile, list_schedules'ta (status scheduled) en az 10 dakika boş olan bir saate.
Yayında n8n çağrısı onay penceresi açabiliyor; cevapsız kapanırsa hiçbir şey yayınlanmaz. Önce search_executions ile bak, sonra tekrar gönder.

## Önceden onaylı zamanlı yayın (28 Aralık; kullanıcı: "pencere şimdiden açılsın, bir daha dönemem")
n8n `Ep1SJEwG6eDhBRJi` artık body'de `stok_url`, `renk` (sitedeki adıyla) zorunlu, `zaman` (UTC ISO, saatten 3 dk önce) isteğe bağlı alır. Saatinde kendisi yayin.json'a ve o rengin stoğuna bakar (en az 2 beden), sonra paylaşır. Yayınları kullanıcı uygulamadayken toplu kur, pencereyi beklemesin.
Durdurma: kullanıcı "durdur" derse yayin.json'u {"dur": true} yapıp push et (en geç 5 dk önce); bekleyen yayınlar çıkmaz.
28 Aralık: 13:00 Sakura = çalışma 4115, 19:00 Angel Füme = 4116 KURULDU. 11:43 ve 17:43 çalışmaları bunları YENİDEN YAYINLAMAZ.

Bere pini: `araclar/bere.py` (scratchpad'de y.py, d.py yanında çalışır) büyük logolu 2:3 düzeni kurar; yakın çekimler kumaşın içinde kalsın, beyaz boşluk girmesin. Çıktılar `bere/`. 28 Aralık'ta tüm bere renklerinin tek pini zaten çıkmıştı; stoğu olan ve son günlerde çıkmamış renkle yeni görsel yapılır.

28 Aralık Pinterest takvimi dolu. Boş saatler: 29 Aralık 21:33 (Angel Füme pini için), 22:23. Sakura pini 29 Aralık 20:30'da. Planlamadan önce yine list_schedules'a bak.

## Zamanlı yayınlarda çalışma görevi (28 Aralık akşamı)
29 Aralık'ın üç Reels'i KURULU: 09:00 = 4363, 13:00 = 4364, 19:00 = 4365. 07:43, 11:43, 17:43 çalışmaları kurulu olanı YENİDEN YAYINLAMAZ; kayit.csv'deki n8n numarasına bakar: "waiting" ise bekler ve saatinden ~3 dk sonra (send_later) linkleri okur, sonra ses.py, kayit.csv, n8n tablosu, Pinterest pini, kullanıcıya bildirim. Hata verdiyse nedenini okuyup eksik hesabı tamamlar.
Boş vakitte (en iyi 17:43 çalışması) ERTESİ günün üç Reels'i hazırlanır ve `zaman` ile hemen kurulur; böylece onay pencereleri kullanıcının uyumadığı saatte açılır.

Boş pin saatleri (29 Aralık 09:05 itibarıyla): 2M Motive için 30 Aralık 21:20, Diş Triko için 30 Aralık 20:12. Önce yine list_schedules'a bak.

30 Aralık KURULU (29 Aralık 17:52): 09:00 = 6257 (016), 13:00 = 6258 (011), 19:00 = 6259 (017). Videolar commit fff4c99bb7929804e2f5634e1bd216a22c320ad1.

Boş pin saatleri (30 Aralık 09:05): ekose gömlek için 30 Aralık 23:25, bere için 30 Aralık 23:55 veya 31 Aralık 10:41, bordo cropped için 31 Aralık 15:00 veya 18:15. Önce list_schedules'a bak.

31 Aralık KURULU (30 Aralık 18:23): 09:00 = 7915 (018), 13:00 = 7917 (019), 19:00 = 7918 (020). Videolar commit 2cae11daffc0d082f0a08a5d0c39c007b469b39f. YENİDEN YAYINLAMA.

Boş pin saatleri (30 Aralık 19:05): 1 Ocak 01:32 ve 02:32 (İstanbul); 31 Aralık dolu. Önce list_schedules'a bak.

## Boyun görünsün (kullanıcı, 31 Aralık 2026: "adamın boynu görünmüyor ya kötü durmuş üstü")
Sonra: "Boynu uzatma, hoodie havada durmasın, omza otursun." Boyun UZATILMAZ. Kapüşonluda kur.py'de `kap=(kapüşonun omza değdiği satır, .5)` kapüşonu mankende omza indirir, `boyun=22` ile çene kapüşondan kurtulur (cropped için fh=1135). Soldaki ürün fotoğrafları değişmez. Her kapüşonluda uygula, yakından bak.
31 Aralık: eski yayınlar 7917 ve 7918 iptal; yayin.json {"dur": true} yapıldı ve ÖYLE KALIR. Yeni yayınların durdurma dosyası artık `yayin-2.json` ("dur": true yapmak hepsini, "iptal" listesine video yolu yazmak tek yayını durdurur).

31 Aralık YENİDEN KURULDU: 13:00 ve 19:00 numaraları kayit.csv'de; 7917, 7918, 8962 iptal.

## Pinbridge (31 Aralık 20:08)
Kullanıcı planı yükseltti, istekler açık. Pinler yine her Reels'ten hemen sonra planlanır. 019 = 2 Ocak 14:17, 020 = 2 Ocak 15:23 planlandı. 31 Aralık beresi atlandı, telafi yok; 1 Ocak 11:43'te günlük bereyle devam.
Bere seçerken: Star Lacivert 29-30 Aralık'ta çıktı; Zstudio renkleri, Star Pembe 02 ve Star Siyah 1 Ocak'ta başka sohbetlerin takviminde.
Boş pin saatleri (İstanbul, 31 Aralık 20:08): 2 Ocak 16:15 civarı ve sonrası. Önce list_schedules'a bak.

1 Ocak KURULU (31 Aralık 17:50): 09:00 = 9503 (021), 13:00 = 9504 (022), 19:00 = 9505 (023). Videolar commit 0c10ae16bd440cfd092c9454f9a4c5f0b15cfc2e. YENİDEN YAYINLAMA. Pinleri yayından sonra: 021 Hoodies, 022 Rhinestone, 023 Hoodies panosu.
2 Ocak adayları: ZAEE Basic Cropped Lacivert, Raglan Saks/Pembe, 2M Motive Pembe, Kontrast Siyah. Desenli Triko Siyah'tan toplam 2 adet kaldı, alma.

## Pinterest yavaşlaması (1 Ocak 2027 gecesi, "reels Pinterest" sohbeti iletti)
Kullanıcı: "Şimdi herkes yavaşlasın Yarın sabah 09.00'da tekrar herkes kendi hızına dönsün". Yavaşlama yalnız 1 Ocak 09:00'a kadardı; sonra normal hız: her Reels'e 1 pin + günlük bere, diğer pinlerle en az 10 dk ara. deferred / rate_limited pini yeniden gönderme. 019 (2 Ocak 14:17) ve 020 (2 Ocak 15:23) pinleri yerinde kalır.
Pinterest takvimi 1 Ocak 09:05'te 6 Ocak'a kadar dolu (10 dk kuralıyla). Ayrılan boş saatler, 6 Ocak İstanbul: 021 = 08:20 (planlandı), 022 = 10:10 (planlandı), 1 Ocak beresi = 18:25 (planlandı), 023 = 13:45 (planlandı). Önce list_schedules'a bak; daha erken boşluk açılırsa onu kullan.

2 Ocak KURULU (1 Ocak 17:54): 09:00 = 11100 (024), 13:00 = 11103 (025), 19:00 = 11104 (026). Videolar commit 41487f3681a275591a3297fb63cc5430e4ff98eb. YENİDEN YAYINLAMA. Pinleri yayından sonra: 024 Graphic Tees, 025 ve 026 Hoodies. Saatlik kontroller kuruldu.
3 Ocak adayları: Raglan Pembe, 2M Motive Pembe veya Mavi/Beyaz, Yıldız Triko Mor/Haki, Kontrast Lacivert (stok bak).
Boş pin saatleri (1 Ocak 19:05, İstanbul): 6 Ocak 16:25, 17:21, 18:45, 21:05; 7 Ocak 09:13, 09:33, 22:15 sonrası bakılmadı. Hızlı doluyor, önce list_schedules.
Boş pin saatleri (2 Ocak 09:05, İstanbul): 7 Ocak 01:10, 22:45, 23:05; 8 Ocak 03:10-08:50 arası tamamen boş, 10:15, 11:15, 12:10, 14:00. Önce list_schedules.
Bere: Signature renklerinin hepsi en az bir kez çıktı; 3 Ocak itibarıyla Spider (Siyah, Koyu Kırmızı) ve London (Pembe, Taşlı) sırada.
Boş pin saatleri (2 Ocak 13:05, İstanbul): 8 Ocak 18:15, 20:00; 9 Ocak 02:10-08:50 arası, 10:30, 12:05, 12:50. Önce list_schedules.
