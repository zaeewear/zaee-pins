# Günlük plan: 10 konsept, saatte 1, günde 24 paylaşım

Konseptlerin tarifi `duvar/konsept/README.md`. 1 Ocak 2027'den beri gece gündüz her saat 1 pin: gündüz 12, gece 12. Dakika, diğer pinlerden en uzak yere kayar. Günde en az konsept başına iki yeni görsel, kalan dört farklı konseptlerden.

- Görseller `gunluk/<gün>/<konsept>-<ad>.jpg`, kayıtlar `sira.json`. `durum`: `hazir` (görsel ve yazı tamam) ya da `planlandi` (PinBridge takviminde).
- Sıra 1 Ocak 2027 17:02 (İstanbul) ile başladı, 80 pin planlı, 5 Ocak 00:25'e kadar dolu. Klasör adlarındaki günler ilk plandan kaldı; gerçek saat `sira.json` içinde. Yeni görseller o saatten sonrasına; yazılar `arac/yaz5.py` örneğine göre.
- Bir günün iki görselinde ürün, zemin, ışık ve açı farklı olur; son günlerin ürünü tekrar etmez (`sira.json` içinden bak).
- Konsept 6'da insan yok. Konsept 8'de her zaman gerçek stok fotoğraf; liste `duvar/tepeden/README.md`.
- Ürün fotoğrafının rengi ve deseni değişmez. Başka marka logosu olan ürün kullanılmaz.
- Ürün seçmeden önce stok bak: `arac/stok.py` tüm ürünler, `arac/varyant.py <ürün>` renk renk. Yalnız stoktaki renk ana ürün olur.
