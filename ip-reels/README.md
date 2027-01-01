# İp filmi (Reels)
Kullanıcının 1 Ocak 2027'de attığı ekran videosundan esinlendi: her sahneyi birbirine bağlayan ip sonunda logoya dönüşür. Marka, metin, ürün ve görseller tamamen ZAEE.

Akış (24,6 sn, 1080x1920, 30 kare): makro ip → "Bugün ne giysek?" → bere, nakışlı hoodie, ZAEE nakışlı eşofman, Star takım → pantolondaki yıldız nakışı ipten çizilir → dikiş → koleksiyon duvarı → ip ZAEE logosunu yazar.

- `arac/ip.py` ip çizimi, `arac/film.py` sahneler, `arac/ses.py` ses efektleri (sentez).
- Gerekli: numpy, numba, scipy, pillow, opencv-python-headless, ffmpeg, Inter yazı tipi. Logo: `claude/festive-noether-eg9ctb` dalında `urun-reels/araclar/logo.webp`.
- Deneme karesi: `python3 film.py <klasör> logo.webp kare 4.2,24` (önce `<klasör>/kare` aç). Tam çekim: `parca <i> 8`, sonra parçalar ffmpeg concat ile birleşir.
- Ürün değiştirmek için `film.py` içinde `KART`. Son kart yıldızlı ürün olmalı; yıldızın yeri `afis()` içinde.

Fotoğraflar: kullanıcı (1 Ocak 2027) "fotoları Instagram'dan al, profesyonel olsun, saçma sapan foto alma" dedi. `foto/` tamamen @zaeestudio gönderilerinden; üstü yazılı, mizah, kampanya, başka marka veya kulüp logolu ve ünlü yüzü olan kareler alınmaz.

Kullanıcı düzeltmesi (1 Ocak 2027): "Dikiş dikiş." yanlış anlaşılabilir, yerine "ZAEE ZAEE ZAEE". Bere kartı kullanıcının attığı araba karesi, hoodie kartı sitedeki "ZAEE Detail" bandı (üstündeki yazılar silindi), eşofman kartı sitedeki ZAEE nakışlı eşofman.

YAYINLANDI (1 Ocak 2027, 23:12, n8n 11495): zaeestudio https://www.instagram.com/reel/DhqoQo_BqmY/ , zaeeculture https://www.instagram.com/reel/DhqoOZyRr5m/ . Şarkı: Masterpiece, LAVLO (1583825469924235); bir daha kullanılmaz. Pinterest: ZAEE In Motion, 23:32 (plan 83fde381-953e-41e9-99e3-0fb1eb6a443d). YENİDEN YAYINLAMA.
