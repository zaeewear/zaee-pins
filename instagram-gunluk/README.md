# zaeeculture günlük kaydırmalı

**Güncel düzen (kullanıcı, 27 Aralık 2026): aynı konseptte günde 3 kaydırmalı (13:00, 16:00, 19:00). Kapak ve kapanış dahil bütün sayfalar Pinterest'e de gider (kullanıcı aynı gün düzeltti: "Kapağını da eklemen lazım").**

Kullanıcının isteği (27 Aralık 2026): her gün 19:00'da (İstanbul) zaeeculture Instagram hesabında 5-8 sayfalık, 1080x1350 özgün bir kaydırmalı. İlk tasarım (001) onaylandı; sonrakiler onay beklemeden çıkar. "Durdur" derse biter.

## Kurallar
- Yalnızca stoktaki ürünler (en az 3 beden), sitedeki gerçek isim, fiyat (indirimli fiyat varsa o) ve renk. Uydurma ürün, fiyat, indirim yok. Ön sipariş ürünleri ve başka marka, kulüp, karakter, film logolu ürünleri alma (HRD/HRDSTN kendi markamız).
- Son 14 günde `kayit.csv`'de veya hesapta geçen ürünü tekrar kullanma. Yeni ürünlere öncelik ver, kategoriler dengeli olsun.
- Ürün seçmeden önce hesabın son gönderilerinin açıklamalarını oku; başka sohbetler de paylaşıyor (24 Aralık'ta Art Collection, Star, Signature, Wingspan çıktı).
- Ürün fotoğrafının rengi, baskısı, kesimi, logosu değiştirilmez; yalnızca arka plan alınır. Yapay zekâ ile ürün üretilmez.
- Dil: arkadaş gibi, kısa, marka ağzından ("bizim favorimiz"). "Bu markayı keşfettim" yok. Klişe, abartı, emoji yığını, baskıcı satış yok. Açıklama ve 3-8 hashtag her gün farklı.
- Konular: Hoodie önerisi mi istiyorsun? / Fiyatlarıyla kombin yapalım / Bir pantolon üç kombin / Hangi hoodie senin tarzın? / Kış kombinleri / Sevgilinle kombin / Haftanın favorileri / Baggy arıyorsan doğru yerdesin / Pinterest kombinleri... Mevsime ve stoğa göre yenilerini üret, arka arkaya benzer konu yok.

## Tasarım
Krem ve soluk renkli kâğıt doku, beyaz kenarlı kesim, kalın dar Bricolage başlık, mavi tükenmez el yazısı (Caveat), küçük oklar, bantlı fotoğraf, orijinal logo. Aynı aile, ama her gün farklı yerleşim ve renk; 001'i kopyalama. Kapak, ürün sayfaları, etkileşim sorusu olan kapanış.

## Adımlar (`araclar/`)
1. Çalışma klasörüne araçları kopyala. `products.xml`'i https://zaeegiyim.com.tr/products.xml adresinden indir. `katalog.py` → `kat.json`. `sheet.py çıktı.jpg <sıra no...>` → fotoğraf tablosu, tek tek bak.
2. Dekupe modeli: https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx → `isnet.onnx`. `cut.py` içindeki W listesini değiştir, sonra `sticker.py <kodlar>`. Yarı saydam veya yırtık kesimi kullanma.
3. Yazı tipleri github.com/google/fonts `ofl/` altından: `fonts/b.ttf` BricolageGrotesque, `c.ttf` Caveat, `i.ttf` InstrumentSans. Logo: https://cdn.myikas.com/images/theme-images/d8c59d26-a08b-4a71-9bcd-1bf35e1a461d/image_1080.webp → `t/logo.png`. `t/<kod>.jpg` bantlı fotoğraflar için `src`'den küçültülür. `out/`, `st/`, `src/`, `cut/`, `t/` klasörlerini aç.
4. `yap.py` sayfaları kurar, `cek.js` görüntüyü alır. Her sayfaya tam boyda bak: yazım, çakışma, kesim, fiyat.
5. Görselleri `instagram-gunluk/NNN-konu/1.jpg...` olarak bu dala push et, raw adreslerinin 200 ve aynı bayt olduğunu doğrula.
6. Paylaşmadan hemen önce stok ve fiyatı siteden yeniden oku: `dogrula.py <sıra>:<renk> ...` (indirim varsa son değer geçerli).
7. n8n `sGClwXljBRyilAiq` (manual, webhook, body: publish true, image_urls, caption). Durumu get_execution ile izle. Hata ya da belirsizlikte yeniden göndermeden önce `KaW07cMi6zVVe90b` ile hesaptaki son gönderilere bak, çift paylaşım yapma.
8. `kayit.csv` güncelle, commit, push. Performans: n8n `wDFEnKj22oba5nyN` (salt okunur, beğeni ve yorum; erişim ve kaydetme için Facebook bağlantısında instagram_manage_insights izni eksik).

## Pinterest (kullanıcı, 27 Aralık 2026: "Her gün Instagram'dan sonra Pinterest'e de at")
Instagram gönderisi çıktıktan hemen sonra kapak hemen `create_pin`, kalan BÜTÜN sayfalar (ürün sayfaları ve kapanış) `create_schedule` ile 10 dakika arayla. Yalnız kapağı atıp bırakma; toplu gönderme de yok (hız sınırı). Kapağın "kaydır" yazısı ve oku olmayan hali `kapak-pin.jpg` olarak kaydedilip pinlenir. Bu pinler ekstradır, günlük sınır için bekletilmez; ama hesapta Pinterest'ten silinmiş pin, spam veya engel uyarısı varsa atma, kullanıcıya yaz.
- Hesap 9009be79-ad9f-43f2-975a-e09d59cd17d5. Pano: kapak ve kapanış ÜRÜN ÖNERİLERİ 984247762253750389; hoodie ve zip 984247762253757338; kazak, mont, ceket 984247762253771720; pantolon ve jean 984247762253790846; eşofman 984247762253762109; tişört (taşlı dahil) 984247762254046103; taşlı veya pullu hoodie, zip, eşofman 984247762254046104; Art Collection 984247762254046105; tek bere 984247762254046171, cap 984247762254046172, bardak 984247762254046173 (taşlı bere dahil); çoklu aksesuar, çanta, bileklik, parfüm 984247762253782496. Aynı pin iki panoya atılmaz.
- Görsel raw adresi, link ürün sayfası (kapanışta ana sayfa), başlık "Ürün, Renk | ZAEE", kısa açıklama, 3-5 hashtag, alt metin. Açıklama dili (27 Aralık 2026 marka kılavuzu, hafızadaki `pinterest-dili` notu; öncekinin yerine geçer): Türkçe, doğal, tasarım odaklı; ürünün gerçek kesimini, dokusunu, grafiğini, taşını, rengini görsele bakarak anlat. Slogan, zorlama jargon, İngilizce kapanış cümlesi, tekrar eden kalıp, doğrulanmamış bilgi yok; İngilizce yalnız ürün adı ve moda terimi. 3-4 ilgili etiket. Örnek: "Yıldızın tamamı taş kaplı, zemin bordo örgü. #zaee #taşlıbere #beanie #bordo". Çift kontrolünü başlıkla değil ürün linki veya görsel adresiyle yap (başka sohbet başlıkları değiştiriyor). Metinde fiyat yok.
- **Hız (28 Aralık 2026'dan itibaren, "hemen pinle" ifadesinin yerine geçer):** 27 Aralık gecesi Pinterest rate_limited verdi. Önce tek `list_pins` ile bak: silinmiş pin veya spam uyarısı varsa dur, kullanıcıya yaz; queued/deferred birikmişse sıranı ileri al. Kapağı Instagram'dan hemen sonra at, kalan sayfaları `create_schedule` ile en az 10 dakika arayla sırala. rate_limited olanı yeniden gönderme. Zaman aşımında tekrar göndermeden önce `list_schedules` ile bak (create_schedule'da tekrar koruması yok).
- Kullanıcı 28 Aralık 09:52'de günlük pay sınırını kaldırdı ("sayıya falan takılmayın, normal günlük rutininize geri dönün"): kapak ve kapanış dahil bütün sayfalar pinlenir, hız kuralı (en az 10 dakika ara, önce `list_schedules`, başka pinle aynı dakikaya koyma) geçerli.
- Doğrudan atılan pinde idempotency_key `zaee-ig-NNN-<sayfa>`. Bir dakika sonra tek `list_pins` ile doğrula. Zaman aşımında aynı anahtarla gönder.

## Müzikli Reels (kullanıcı, 27 Aralık 2026: "her gün bir tane videolu paylaş", kaydırmalılara ek)
Instagram bağlantısı müziği yalnızca Reels'te kabul ediyor (fotoğraf ve kaydırmalı taslağı reddedildi, denendi). Günde 1, akşam çalışmasında, günün en iyi kaydırmalısından.
1. Sayfaları kapakta "kaydır" yazısı ve oku olmadan yeniden kur. `reel.py <sayfa klasörü> <çıktı.mp4>` (7 sayfa için; sayfa sayısı değişirse `range(1,8)` ve `i<6` değerlerini değiştir). Karelere bak, `NNN-konu/reel.mp4` olarak push et, adreste commit numarasını kullan.
2. Şarkı: n8n `c3g7alXvgFPvkjuv` (deneme akışı, yayınlamaz) `ig_audio` uç noktası, arama parametresi `search_query`; arama olmadan o günün trend listesi gelir. Ürünün ruhuna göre: hoodie/streetwear Drift Skunk 1039098790480932, Phonk 643389928404502, Boom Bap 1035303666061396; sanat serisi Beethoven Moonlight Sonata 550177149656126, Satie Gymnopedie 1 271420880465004; sakin lofi/piyano Lofi Street 544713431841568, Peaceful Piano 2477944699150252. Üst üste aynı şarkı yok. Dinî, siyasi, yas veya küfürlü şarkı kullanma; şarkıları dinleyemiyoruz, adına ve türüne bak.
3. Paylaşım: n8n `KcNtZoonNT26dL2N` (manual, webhook, body: publish true, video_url, audio_id, caption). Açıklama kaydırmalıdakinden farklı. Belirsizlikte `KaW07cMi6zVVe90b` ile bak, çift paylaşma.

## Günlük bere pini (kullanıcı onayladı, 27 Aralık 2026)
Kaydırmalılara ek, günde 1 bere pini, yalnız Pinterest. 12:20 çalışmasında kendi tasarım dilimizle, her gün farklı yerleşimle hazırlanır (`yap-bere.py` örnek), `bere/<tarih>/` altına konur. Modelimiz LONDON Premium Beanie, stoktaki renkler sırayla; hepsi dönünce stoktaki başka bereler. Önce `list_schedules` ve `list_pins` ile aynı ürün ve rengin o gün çıkmadığına bak. Tükenmiş renk ve ünlü yüzü kullanma. Pano ZAEE Beanies 984247762254046171 (taşlı renkler dahil). Metinde fiyat yok.
- 27 Aralık akşamı LONDON: Pembe, Beyaz, Taşlı, Desen 02.
- 28 Aralık: Signature Lacivert (Zstudio Koyu Kırmızı o gün başka sohbette vardı; görseli hazır, sonraya kaldı).

- 30 Aralık: Signature Taşlı (bordo).
- 31 Aralık: Zstudio Siyah ve Şeker Pembesi (pin 6 Ocak 09:33).
- 1 Ocak: Star Pembe ve taşlı Pembe 02.
- 2 Ocak: Signature Bordo ve Star Bordo (pin 7 Ocak 23:45).

## Hazır bekleyenler
2 Ocak: 019 çıktı. Kalan konular: 020 (16:00) uzun kollu tişört: 1024 Raglan, 1088 Script Raglan, 1104 VNM Flame, 1083 Be Different. 021 (19:00) ceket ve mont: 1060 şişme mont, 1067 Biker deri, 138 yağmurluk, 783 worker, gerekirse 1080 kot ceket (cepteki turuncu etikete yakından bak). Akşam Reels'i Phonk olmasın.
318 Biye Geçişli Deri Ceket'te Nike işareti var, kullanma.
- Sıradaki yeni no 020.

**YAZI DİLİ (kullanıcı, 1 Ocak 2027):** "yazıları daha güzel daha ürün odaklı yap örnek Taşlı eşofman mı arıyosun gibi ... saçma sapan yazılar yazma biraz merak uyandırsın". Başlıkta ürünün türü geçsin; aranan şeyi sor ya da üründe gerçekten görünen bir detayla merak uyandır. Ürünü anlatmayan espri yok. Bere, Reels ve pinlerde de böyle.
998 yamalı jean'de başka marka ve karakter logoları var, kullanma.

**Pinterest durumu (1 Ocak 12:30):** PinBridge açık. Silinen pin 6 (artarsa dur, kullanıcıya yaz). Hesap saatte yaklaşık 8 pin kaldırıyor; takvim 5 Ocak'a kadar dolu, o yüzden pinler yalnız 10 dakika kuralına uyan boş yerlere konur. 31 Aralık'ın 22 pini ve 1 Ocak beresi sıraya girdi (1 Ocak 22:27 - 6 Ocak 21:15).
016, 017 ve 018'in bütün sayfaları sırada (1 Ocak 21:27 - 7 Ocak 22:25). 019'un pinleri ve 2 Ocak beresi 6 Ocak 07:45 - 8 Ocak 20:25. Takvim çok dolu (günde yaklaşık 150 pin, bütün sohbetler); ilk rahat boşluklar 8-10 Ocak. list_schedules 200'er sayfa sayfa okunmalı, yoksa dolu saat boş görünür.
Ürün seçerken sayfanın `<title>` etiketine ve adresine de bak: adı temizlenmiş bazı ürünlerde hâlâ "(Ön Sipariş)" yazıyor (938, 939, 1048), bunları kullanma. Verona gömlekte başka marka nakışı var, kullanma.
30 Aralık sabahı silinen 4 logo pinini (balık, selçuk, kedi, simit) kullanıcı kendisi sildi: "Ben sildim onlar kötüydü". Pinlemeye engel değil.
29 Aralık'ta Pinterest gün boyu rate_limited verdi (hesap saatte yaklaşık 8 pin kaldırıyor, bütün sohbetler toplam). Kapak gönderiden sonra, kalan sayfalar geceye, boş dakikalara sıralandı. Pin sıralamadan önce o saatlerin yoğunluğuna bak.

## Yayınlananlar
- 001, 27 Aralık 2026: https://www.instagram.com/p/DhdBr_kiozI/
- 002, 27 Aralık 2026: https://www.instagram.com/p/DhdEqGmiiOq/
- 002 Reels, 27 Aralık 2026 (Drift Skunk, Company Money): https://www.instagram.com/reel/DhdGjPmObWq/
- 003, 27 Aralık 2026: https://www.instagram.com/p/DhdT-Zcinvs/
- 004, 28 Aralık 2026: https://www.instagram.com/p/DhfQNOwCmF2/
- 005, 28 Aralık 2026: https://www.instagram.com/p/DhfrM-Uio71/
- 004 Reels, 28 Aralık 2026 (Boom Bap 1035303666061396): https://www.instagram.com/reel/DhgVVjHByG3/
- 006, 28 Aralık 2026: https://www.instagram.com/p/DhgVa_fitHM/
- 007, 29 Aralık 2026: https://www.instagram.com/p/Dhh1nhiCloC/
- 008, 29 Aralık 2026: https://www.instagram.com/p/DhiVAiLCu5x/ (pinleri 18:08 ve gece 01:22-04:07 arası sırada)
- 009, 29 Aralık 2026: https://www.instagram.com/p/DhiefqHCmS4/ (pinleri 19:26 ve gece 04:37-08:02 arası sırada)
- 009 Reels, 29 Aralık 2026 (643389928404502): https://www.instagram.com/reel/Dhieej6h5J8/
- 010, 30 Aralık 2026: https://www.instagram.com/p/Dhks687G9QJ/ (pinleri 16:18 ve gece 23:08-01:22 arası sırada)
- 011, 30 Aralık 2026: https://www.instagram.com/p/Dhk3oAmmwcS/ (pinleri 18:10 ve gece 01:50-03:22 arası sırada)
- 012, 30 Aralık 2026: https://www.instagram.com/p/DhlD2zBG85d/ (pinleri 19:30 ve gece 03:37-07:25 arası sırada)
- 010 Reels, 30 Aralık 2026 (Lofi Street 544713431841568): https://www.instagram.com/reel/DhlEQEgu4tR/
- 013, 31 Aralık 2026: https://www.instagram.com/p/Dhm6ZMciiw9/
- 014, 31 Aralık 2026: https://www.instagram.com/p/Dhne5jmirJZ/
- 015, 31 Aralık 2026: https://www.instagram.com/p/DhoCr6Xinw6/
- 015 Reels, 31 Aralık 2026 (Drift Skunk 1039098790480932): https://www.instagram.com/reel/DhoCmdAPntj/
- 016, 1 Ocak 2027: https://www.instagram.com/p/Dhp9E--iqCJ/
- 017, 1 Ocak 2027: https://www.instagram.com/p/DhqEI2LChhV/
- 018, 1 Ocak 2027: https://www.instagram.com/p/DhqabXsig2K/
- 016 Reels, 1 Ocak 2027 (Phonk 643389928404502): https://www.instagram.com/reel/DhqaZ60R0yy/
- 019, 2 Ocak 2027: https://www.instagram.com/p/DhsHh8slGHn/
