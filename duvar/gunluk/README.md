# Günlük plan: 10 konsept, saatte 1, günde 24 paylaşım

Konseptlerin tarifi `duvar/konsept/README.md`. 1 Ocak 2027'den beri gece gündüz her saat 1 pin: gündüz 12, gece 12. Dakika, diğer pinlerden en uzak yere kayar. Günde en az konsept başına iki yeni görsel, kalan dört farklı konseptlerden.

- Görseller `gunluk/<gün>/<konsept>-<ad>.jpg`, kayıtlar `sira.json`. `durum`: `hazir` (görsel ve yazı tamam) ya da `planlandi` (PinBridge takviminde).
- Sıra 1 Ocak 2027 17:02 (İstanbul) ile başladı, 128 pin planlı, 7 Ocak 00:19'e kadar dolu. Klasör adlarındaki günler ilk plandan kaldı; gerçek saat `sira.json` içinde. Yeni görseller o saatten sonrasına; yazılar `arac/yaz7.py` örneğine göre.
- Bir günün iki görselinde ürün, zemin, ışık ve açı farklı olur; son günlerin ürünü tekrar etmez (`sira.json` içinden bak).
- Konsept 6'da insan yok. Konsept 8'de her zaman gerçek stok fotoğraf; liste `duvar/tepeden/README.md`.
- Ürün fotoğrafının rengi ve deseni değişmez. Başka marka logosu olan ürün kullanılmaz.
- Ürün seçmeden önce stok bak: `arac/stok.py` tüm ürünler, `arac/varyant.py <ürün>` renk renk. Yalnız stoktaki renk ana ürün olur.
- 1 Ocak 2027'de kullanıcının onayıyla diğer serilerin pinleri 7 Ocak 03:00'e kadar saatte en çok 5'e indirildi: 79 pin 6-7 Ocak'a kaydı, silinen yok. Eski ve yeni saatler `seyreltme-2027-01-01.json` içinde. Sebep: hesap saatte yaklaşık 8 pin geçiriyor.
- Oran kuralı: kombin çizimi ve panolarda alt parça, üst parçanın boyunun 1,4-1,5 katı. Ölçek genişliğe göre değil boya göre verilir; göndermeden önce bak.
