# ZAEE logo serisi

Gece 00:00-08:00 yarım saatte en çok 2, gündüz 2 saatte 1 özgün logo (her görselde tek tasarım), doğrudan Pinterest'e (pano: ZAEE Design Lab, 984247762253753471).
Fikir: isimler ZAEE'den türer; çoğunda ZAEE'nin son E'si yeni kelimeyi başlatır (ZAEECLIPSE = ZAE + ECLIPSE).

## Kurallar
- Her logo bir öncekinden farklı teknik, renk, yazı karakteri ve kompozisyon. Metal/krom en fazla 6 logoda bir.
- Aynı şablon yeniden renklendirilmez. İsim okunur olmalı, ZAEE açıkça seçilmeli.
- Başka marka, grup, karakter, sanatçı işi taklidi yok. Yazı tipleri yalnız OFL (Google Fonts, npm @fontsource).
- Tam boy ve küçük boy (236 px) bakılır. Zayıfsa düzeltilir; yetişmezse o saat yayınlanmaz.
- Pin 2000x3000 JPG: `pin/NN-isim.jpg`. Mümkünse şeffaf PNG: `seffaf/NN-isim.png` (tişört baskısı için).
- Pin metni: ne göründüğünü anlatan 1-3 doğal Türkçe cümle; slogan, emoji, fiyat, "satışta" iddiası yok.
- kayit.csv her pinden sonra güncellenir.

## Kreatif direktör standardı (kullanıcı, 28 Aralık 2026)
Kaliteli ve premium bir streetwear markasıyız. Logo üreten araç gibi değil, ZAEE'nin kreatif direktörü ve profesyonel grafik
tasarımcısı gibi düşün. Basit, amatör, jenerik veya ucuz görünen iş çıkmaz. İlham: sanat akımları, moda, tipografi, mimari,
müzik, sokak kültürü; hiçbiri birebir kopyalanmaz. Kullanıcıdan konsept bekleme, yaratıcı risk al; kaliteden taviz yok.

Çizime başlamadan konsepti bir cümleyle yaz, yayından önce beş soruya da "evet" de. Biri "hayır" ise yayınlama, yeniden yap:
1. Premium bir markaya yakışıyor mu?
2. Öncekilerden gerçekten farklı mı (efekt, sembol, yazı stili, kompozisyon)?
3. Özgün ve akılda kalıcı mı?
4. Gören ilham alıp kaydetmek ister mi?
5. ZAEE'nin marka değerini yükseltiyor mu?

Hazır font olduğu gibi bırakılmaz: harfler kesilir, bükülür, birleştirilir ya da sıfırdan çizilir.
Aşağıdaki fikir sırası öneridir; daha güçlü fikir varsa o yapılır.

## Araçlar
- `pip install bpy fonttools brotli scipy pillow shapely opencv-python-headless` (Blender 3D, Cycles CPU)
- `araclar/eclipse_geo.py` 2D şekil -> yükseklik haritası, `krom_render.py` 3D render, `env.py` stüdyo ışığı, `poster.py` pin kompozisyonu.
  Scriptler çalışma klasöründe `f/new-rocker.ttf` ve `env.py` bekler; `fontlar/` içinden kopyala.

- `araclar/lib.py`: ortak kütüphane (yazı, sdf, ışık, gölge, saten nakış, kumaş, zarf bükme, bıçak çizgi). `club.py` şönil + keçe örneği.
- `araclar/denemeler.py`: 1000x1000 ön denemeler (club, studio, archive, eternal, rose). Bunlar taslaktır; tam boyda baştan işlenmeden yayınlanmaz.

## Marka brifi (kullanıcı, 28 Aralık 2026)
- Hepsi ZAEE'ye bağlı: ZAEE, ZAEECLUB, ZAEESTUDIO, ZAEECULTURE, ZAEEARCHIVE örnek; anlamlı, uluslararası duran yeni isimler türet.
- Her seferinde TEK tasarım, tek görsel. 20'li kolaj yapılmayacak (kullanıcı vazgeçti).
- Bir logonun yazısını, rengini, efektini değiştirip yeni diye sunma. Her biri farklı fikir, silüet, tipografi, kompozisyon.
- Hepsi metalik, gotik, yıldızlı, taçlı, armalı olmasın. Premium demek siyah, beyaz, altın demek değil; renkte cesur ol.
- Tişört, hoodie, nakış, baskıda kullanılabilecek GİYİLEBİLİR grafik olsun; galeri posteri gibi durmasın.
- Mockup, sunum başlığı, açıklama, dekoratif çerçeve yok. Uydurma kuruluş yılı, marka geçmişi, tescil işareti yok.
- Yönler: vintage/distressed baskı, özel lettering, blackletter, kaligrafi, heritage arma, spor kulübü, krom, cam, graffiti, nakış, halı,
  kumaş, retro motorsport, avangart, Y2K, minimal sembol, alışılmadık malzemeler. Liste sınır değil.

## Elenenler
`elenen/`: 02 ZAEECHO (çizgi poster), 03 ZAEERA (mimari harf). Kullanıcı beğenmedi, YAYINLANMAZ, benzeri yapılmaz.
`07-zaeetown-cizim.jpg`: düz çizim graffiti, asit yeşili/pembe. Kullanıcı: "çocuk çizmiş gibi", "kaliteyi çok daha fazla arttır". YAYINLANMAZ. Düz dolgu, çizgi film konturu, çiğ neon zemin yok; olgun palet, gerçek malzeme, ışık, derinlik.

## Fikir sırası (öneri; bitince yenilerini ekle)
2. ZAEEROSE: tram gül, old english yazı, pembe ve kırmızı
3. ZAEESTUDIO: kahve kumaşta buz mavisi iplikle kaligrafi nakış
6. ZAEETERNAL: sıfırdan çizilmiş sigil harfler (taslağı daha yoğun ve keskin olmalı)
7. ZAEERACE: retro motorsport, hız çizgileri, turuncu ve mavi
8. ZAEEYE: badem göz biçimine dolan harfler, ortada iris
9. ZAEEMBER: hot rod alevli harfler, turkuaz zemin
10. ZAEEICE: renk geçişi önünde kalın cam harfler (Blender)
11. ZAEEMINT: banknot gravürü ve giyoş çizgileri
12. ZAEEDREAM: 70'ler psikedelik harfler, daireyi dolduran lettering
13. ZAEERIOT: yırtık kâğıtlardan fidye notu kolajı
15. ZAEEUNITED: lale motifli dokuma futbol arması
16. ZAEE: kare kufi mantığında tek renk mühür
17. ZAEESIGNAL: flip-dot tabela
18. ZAEEFLUX: akan sıvı krom, açık renk zemin
19. ZAEEHEAT: ısı haritası renkleri

## Hazır bekleyen
- 07 ZAEETOWN `pin/07-zaeetown.jpg` (yeni 3D sürüm, idempotency_key "zaee-logo-07b"). Başlık: "ZAEETOWN, 3D Graffiti Lettering | ZAEE". Açıklama: "Vişne kırmızısı lake yüzeyli, krom çerçeveli keskin graffiti harfler. Son E'nin alt kolu oka dönüşüyor, altta parlak krom TOWN yazısı ve beton duvar var. #zaee #graffiti #lettering #streetwear" 

## Pin hızı (28 Aralık 2026, Pano düzeni sohbetinin aktardığına göre kullanıcı: "yavaş yavaş sırayla, spam yemeyelim")
- Göndermeden önce list_pins (status deferred, sonra queued). Kuyruk doluysa tasarımı yap, "Hazır bekleyen"e yaz, pini kuyruk boşalınca at.
- Aynı turdaki iki pin arasında en az 10 dakika (ikincisi create_schedule ile). Kuyruk açılınca birikenleri toplu atma.
- Kullanıcı 29 Aralık 00:02: "devam et kanka paylaşmaya aynı düzen". 29 Aralık 00:06'daki sert ret üzerine görevler kapatıldı; kullanıcı yön verene kadar yayın yok.
- rate_limited olan pin yeniden gönderilmez.

## Kalite dersi (28-29 Aralık)
Kullanıcı 28 Aralık 01:13: "Yaptığın logolar çok kötü durdur"; aynı gün 23:54: "logolara başla". Sayı değil kalite: turda 1 tasarım yeter.
29 Aralık 00:06: "içine sinmeyen, gerçek gibi durmayan, çirkin olan logoları yapma, yoksa silerim. Bu taşlı çok kötü, yılanlı da çok kötü." 08 ZAEELUX ve 10 ZAEEDEN elendi, YAYINLANMAZ; benzeri (taş dizme, yılan yazı) yapılmaz.
Ders: Claude'un kendi beğenisi yeterli ölçü değil. Kullanıcı görmeden pin yok; yön kullanıcının beğendiği örnekten alınır.
09 ZAEEAIR (`araclar/air.py`, şişme mont) yarım: deniz yatağı gibi duruyor, kurtulmazsa bırak.

## Güncel yön (29 Aralık 2026, 02:05) - önceki satırlarla çelişirse bu geçerli
- Kullanıcı: "Her yarım saatte bir tane paylaş", "Benden onay bekleme, veriyorum ben onayı", "yaptıklarının hepsini paylaş, sabah bakacağım". Yani gece yarım saatte 1, gündüz 2 saatte 1, onay beklenmez. Elenenler (02, 03, 07, 08, 10) yayınlanmaz.
- 12 referans verdi: eskitilmiş dikey gotik harf, çatlak baskılı futbol armaları, tek renk aşınmış mühür, kaligrafi, parlak pembe el yazısı, krom + peluş zıtlığı, halı dokulu harf, bandana kumaşından harf, kırmızı neon tag, krom kemerli yazı. Kopyalanmaz.
- Ders: güç harfin çiziminde ve gerçek baskı/mürekkep dokusunda. 2B baskı işçiliği (kazıma, serigrafi, nakış) 3D'den çok daha inandırıcı çıkıyor. 3D'ye ancak gerçek duruyorsa gir.
- Brif: her işte yeni fikir, yazı, renk, malzeme, silüet; sürekli siyah zemin/krom/altın yok; rastgele yıldız, taç, taş yok; küçük boyda okunan silüet; yapay zekâ işi gibi durmayan, gerçek tasarımcı eli.
- 11 ZAEE GRAVÜR (banknot kazıma, turuncudan turkuaza geçen mürekkep, bordo zemin): kazıma tekniği tekrarlanmaz.
- Fikirler: gece otobüsü tabelası gibi tipo baskı ZAEENIGHT; tek çizgi halinde kesintisiz at/harf; ıstampa ve pul estetiği ZAEEPOST; batik/shibori harf; marküteri ahşap ZAEESTUDIO; kesik kâğıt katmanları ZAEEDUNE; yarış numarası ZAEERACE; plak etiketi ZAEESOUND; tren bileti tipografisi; op-art kabarık ZAEEWAVE.

## Katalog ve pin sırası (29 Aralık 2026, 02:35) - geçerli düzen
- 100 logoluk dergi hazır: `katalog-pdf/zaee-100-logo.pdf` (111 sayfa). Kod: `katalog/` (m.py motor, b1-b4 tasarımlar, dergi.py dizgi). Çizim: `cd katalog; python3 b4.py 90` (CIK=çıktı klasörü).
- Sıradaki pinler `sira.csv` içinde, görselleri `pin/` klasöründe hazır. Her turda kayit.csv'de olmayan ilk satır atılır, idempotency_key "zaee-logo-<pin_no>". Metin hikâyeden yazılır.
- Sıra bitince katalogdan kullanıcının seçtikleri, seçim yoksa yeni fikir.

## SOKAK SERİSİ (29 Aralık 2026 sabahı) - TEK GEÇERLİ YÖN, yukarıdakilerin yerine geçer
- Kullanıcı katalog tarzı için: "Yaptığın logolar berbat, benim istediğim şeyler böyle değil, bak bu tarz" dedi ve aynı 12 referansı yeniden attı. Kumaş, nakış, obje resmi gibi duran işler BİTTİ. `sira-durduruldu.csv` YAYINLANMAZ.
- Tarz: siyah zemin, ortada tek güçlü ZAEE yazısı; dikenli krom gotik, parlak cam el yazısı, çatlak baskılı arma, halı harf, peluş + tel, aşınmış gotik, kaligrafi, krom tag.
- Motor `sokak/s.py`, tasarımlar `sokak/d.py` (`CIK=klasör python3 d.py diken`). İlk beş iş `sokak/cikti/`. Dikey gotik ve kaligrafi taslakları henüz zayıf, gösterilmedi.
- Bu beşi kullanıcıya gösterildi. Hangileri beğenildiyse yalnız onlar pinlenir; cevap gelene kadar yeni logo pini yok.
- 29 Aralık 09:36: kullanıcı beşini de beğendi ("Ha şöyle ya, bunları paylaş işte", "10 dakika arayla hepsini at"). 32 diken yayında; 33 peluş 09:47, 34 arma 09:57, 35 halı 10:07, 36 cam yazı 10:17 PinBridge'de planlı (yeniden gönderme; çıkınca kayit.csv'ye yaz). Devam: bu çizgide yeni işler, pin_no 37'den.
- STOK (kullanıcı 29 Aralık: "sen devam et, durma, sürekli hazırda beklet 10-15 tane logo"): `stok.csv` + `pin/NN-zaee-*.jpg`. Her saat stoktan sıradaki yayınlanır, satırı `kayit.csv`'ye geçer ve stoktan silinir. Stok 10'un altına inmeden yenisi eklenir. İkinci partinin tasarımları `sokak/e.py`; toplu bakış `cd sokak; F=e bash bak.sh ad1 ad2`, yakın bakış `yakin.py ad,x,y`.
- İSİMLER (kullanıcı 29 Aralık 10:00): logolara "ANKARA" yazma. Yalnız ZAEE yazıp durma; ZAEESTUDIO, ZAEEARCHIVE, ZAEECULTURE tarzı isimler kullan, yenilerini türet (`sokak/f.py`). Stokta isimli ve yalın işler karışık gider, aynı isim arka arkaya gelmez.
- 29 Aralık 10:03: kullanıcı "ekle bunları da Pinterest'e" dedi; isimli 10 logo 10 dakika arayla planlandı (`planli.csv`, 10:28-11:58). Yeniden gönderme; çıkanı `kayit.csv`'ye geçirip `planli.csv`'den sil. Planlılar bitmeden stoktan pin atma; 12:17'den sonra stoktan saatte 1.
- g.py `noir` (59) sönük kaldı, stoğa alınmadı.
- 29 Aralık 12:19: Pinterest hesap genelinde hız sınırına takıldı (rate_limited). 42 RACING (pin 160dd2ea-429f-46dd-bb18-dc361630053a) ve 58 RIOT (pin c5475eee-1b49-442c-819b-8a048a978a43) "deferred"; PinBridge kendisi yeniden dener, elle yeniden gönderme. Hesapta (diğer sohbetler dahil) deferred/rate_limited pin varken stoktan yeni logo atma. 10 dakikalık toplu dizme yapma, en az 1 saat ara.
- 29 Aralık 17:44: kullanıcı "devam et durma" dedi. Üstteki bekletme kuralı kalktı: hesapta kuyruk olsa da saatte 1 logo gönder. Yalnız kendi bekleyen logon 3 olduysa o saat ekleme. Bekleyenler `planli.csv`de (pin: ile yazılan doğrudan pindir); çıkınca `kayit.csv`ye geçir.
- h.py `system` (64) küçük boyda karanlık kaldı, stoğa alınmadı; parlatılırsa yeniden bakılır. Sıradaki boş no 67.
- 30 Aralık gece: kullanıcı "spesifik şeyler denemeye çalış" dedi ve 3 referans attı ("bunlar gibi biraz dene"): üst üste binen dikey eski İngiliz gotiği (eskimiş düz renk), tek renk aşınmış mühür arma (kalkan, defne, kurdele), çatlak forma armaları (kalkan ve oval). `sokak/j.py` bu yönde: 72 crew, 73 legacy, 74 division, 75 force. Bu yönde devam et, referansları ve gerçek kulüp/ülke armalarını kopyalama, yıl yazma. Okunur gotik font: manufacturing-consent.
- `yedek.csv`: hazır ama stok 15'i aşmasın diye ayrılan işler (67 flow, 69 territory, 70 heat, 71 tape). Stok 12'ye inince önce buradan al. i.py `ritual` (68) taş gibi durduğu için alınmadı. Sıradaki boş no 76.
- 30 Aralık sabah: `sokak/k.py` referans yönünün devamı: 76 dynasty, 77 union, 78 nomad. Stokta referans tarzı ile teknik denemeleri sırayla gidiyor. Sıradaki boş no 79.
- 30 Aralık 10:19: PinBridge 4 eski gece logosunun (balık, selçuk, kedi, simit) Pinterest'te artık olmadığını 09:57-09:58 arasında kaydetti; PinBridge üzerinden silinmemiş, kimin sildiği bilinmiyor. Kural gereği gönderim durdu, kullanıcıya soruldu. Kullanıcı "ben sildim" ya da "devam" demeden yeni logo gönderme; bu 4 pin dışında yeni silinme var mı diye bak. Sıradaki: 76 dynasty.
- 30 Aralık 11:21: kullanıcı eski garaj tabelası, motor kulübü ve yarış arması ekran görüntüsü attı: "Böyle şeyler dene biraz". `sokak/l.py`: 79 garage (paslı emaye), 80 motors, 81 speedway, 82 customs (önden klasik araba), 83 works (piston). Bu yönde araba, piston gibi çizimler serbest; gerçek marka (Gulf, BSA, Harley, Gotham vb.) ve yıl kullanma. Sıradaki boş no 84.
- 30 Aralık 14:25: silinen 4 pin sorusuna doğrudan cevap gelmedi ama kullanıcı "Hepsi çok iyi olmuş" dedi; baştaki "durma, onay bekleme" talimatına göre saatte 1 gönderim yeniden başladı. Bilinen silinenler: balık, selçuk, kedi, simit (4). Bu sayı artarsa yeniden dur ve yaz.
- 30 Aralık 16:00: `sokak/m.py`: 84 riders (retro kask), 85 ignition (buji), 86 highway (çöl yolu), 87 torque (lastik). Garaj kolu kullanıcı tarafından beğenildi ("Hepsi çok iyi olmuş"). Sıradaki boş no 88.
- **30 Aralık 16:40, DURDURULDU:** kullanıcı "Dur yeter bundan sonra ben sana örnek atınca sadece ona benzet yap şu an hafızada olanları paylaşamam" dedi. Saatlik görev kapalı. `stok-durduruldu.csv` ve `yedek-durduruldu.csv` yayınlanmaz; bekleyen 76 dynasty pini yayınlanmadan sıradan alındı. Yeni logo yalnız kullanıcı örnek atınca, o örneğe benzer yapılır; Pinterest'e yalnız kullanıcı isterse gider.
- 30 Aralık: kullanıcı numaralı listede 8-23 için "hepsi iptal" dedi (torque, territory, ignition, heat, asit, paradise, district, bandana, leopar, lav, holo, tekrar, kot, airbrush, metal, tape); `elenen/` klasöründe, yayınlanmaz. Kalan 1-7 (`secim/kalan-1-7.jpg`): dynasty, motors, highway, works, nomad, riders, speedway; bunlar da kullanıcı "paylaş" demeden gitmez.
- 30 Aralık: 1 dynasty, 6 riders, 7 speedway da iptal (`elenen/`). Kullanıcı onayıyla yalnız 80 motors, 86 highway, 83 works, 78 nomad saatte 1 yayınlanır.
- 30 Aralık 16:50: 4 works de iptal. Yayına giden son üç: motors (16:48), highway (17:50), nomad (18:50). Stok boş; yeni iş yalnız kullanıcı örnek atınca.

## ÖRNEK SERİSİ (30 Aralık 17:00'den beri geçerli yön)
- Kullanıcı 3 ekran görüntüsüyle 20'den fazla örnek attı: "hepsini bize göre ayarla, bana at, onay verdikten sonra paylaşacağız, çok dikkatli ol, sakın bozma". Onaysız pin YOK.
- `ornek/`: `r3.py` gerçek ışık (bpy/Cycles + polyhaven HDR), `hf.py` elle çizilmiş harfler, `o1`-`o6` tasarımlar, `dizi.py` numaralı liste. Onaya sunulanlar `onay/NN-ad.jpg`.
- 1-11 onaya sunuldu (17:35): disli, sivi, keskin, finest, alev, sessiz, kart, kemer, damga, serif, hiz. Kalanlar 12'den devam eder.
- Fotoğraf isteyenler (kaplan, eldiven, maske, kartal) SDXL-Lightning ile (openrail++) üretilip baskı işlenir; marka, yıl ve yaş sınırı logosu yazılmaz.
- 12-24 onaya sunuldu (18:30): kaplan, eldiven, maske, kartal, yildiz5, pembe, plaka, oval, capraz, duygu, tag, boya, nova. Kaplan/eldiven/maske/kartalın temel görseli yapay zekâ ile üretildi. Kullanıcı numara söylemeden hiçbiri paylaşılmaz.
- 31 Aralık 08:20: kullanıcı onay listesinden 12, 17, 18, 19, 22, 23 için "okey" dedi (pin/88-93, `planli.csv`). Diğer numaralar onaysız, paylaşılmaz. Sıradaki numara 94. PinBridge asistan istek hakkı 1900/2000, 4 Ocakta yenilenir: az sorgu yap.
