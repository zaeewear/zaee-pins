# Kampanya kolajları

3x3 ürün kolajları, 1080x1350. Her akşam en çok 10 pin, ürünler en eskiden en yeniye, her renk ayrı kolaj.

- `kayit.csv`: sıra ve durum. `bekliyor`, `onay_bekliyor`, `yayinlandi`, `stok_yok`, `atlandi`. Kalınan yer buradan bulunur. Bir ürüne gelince satırı renk başına bir satıra açılır.
- Sıra 25 Aralık 2026 tarihli site haritasından. İlk ürün sitenin "ilk eklenen" sıralı Alt Giyim sayfasıyla doğrulandı; sonrakilerde birkaç sıralık kayma olabilir.

## Akşam çalışması

1. `kayit.csv` içindeki ilk işlenmemiş renkten başla, sırayla ilerle. 10 renge ulaşınca dur; ürünün kalan renkleri ertesi akşamın başına kalır, yer kaldıysa sonraki ürüne geç.
2. Bütün bedenleri tükenmiş renk: `stok_yok`. Üzerinde başka marka, kulüp veya karakter logosu/adı olan ürün: `atlandi`. İkisi de 10'a sayılmaz.
3. `araclar/indir.py <slug> <klasör>` fotoğrafları, renk ve stok bilgisini indirir. `sheet-*.jpg` dosyalarına bakıp dokuz kareyi seç.
4. Maske: `seg.py` (çalışma klasöründe `src/`, `m/`, `biref.onnx` ister). Model: `https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx`. Paketler: `opencv-python-headless onnxruntime numpy pillow`. Aynı anda yalnızca bir kopya, çağrı başına en çok 7 fotoğraf (bellek).
5. Kolaj: `renk.py` içindeki `K` sözlüğüne renk başına ayar ekle (kareler, fon, hedef renk, başlık). `comp.py` Çikolata örneğidir. Açık renkli kumaşta maske eşiklerini ayarla. Dokuz ayrı fotoğraf yoksa aynı fotoğraftan farklı yakın çekimler al.
6. Yazılar `txt.py`: ortada özgün başlık ve renk adı, solda dikey ürün adı, sağda dikey bedenler, altta ZAEE ve zaeegiyim.com.tr.
7. Her kolaja tam boyda bak: renk gerçeğe uygun mu, leke, hale, ayna yansıması, kesik ayakkabı, okunmayan yazı var mı. Kusurluysa düzelt, düzelmiyorsa yayınlama.

Ürün yapay olarak üretilmez veya değiştirilmez; fotoğrafta olmayan detay eklenmez. Her rengin fonu ve başlığı kendine özgü olur.
