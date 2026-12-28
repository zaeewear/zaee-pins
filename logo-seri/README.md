# ZAEE logo serisi

Gece 00:00-08:00 yapabildiğin kadar özgün logo üret (her görselde tek tasarım), kullanıcının onayladıkları gündüz Pinterest'e (pano: ZAEE Design Lab, 984247762253753471).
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
- ONAYSIZ PİN YOK (kullanıcı, 28 Aralık 01:00): "sabaha kadar yapabildiğin kadar logoyu yap, ben sabah ona göre onay verdiklerimi atarsın". Gece yalnız üretim; yalnız kullanıcının bu sohbette onayladıkları gündüz teker teker çıkar.
- 28 Aralık günü logo payı 2 pin: kuyruktaki ZAEELOOM + 10:35'te 1 ONAYLI logo (Kampanya kolajları sohbetinin aktardığına göre kullanıcı hesabı günde 65'e tamamlatıp herkesi orantılı azalttı). O gün başka logo pini atılmaz; kullanıcı bu sohbette başka derse o geçerli. Kalan onaylılar sonraki günlere.
- rate_limited olan pin yeniden gönderilmez.

## Kalite dersi (28-29 Aralık)
Kullanıcı 28 Aralık 01:13: "Yaptığın logolar çok kötü durdur"; aynı gün 23:54: "logolara başla". Sayı değil kalite: turda 1 tasarım yeter.
İyi yön: yazıyla nesneyi birleştiren tek güçlü fikir (ör. gövdesiyle Zaee yazan yılan), gerçek 3D malzeme, kusursuz yakın plan. Hazır fontu düz dizmek yok.
09 ZAEEAIR (`araclar/air.py`, şişme mont) yarım: deniz yatağı gibi duruyor, kurtulmazsa bırak.
