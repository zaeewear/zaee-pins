# Beyaz stüdyo serisi

Sitedeki gerçek manken fotoğrafları kesintisiz beyaz stüdyo fonuna alındı (1920x2400).
Ürün ve mankenin rengine, ışığına ve biçimine dokunulmadı; yalnız fon ve zemin gölgesi yeni.

Sıra: `arac/inv.py` (ürün listesi), `arac/gal.py` (galeriler), `arac/cut.py` (kesim, rembg birefnet-portrait;
bellek için her görsel ayrı süreçte), `arac/comp.py` (fon ve gölge). Hepsi ilk argüman olarak çalışma klasörü alır
(içinde `site img src cut out` klasörleri olmalı).
