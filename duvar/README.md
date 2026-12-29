# Duvar serisi

Atölye duvarına asılmış gibi görünen koleksiyon fotoğrafları. Onaylanan örnek: `tasli-01.jpg`.
Kullanıcı 28 Aralık 2026 gecesi sabaha kadar yarım saatte bir yeni koleksiyon istedi.
Görseller indirilmek üzere burada hazır durur; Pinterest'te veya başka yerde paylaşılmaz.

## Kurallar

Kullanıcının 28 Aralık 2026 gecesi 01:25 civarındaki isteği: "duvarı kağıt şekillerini yukardaki yazıları falan her şeyi değiştir bir de daha çok gerçekçi yap böyle yapay gibi durmasin ... cama yapışmış olsun duvara yere beton zemini falan sürekli değiştir ve sürekli gerçekçi olsun".

- Her koleksiyonda HEPSİ değişir: yüzey (cam, duvar, beton zemin, masa...), kâğıt tipi ve boyu, başlık ve yazı düzeni, kamera açısı, ışık, eşyalar. ZAEE logolu "FW 26" başlıklı teknik kâğıt şablonu 1 ve 2'de kullanıldı, tekrar kullanma.
- Gerçekçilik kıstası `denim-03.jpg`: telefonla elden çekilmiş gibi eğik açı, `hdri/` içindeki gerçek mekân ışığı, sert güneş ve pencere gölgesi, kâğıt kalınlığı ve kıvrımı, gerçek eşyalar, kadraj dışına taşan parçalar, düzgün olmayan dizilim.
- Ürünler yalnız zaeegiyim.com.tr'deki gerçek görseller; ürün adı siteyle aynı. Uydurma özellik (gramaj, kumaş oranı) yazma, yalnız görselde veya ürün adında görüneni yaz.
- Başka markanın logosu veya desenini andıran ürün (Alpinestars benzeri kupa, Bloom Denim, Planet zip, H. Star, SP., B*PE, Hello Kitty, Spider vb.) girmez. HRD / HRDSTN kendi markamız.
- Beyaz ürün kâğıtta kaybolmasın.
- Bantta Türkçe harfler için Caveat Brush kullan.
- Son görsele yakından bak: gömülen kâğıt, kesilen yazı, üst üste binme. Küçük kusurda bütün kareyi değil `BOLGE=x0,x1,y0,y1` ile yalnız o bölgeyi çek, `yama.py` ile yapıştır.

## Üretim

`bash duvar/arac/kur.sh <geçici klasör>`, sonra o klasörde:
koleksiyonun kendi betiği (aşağıda) → `python3 grade.py son.png duvar/<ad>.jpg`. `sheets.py` ve `scene.py` yalnız 1. görselin betikleri.
Yeni ürün görselleri: `web/g.py` içindeki ürün listesini değiştir.

## Sıra (duvar fikriyle)

| # | Koleksiyon | Duvar | Durum |
|---|---|---|---|
| 1 | Taşlı | galvaniz metal, mıknatıs | hazır: tasli-01.jpg |
| 2 | Nakışlı hoodie ve eşofman | ham beton, bant | hazır: nakisli-02.jpg |
| 3 | Denim | beton atölye zemini, kraft kalıp kâğıdı, güneş | hazır: denim-03.jpg |
| 4 | Bereler ve aksesuar | yağmurlu vitrin camı, siluet kesim çıkartmalar, cam kalemi yazı | hazır: bere-04.jpg |
| 5 | Triko ve kazak | ahşap masa, açık dergi, yün yumakları, sabah ışığı | hazır: triko-05.jpg |
| 6 | Zip hoodie | siyah dolaplar, telefon flaşı, sprey yazı, fotokopi, etiket bandı, metal fermuar | hazır: zip-06.jpg |
| 7 | Grafik tişörtler | sokakta üst üste yapışmış posterli duvar, yırtık afişler | hazır: tisort-07.jpg |
| 8 | Kışlık eşofman | buğulu cam, kış günü | hazır: kislik-08.jpg |
| 9 | Yıkamalı / acid wash | ıslak beton zemin veya atölye fayansı | hazır: yikamali-09.jpg |
| 10 | HRDSTN | paslı çelik kepenk | hazır: hrdstn-10.jpg |
| 11 | Star serisi | ışıklı masa (light table), saydam filmler | hazır: star-11.jpg |
| 12 | Kanat ve sırt tasarımları | asansör içi, çizik paslanmaz çelik | hazır: kanat-12.jpg |
| 13 | Bordo tonları | kadife kumaş üstü, sıcak lamba | hazır: bordo-13.jpg |
| 14 | Siyah koleksiyon | asfalt, tebeşir yazı | hazır: siyah-14.jpg |
| 15 | Mont ve kışlık | karton koliler ve ambalaj bandı | hazır: mont-15.jpg |
| 16 | Şort ve yazlık | beyaz fayans duvar, sert güneş | hazır: yaz-16.jpg |

## Yeni koleksiyon yazarken

`arac/atolye.py` ortak kütüphane (kâğıt, bant, kumaş, taş, poşet, kasnak diski, beton, ışık, kamera); `arac/03-denim.py` örnek sahne (güncel gerçekçilik). Yeni koleksiyon için bunu kopyala:
`python3 03-denim.py 768 960 16 deneme.png` deneme (~40 sn), `1440 1800 64` son çekim (arka planda), ardından `grade.py`.
Ürün görsellerini bulmak: `python3 web/ara.py liste.png <ürün adresleri>` numaralı görsel listesi verir ve `J.json`'a ekler. `('g:ad',0)` ise `gorseller/ad.png` kartındaki temiz ürünü alır.
Bant logoyu veya FW 26'yı kapatmasın. Sabah görsellerle birlikte kısa bir seçim listesi ver.
Yarı saydam veya karanlık sahnede ürünlere `light_linking` ile ayrı ışık ver (`04-bere.py`); yoksa ürünler loş kalıyor.
`grade.py eski.png yeni.jpg .82`: üçüncü sayı 1'den küçükse gölgeleri açar. Yazı tipleri: Instrument Serif, Anton, Bebas Neue, Space Mono, Special Elite, Caveat, Caveat Brush, Jost.
Fotoğrafların arka planına da bak: Ninja Premium'un gece çekiminde Porsche tabelası var, stüdyo çekimini (8) kullan.

## v2: gerçekçilik düzeltmesi (28 Aralık 2026)

Kullanıcı ilk 16 görseli kalitesiz ve gerçek dışı buldu. Yeni yöntem `arac/gercek.py` ve `arac/ton.py`, ilk örnek `arac/g1-mont.py`, çıktılar `v2/`:

- Ürün fotoğrafı `image_3840.webp` ile çekilir (en büyük boy), `image_1080` kullanılmaz.
- Duvar ve ışık gerçek taramadır: `dl.polyhaven.org` 4k doku (`Textures/jpg/4k/<ad>/<ad>_{diff,nor_gl,rough,disp}_4k.jpg`) ve 4k HDRI (`HDRIs/hdr/4k/<ad>_4k.hdr`), çalışma klasöründe `ph/` altına. Yazılımla çizilmiş yüzey yok.
- Çıktı 2880x3600; keskinleştirme ve gölge açma yok. Süs eşyası az.
- Yeni görseller, kullanıcı ilk örneği onayladıktan sonra yapılır.

## v3 (geçerli olan)
Ürün ve manken fotoğrafına ışık, ton ve gren uygulanmaz; orijinal renk ayrı katmanda basılır (`gercek.py` ikinci çekim + `birlestir.py`). Işık yalnız duvarda ve gölgede. `duvar/v2` renkleri soluk olduğu için paylaşılmaz.

## v4: tasarım atölyesi masası (30 Aralık 2026)

Kullanıcı bantlı fotoğraf duvarlarını kolaj gibi buldu; çizim ve atölye havası istedi.

- `eskiz.py`: ürün fotoğrafından kurşun kalem çizimi (`kalem`) ve keçeli boyama (`keceli`).
- `kagit.py`: tasarımcı kâğıdı (`Kagit`): eskizden gerçek ürüne geçiş, el yazısı, oklar, renk denemeleri. Örnek `k1-triko.py`.
- `masa.py`: kesim matı, kalem, keçeli, cetvel, mezura, makara, kumaş numunesi. Örnek `t1-triko.py`.
- `birlestir2.py`: çizim kendi koyuluğunda, gerçek ürün parçası orijinal renginde basılır.
