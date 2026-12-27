# Duvar serisi

Atölye duvarına asılmış gibi görünen koleksiyon fotoğrafları. Onaylanan örnek: `tasli-01.jpg`.
Kullanıcı 28 Aralık 2026 gecesi sabaha kadar yarım saatte bir yeni koleksiyon istedi.
Görseller indirilmek üzere burada hazır durur; Pinterest'te veya başka yerde paylaşılmaz.

## Kurallar

- Her seferinde farklı koleksiyon ve farklı duvar, farklı yerleşim, farklı ışık. Aynı sahneyi yalnız ürün değiştirip tekrarlama.
- Ürünler yalnız zaeegiyim.com.tr'deki gerçek görseller; ürün adı siteyle aynı. Uydurma özellik (gramaj, kumaş oranı) yazma, yalnız görselde veya ürün adında görüneni yaz.
- Başka markanın logosu olan ürün (Alpinestars benzeri yıldızlı kupa, Hello Kitty, Spider vb.) girmez. HRD / HRDSTN kendi markamız.
- Yapay durmayacak: gerçek kâğıt kıvrımı, gölge, bant, mıknatıs veya iğne, gerçek malzeme numunesi.
- Beyaz ürün kâğıtta kaybolmasın: renkli/koyu rengini seç veya kâğıdı hafif koyult.
- Bantta Türkçe harfler için Caveat Brush kullan (Permanent Marker'da Ş, İ yok).
- Yayından önce son görsele bak: harf, kesim, üst üste binme.

## Üretim

`bash duvar/arac/kur.sh <geçici klasör>`, sonra o klasörde:
`python3 sheets.py` (kâğıtlar) → `python3 scene.py 960 1200 24 deneme.png` (deneme, ~45 sn) → `python3 scene.py 1440 1800 90 son.png` (arka planda, ~4,5 dk) → `python3 grade.py son.png duvar/<ad>.jpg`.
Yeni ürün görselleri: `web/g.py` içindeki ürün listesini değiştir.

## Sıra (duvar fikriyle)

| # | Koleksiyon | Duvar | Durum |
|---|---|---|---|
| 1 | Taşlı | galvaniz metal, mıknatıs | hazır: tasli-01.jpg |
| 2 | Nakışlı hoodie ve eşofman | ham beton, bant | hazır: nakisli-02.jpg |
| 3 | Denim ve baggy | mantar pano, iğne, denim parçaları | |
| 4 | Bereler ve aksesuar | koyu ahşap, zımba | |
| 5 | Triko ve kazak | beyaz tuğla, ip ve mandal | |
| 6 | Zip hoodie | siyah metal panel, mıknatıs | |
| 7 | Grafik tişörtler | kraft kaplı duvar, bant | |
| 8 | Kışlık eşofman | sıva duvar, kumaş topu renkleri | |
| 9 | Yıkamalı / acid wash | eskimiş boyalı duvar | |
| 10 | HRDSTN | paslı çelik | |
| 11 | Star serisi | alüminyum oluklu panel | |
| 12 | Kanat ve sırt tasarımları | delikli atölye panosu | |
| 13 | Bordo tonları | kontrplak | |
| 14 | Siyah koleksiyon | açık gri keçe pano | |
| 15 | Mont ve kışlık | beton blok | |

## Yeni koleksiyon yazarken

`arac/atolye.py` ortak kütüphane (kâğıt, bant, kumaş, taş, poşet, kasnak diski, beton, ışık, kamera); `arac/02-nakisli.py` örnek sahne. Yeni koleksiyon için bunu kopyala:
`python3 02-nakisli.py 960 1200 24 deneme.png` deneme, `1440 1800 80` son çekim (arka planda), ardından `grade.py`.
Ürün görsellerini bulmak: `python3 web/ara.py liste.png <ürün adresleri>` numaralı görsel listesi verir ve `J.json`'a ekler. `('g:ad',0)` ise `gorseller/ad.png` kartındaki temiz ürünü alır.
Bant logoyu veya FW 26'yı kapatmasın. Sabah görsellerle birlikte kısa bir seçim listesi ver.
