# Dönen manken (360° 3D giydirme)

Referans: kullanıcının 31 Aralık 2026'da attığı Pinterest videosu. Gri stüdyoda krom, yüzsüz manken; üstünde birlikte dönen ZAEE logosu. Tasarım ve logo bizim ürünümüz, referanstaki marka kullanılmaz.

İlk ürün: Brush Script hoodie + baggy eşofman altı, siyah. Sol kol ve sol bacakta "Different", göğüste yıldız, ceplerde zımba. Sitede arka fotoğraf yok, arka düz bırakıldı.

Kullanıcı isteği: eller doğal dursun, "normal düz duran insan". Omuz yumuşak ve rahat dursun (mankenin omzuna yapışmasın, dikiş kola düşsün), üst uzun olmasın: kalıp kullanıcının attığı "Brush washed Tracksuit" fotoğrafına göre.

## Üretim

Sanal ortam: `pip install bpy numpy scipy pillow`. Tüm betikler aynı çalışma klasöründe çalışır.

1. `mh/` içine MakeHuman (CC0) `base.obj`, `default.mhskel`, `default_weights.mhw` ve `body.py` içindeki dört `.target` dosyası.
2. `p/` içine ürün fotoğrafları (`BH.webp` hoodie, `BP.webp` ve `SG.webp`), `src/logo.webp`; sonra `tex.py`.
3. `body.py` → `head.py` → `shoe.py`
4. `H=.0135 python sim.py pants`, ardından `H=.0135 END=135 python sim.py hoodie` (kumaş simülasyonu, yaklaşık 5 dk). Hazır sonuçlar `arac/veri/` içinde.
5. `atlas.py`: baskı, dikiş, yıkama dokusu. Yeni ürün için değişecek yer burası.
6. `render.py sc=.6 spp=12 n=200 al=.62 f=16,102 out=deneme` deneme; `all=0-200 sc=1` tam çekim (kare başı yaklaşık 20 sn).

## Duruş
Manken düz, rahat ve kendinden emin durur: göğüs açık, baş dik, omuzlar geride, kollar gövdenin yanında, ayaklar omuz genişliğinde ve hafif dışa açık. Değerler `arac/body.py` içinde.

## Eşofman kalıbı
Ölçü kullanıcının önden fotoğrafından alındı: kalça dolgun, paça aşağı doğru A şeklinde genişler, ağ düşük, bacak arası neredeyse kapalı, paça ayakkabının üstüne yığılır. Siyah koyu durur (`render.py` için `al=.36`).

## Çift video (erkek + kız)
Kız mankenin dosyaları `arac/kiz/`. Sıra: her figür için `render.py kaydet=<ad>.blend`, sonra `pisir.py <ad>.blend` (bellek 14 GB yerine 2,6 GB), sonra `render2.py`. Kız duruşu `render2.py` içindeki `durus()`: ağırlık tek bacakta, kalça yanda, öbür diz hafif kırık.
Kızda saç yok: kullanıcı ürünün parçası gibi göründüğü için kaldırttı.
