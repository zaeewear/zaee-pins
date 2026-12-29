# Zemin serisi (beton üstüne serilmiş ürün)

Mankensiz düz ürün görseli kumaş gibi simüle edilir (Blender cloth), kollar gerçekten katlanır, gerçek beton taramasının üstünde çekilir. İlk örnek: `zemin-01.jpg` (Kışlık Kumaş Oversize Basic Zip Hoodie bordo, Basic Oversize Hoodie gümüş gri). Kullanıcı onayı bekleniyor, paylaşılmadı.

Kullanıcı ilk sürümü (`zemin-01.jpg`) beğenmedi. Geçerli sürüm `zemin-01-v2.jpg`: kırışıklık simülasyondan (kalıp pozdan %5 büyük), kapüşon ağzı açık (`smooth.py` içindeki `H`), sert pencere ışığı, `LENS=58`. Onay bekleniyor.

Çalışma klasöründe (`pip install bpy opencv-python-headless scipy pillow`):
- `img/<ad>.png`: ürün, cdn `/3840/x.webp` adresinden. `ph/`: dl.polyhaven.org `concrete_floor_worn_001` 4k `diff`, `nor_gl`, `rough`.
- `sim.py 12 48 $PWD/s.npz` (kumaş, ~70 sn), `smooth.py s.npz t.npz` (kenar, iç içe geçme), `ren.py t.npz 2160 24 son.png` (~110 sn; deneme 1200 12), `rotus.py` (yalnız elle verilen köşe noktaları; otomatik rötuş fermuarı bozuyor).
- Yeni ürün: `mesh.py` içinde `CUT` (kol ile gövde arasındaki çizgi), `sim.py` içinde `G` (konum, açı, kol kıvrımı) ve `sh` (omuz, manşet); koordinatlar 1000x1400 görsele göre. `smooth.py` iki ürüne göre yazıldı.
- Kırışıklıklar sahnede eklenir; ürün rengi site fotoğrafıyla karşılaştırılmalı.
