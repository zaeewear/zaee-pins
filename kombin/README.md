# Saatlik kombin (katalog görünümü)

Kullanıcı, 28 Aralık 2026: eski "siyah triko + kot" kombin pini (89 beğeni) çok tuttu; aynı düzende kombinler Pinterest'te. Aynı gün düzen "her saat başı 1, gece gündüz" oldu (günde 24). Beyaz zemin, mankensiz, üst solda, alt hemen altında, aksesuarlar sağda, altta WWW.ZAEEGIYIM.COM.TR. Üst ve alt parçalar sırayla değişir, bütün olasılıklar değerlendirilir.

- `sira.json`: sıra, metin, link, durum (`bekliyor`, `planlandi`, `yayinlandi`).
- `havuz.json`: sitede mankensiz düz görseli olan, marka logosuz ürünler (`ust`, `alt`, `aks`; img = cdn görsel numarası). 28 Aralık 2026 taraması. Arka görünüşler ve birkaç beden tablosu da içinde olabilir, seçerken gözle bak.
- `kombin.py <json> <gorsel klasörü> <çıktı>`: 2000x3000 görsel. Görseller `https://cdn.myikas.com/images/4887cc85-9c1f-4bd9-af8a-241434f6bd09/<img>/2560/x.webp` adresinden `<img>.webp` adıyla, curl ile iner (Python istemcisini CDN reddediyor).
- `saat.py <list_schedules json> <başlangıç saati> <adet> [no,...]`: her saate bir kombin, saat başına en yakın ve diğer pinlerden en az 7 dakika uzak dakika; kaydı `planlaniyor` yapar, planlama bitince `planlandi` yap.
- `stok.py [no]`: parçaların güncel stoğu.

Kurallar: yalnız gerçek site görseli, ürün değiştirilmez. Başka marka, kulüp, karakter logosu yok. Aynı üst + alt ikilisi tekrar edilmez, art arda iki saat aynı üst ürün veya renk paleti olmaz, tişört/triko/hoodie/zip/mont/raglan dönüşümlü. Renkler birbirine bağlansın (desenin rengi altta veya berede). Metin hafızadaki pinterest-dili notuna göre.
Sitede kot, pantolon ve ayakkabının mankensiz görseli yok; mankenden kesme (kullanıcı beğenmedi). Kullanıcı düz görsel verirse havuza ekle.
Pano: ZAEE Outfit Ideas 984247762253750373.

## Oran ve notlar (kullanıcı, 28 Aralık 2026: "gerçek bir tasarımcı gibi", bunlar standart)
- Üst kocaman, alt küçük durmasın: alt parça her kombinde aynı boyda (850), üst onun yaklaşık 0,60'ı (hoodie 0,64), genişliği altın en çok 1,06 katı. `kombin.py` kendisi ayarlar.
- Çok küçük ürün notları: ince çizgiyle üst (ad, renk, 3 detay) ve alt (ad, renk, 2 detay); aksesuarların altında ad ve renk; sağ üstte kombin numarası. Fazlası eklenmez.
- Notlar `sira.json` içinde her parçanın `not` alanında; yalnız ürün sayfasında yazan veya görselde görünen bilgi.
