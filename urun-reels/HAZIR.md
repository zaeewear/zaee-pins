# Hazır Reels'ler (28 Aralık gecesi; kullanıcı: "herkes tasarımını yapsın sabaha kadar, hangilerini paylaşacağımıza sabah karar vereceğiz", kampanya sohbeti iletti)
Kullanıcı sabah başka seçim yaparsa ona uy. Toplu görünüm: hazir-28-aralik.png (soldan sağa 012, 004, 005, 011, 010).
| Klasör | Ürün | Kot | Puan | Sıra | Stok (28 Aralık 01:15) |
|---|---|---|---|---|---|
| 012-script-raglan-bordo | Script Raglan Uzun Kollu Tişört, Bordo | gri | 93 | 28 Ara 09:00 | S2 M5 L5 XL5 |
| 004-sakura-siyah | Sakura Nakışlı Double Zip Hoodie, Siyah | buz | 93 | 28 Ara 13:00 | XS10 M4 XL5 |
| 005-angel-fume | Angel Pullu Oversize Zip Hoodie, Füme | gri | 92 | 28 Ara 19:00 | hepsi 8+ |
| 011-ekose-gomlek-lacivert | Ekose Oversize Gömlek, Lacivert | buz | 92 | yedek | AZ: M2 L1 XL1 |
| 010-yildiz-kazak-kirmizi | Yıldız Desenli Triko Kazak, Kırmızı | gri | 92 | yedek | ÇOK AZ: S1 M1 XL1 |
Linkler: /script-baskili-raglan-oversize-uzun-kollu-tisort , /angel-pullu-oversize-zip-hoodie , /ekose-oversize-ic-tisort-detayli-gomlek , /yildiz-desenli-oversize-triko-kazak ; Sakura'nın uzun linki: tara.py'de "Sakura Nakışlı Oversize Double Zip Hoodie".
kur.py'de tanımlı, sonra kullanılabilir: 006 NMT Siyah, 007 Angel Siyah, 009 NMT Füme (aynı ürün yakında çıktı, 30 gün bekle). Reddedildi: 008 Desert Soul Füme, sitedeki ön ve arka fotoğrafın rengi farklı.
stok.py 28 Aralık'ta düzeltildi: eskisi bazı sayfalarda yanlış ürünü (bere) okuyordu.

## 29 Aralık için hazır (28 Aralık 17:50)
| Klasör | Ürün (sitedeki renk) | Kot | Puan | Sıra | Stok |
|---|---|---|---|---|---|
| 013-zaee-club-siyah | ZAEE Club Baskılı Oversize Hoodie, Siyah | buz | 93 | 29 Ara 09:00 | S3 M5 L4 XL5 |
| 014-2m-motive-baby-blue | 2M Motive Taşlı Oversize Zip Hoodie, Baby Blue | gri | 94 | 29 Ara 13:00 | S1 M10 L8 XL3 |
| 015-dis-triko-siyah | Diş Desenli Oversize Triko Kazak, Siyah | buz | 92 | 29 Ara 19:00 | XS1 M5 L8 |
Linkler: /zaee-club-baskili-oversize-hoodie , /2m-motive-tasli-oversize-zip-hoodie , /dis-desenli-oversize-triko-kazak
Sonraki adaylar: 2M Motive öteki renkler (30 gün bekle), Yıldız triko Pembe (stok 1'er), cropped zip'ler (VNM, ZAEE Edition, ZAEE Nakışlı). H. Star zip başka markaya benziyor, alma.

## 30 Aralık için hazır (29 Aralık 18:00)
| Klasör | Ürün (sitedeki renk) | Kot | Puan | Sıra | Stok |
|---|---|---|---|---|---|
| 016-kontrast-gri | Premium Kontrast Dikiş Detaylı Oversize Zip Hoodie, Gri | gri | 93 | 30 Ara 09:00 | XS3 S5 M5 L5 XL5 |
| 011-ekose-gomlek-lacivert | Ekose Oversize Gömlek, Lacivert | buz | 92 | 30 Ara 13:00 | M2 L1 XL1 |
| 017-zaee-cropped-bordo | ZAEE Nakışlı Her Mevsim Giyilebilen Cropped Zip Hoodie, Bordo | gri | 93 | 30 Ara 19:00 | XS4 S10 M10 L3 XL6 |
Linkler: /premium-kontrast-dikis-detayli-oversize-zip-hoodie , /ekose-oversize-ic-tisort-detayli-gomlek , /zaee-nakisli-her-mevsim-giyilebilen-cropped-zip-hoodie
kur.py'ye `golge=<satır>` eklendi: açık renkli üründe o satırdan aşağıda etek altı parlamasını atar. `fh` = manken boyu.
Sonraki adaylar: VNM ve ZAEE Edition cropped zip, ZAEE Basic cropped, Ekose Gömlek Gri/Bordo/Haki. Tişörtler beyaz zeminde ön arka hazır ama kısa kollu manken yok.

## 31 Aralık için hazır (30 Aralık 17:50)
018 ZAEE Edition Siyah, 019 Yıldız Triko Pembe (stok 1'er), 020 VNM Lacivert. Linkler: /zaee-edition-nakisli-premium-oversize-cropped-zipper , /yildiz-desenli-oversize-triko-kazak , /vnm-nakisli-premium-oversize-cropped-zipper
kur.py: pembe gibi açık desenli siyah üründe `golge=True` deseni SİLER, satır numarası ver; kenarda beyaz iz kalırsa `DAR` sözlüğüne piksel yaz.
Beyaz zeminde ön+arka fotoğrafı olup hiç çıkmamış ürün azaldı (30 Aralık taraması, 533 ürün): ZAEE Basic Cropped (Gri/Lacivert/Bordo), Star Cropped Gri, Desenli Triko Siyah (2 beden). Bunlar bitince aynı ürünün FARKLI rengine geç (Raglan Siyah/Saks/Pembe, 2M Motive Pembe/Beyaz, Kontrast Siyah, NMT Siyah/Füme), en eski çıkandan başla.
