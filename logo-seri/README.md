# ZAEE logo serisi

Gece 00:00-08:00 yarım saatte 1, gündüz 2 saatte 1 özgün logo (İstanbul), doğrudan Pinterest'e (pano: ZAEE Design Lab, 984247762253753471).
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

## Fikir sırası (bitince yenilerini ekle)
1. ZAEECLIPSE: krom, oniks tutulma, taşlı halka
2. ZAEECHO: kemik zemin, tek mürekkep; ses dalgası gibi akan ince çizgiler kalınlaşıp harflere dönüşüyor
3. ZAEERA: bina gibi çizilmiş harfler (merdiven, kemer, pencere), kiremit cephe, sert güneş, kobalt vurgu
4. ZAEEDEN: nakış dokulu yılan, elma, krem ve yeşil iplik
5. ZAEEMBER: kömürleşmiş gotik harfler, kor ve kıvılcım
6. ZAEETERNAL: elle çizilmiş ince sigil harfler, bordo üstüne kemik rengi
7. ZAEENOIR: fotokopi/halftone fanzin, yırtık kâğıt
8. ZAEETHERMAL: ısı kamerası renk geçişi
9. ZAEEROSE: halftone gül ve ince serif yazı
10. ZAEEPIXEL: 8-bit / dot matrix ekran
11. ZAEELASTIC: ZAE + ELASTIC, esneyip sarkan tipografi
12. ZAEECLECTIC: ZAE + ECLECTIC, her harf farklı teknikte kolaj
13. ZAEEGO: ZAE + EGO, ayna yansımalı ambigram
14. ZAEEXIT: ZAE + EXIT, yol tabelası / trafik grafiği
15. ZAEELEKTRA: neon tüp ve elektrik arkı
16. ZAEENGRAVED: ZAE + ENGRAVED, eski banknot gravürü
17. ZAEELEMENT: su, taş, buz dokulu harfler
18. ZAEEMBLEM: ZAE + EMBLEM, üniversite arması / chenille yama
19. ZAEEVIL EYE yerine ZAEEYE: ZAE + EYE, göz sembollü amblem
20. ZAEEDGE: ZAE + EDGE, kâğıt kesim katmanlar

## Hazır bekleyen
Bakıldı, yayına hazır; sırayla, her çalışmada biri:
- 02 ZAEECHO: `pin/02-zaeecho.jpg`
- 03 ZAEERA: `pin/03-zaeera.jpg`
