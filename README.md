# zaee-pins

ZAEE Pinterest pinlerinin planlandığı depo.

## İçindekiler

- `gorseller/`: pin görselleri
- `hikayeler/esofman-sorulari/`: eşofman soruları (`hikaye/` Instagram, `pinterest/` pinler, `anket-listesi.csv` anket şıkları ve linkler)
- `pinler.csv`: pin planı, her satır bir pin

## pinler.csv sütunları

| Sütun | Açıklama |
|---|---|
| `dosya` | `gorseller/` içindeki dosya adı, ör. `siyah-hoodie-01.jpg`; başka klasördeyse depo kökünden tam yolu |
| `baslik` | Pin başlığı, en fazla 100 karakter |
| `aciklama` | Pin açıklaması, en fazla 800 karakter |
| `alt_metin` | Görseli anlatan kısa metin, en fazla 500 karakter |
| `urun_linki` | Ürün sayfasının tam adresi (`https://...`) |
| `pano` | Pinterest'teki pano adı, birebir aynı |
| `yayin_tarihi` | Türkiye saatiyle `YYYY-AA-GG SS:DD`; hemen yayınlanacaksa boş |
| `durum` | `taslak`, `onaylandi`, `planlandi`, `yayinlandi` veya `paylasilmayacak` (Pinterest'e konmayacak) |

İçinde virgül olan metinler çift tırnak içine yazılır.

## Akış

1. Görsel `gorseller/` klasörüne, bilgileri `pinler.csv` dosyasına `taslak` olarak eklenir.
2. Ürün linkinin açıldığı kontrol edilir.
3. Metinler onaylanınca durum `onaylandi` yapılır.
4. Pin yayınlanır veya planlanır, durum güncellenir.

Bu tablo yalnızca plandır; dosyayı değiştirmek Pinterest'te kendiliğinden bir şey yayınlamaz.
