# Beyaz stüdyo serisi

Sitedeki gerçek manken fotoğrafları kesintisiz beyaz stüdyo fonuna alındı (1920x2400).
Ürün ve mankenin rengine, ışığına ve biçimine dokunulmadı; yalnız fon ve zemin gölgesi yeni.

Sıra: `arac/inv.py` (ürün listesi), `arac/gal.py` (galeriler), `arac/cut.py` (kesim, rembg birefnet-portrait;
bellek için her görsel ayrı süreçte), `arac/comp.py` (fon ve gölge). Hepsi ilk argüman olarak çalışma klasörü alır
(içinde `site img src cut out` klasörleri olmalı).

## ChatGPT çekim paketi

`chatgpt/sayfa/`: 419 ürünlük paket sayfası (görseller depoda yok; `arac/` içindeki `all.py`, `ref2.py`, `pack.py`, `atlas.py` sırayla yeniden üretir).
`pack.py` içindeki numaralar 28 Aralık 2026 ürün listesine (`site/u.json`) göredir; liste yenilenirse yeniden kontrol et.
