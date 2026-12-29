# Zemin serisi (insan gibi duran ürünler)

Kullanıcı isteği: beton zemine serilmiş ürünler gerçek insan hareketi yapsın (sarılma, el ele tutuşma), kadrajı doldursun, kendi çekmiş gibi gerçek dursun. Mankensiz düz ürün görseli Blender'da kumaş gibi simüle edilir, gerçek beton taramasının üstünde çekilir.

- `sarilma-02.jpg`: Basic Oversize Hoodie gümüş gri, Kışlık Kumaş Oversize Basic Zip Hoodie bordo'ya arkadan sarılıyor.
- `elele-03.jpg`: aynı hoodie'ler, Basic Baggy Eşofman Altı gri ve 777 Premium Baggy Eşofman Altı bordo ile el ele.
- `zemin-01.jpg`, `zemin-01-v2.jpg`: ilk denemeler, kullanıcı beğenmedi (küçük, hareketsiz).

Durum: onay bekleniyor, paylaşılmadı.

Çalışma klasöründe (`pip install bpy opencv-python-headless scipy pillow`):
- `img/<ad>.png`: cdn `/3840/x.webp` (u22, u84 hoodie; p23, p42 eşofman). `ph/`: dl.polyhaven.org `concrete_floor_worn_001` 4k `diff`, `nor_gl`, `rough`.
- `poz.py`: pozlar (konum, açı, kol ve bacak bükümü, hangi kol üstten geçer, kadraj). Yeni poz buraya.
- `simp.py <poz> 14 42 $PWD/s.npz`, `smooth4.py s.npz t.npz <poz>`, `ren4.py t.npz 2160 18 son.png <poz>` (deneme 900 8).
- Yeni hoodie: `mesh4.py` `CUT` (kol ile gövde arası çizgi), `poz.py` `SH` (omuz, manşet), `smooth4.py` `HH` (kapüşon ağzı); koordinatlar 1000x1400 görsele göre.
- Kırışıklık ve kapüşon derinliği sahnede oluşur; ürün rengi site fotoğrafıyla karşılaştırılmalı. Otomatik rötuş kullanma, fermuarı ve kenarları bozuyor.
