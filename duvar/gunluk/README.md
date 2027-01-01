# Günlük plan: 10 konsept, günde 20 paylaşım

Konseptlerin tarifi `duvar/konsept/README.md`. Her konseptten günde iki yeni görsel, saatte bir, dakika :25.

| tur | İstanbul saati | konsept |
|---|---|---|
| 1 | 08:25 … 17:25 | 1, 2, 3 … 10 |
| 2 | 18:25 … 03:25 | 1, 2, 3 … 10 |

Aynı konseptin iki görseli arasında 10 saat olur.

- Görseller `gunluk/<gün>/<konsept>-<ad>.jpg`, kayıtlar `sira.json`. `durum`: `hazir` (görsel ve yazı tamam) ya da `planlandi` (PinBridge takviminde).
- 1. gün 2 Ocak 2027 oldu (08:27 → 3 Ocak 03:25), 20 pin PinBridge'de planlı. Görselleri `numune/`, `tepeden/` ve `gunluk/2027-01-04/` klasörlerinde; klasör adı ilk plandan kaldı. 3 Ocak'ın 20 pini de planlandı. 4 ve 5 Ocak'ın 20'şer pini de planlandı. Sıradaki gün 6 Ocak; yazılar `arac/yaz5.py` örneğine göre.
- Bir günün iki görselinde ürün, zemin, ışık ve açı farklı olur; son günlerin ürünü tekrar etmez (`sira.json` içinden bak).
- Konsept 6'da insan yok. Konsept 8'de her zaman gerçek stok fotoğraf; liste `duvar/tepeden/README.md`.
- Ürün fotoğrafının rengi ve deseni değişmez. Başka marka logosu olan ürün kullanılmaz.
- Ürün seçmeden önce stok bak: `arac/stok.py` tüm ürünler, `arac/varyant.py <ürün>` renk renk. Yalnız stoktaki renk ana ürün olur.
