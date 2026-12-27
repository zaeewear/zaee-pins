# Günlük ürün Reels'i (@zaeestudio)
Kullanıcı 27 Aralık 2026'da C tasarımını seçti. Her gün 21:00 (İstanbul), günde bir ürün, ayrıca onay sorulmaz. "Durdur" derse biter. zaeeculture kaydırmalı görevine dokunma.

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

**Bekleyen karar:** `yazili-1.png` (küçük logo, katalog) mi `yazili-2.png` (arkada büyük logo) mu? Kullanıcı seçene kadar YAYIN YOK, yeni ürün de üretme. `kayit.csv`'de `yazi secimi bekliyor` varsa görev bekler, kullanıcıya tek cümle hatırlatır.

## Her gün
1. `kayit.csv`: son 30 günde çıkan ürünü alma, aynı kombin altını arka arkaya kullanma. Hesaptaki son gönderilere bak: n8n `yjwnZAR26Q0PenTx` (manual, webhook, body `ara: ["lofi"]`, yalnızca "Yalnızca Gönderiler" düğümünü oku). O gün bu görevden Reels çıktıysa bitir.
2. Ürün: `products.xml` ve ürün sayfası; ön siparişte olmayan, en az 3 bedeni stokta, net ön ve arka fotoğrafı olan, başka marka, kulüp, sanatçı, karakter veya film logosu taşımayan ürün.
3. Görsel: araçlar `araclar/` (yollar ve elle çizilmiş noktalar 001'e özel, her ürün için yeniden çıkar). Tam boyda bak, baskıyı kaynak fotoğrafla karşılaştır, puanla. 90 altı veya baskı/renk hatası varsa başka ürüne geç; olmuyorsa o gün paylaşma ve kullanıcıya yaz.
4. Müzik: Instagram şarkı listesi KULLANILMAZ (marka paylaşımında ticari kullanıma açık olduğu doğrulanamadı; kullanıcı kuralı yalnızca lisanslı müzik). `muzik.py <ürün no> x.wav` tamamen sentez, bize ait altyapı üretir. Kullanıcı lisanslı müzik verirse o kullanılır.
5. `reel.py gorsel.png reel.mp4 x.wav`: 10 sn, 1080x1920. İlk ve son kareye bak. `NNN-konu/` altına push et, commit numaralı raw adresin aynı bayt olduğunu doğrula.
6. Açıklama: bir kısa doğal cümle, 3-5 hashtag, her gün farklı. Fiyat, mağaza stoğu ve uydurma bilgi yok.
7. 21:00'de, hemen öncesinde `stok.py <ürün ve kombin linki>`; ana ürün tükendiyse paylaşma. Yayın: n8n `Ep1SJEwG6eDhBRJi` (manual, webhook, body: publish true, video_url, caption). publish true değilse yalnızca taslak dener. Hata veya belirsizlikte önce hesaba bak, çift paylaşma.
8. `kayit.csv` ve push; kullanıcıya görsel ve link, 2-4 satır.
