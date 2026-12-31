# Dergi kapakları (saatte 1 pin)

- `kapaklar/NNN.jpg`: beğenilen derginin kapakları. `kapak-sirasi.json`: metin, link, saat, durum.
- İlk 24 kapak: 001 034 010 094 204 083 062 086 131 078 138 206 120 111 223 117 104 157 359 200 242 158 202 338.
- `kod/kap2.py`: tam sayfa fotoğraftan kapak (logo modelin arkasında). `kod/art_kap.py`: beyaz zeminli ürün kapağı.
- Kurallar: aynı fotoğraf iki kez yok, logo yüzü kapatmaz, başka marka yok, turuncu/mavi zemin yok. İsim ve link fotoğraftaki ürünle aynı.
- Yalnız kullanıcının beğendiği dergi paylaşılır.
- Sayı 02 (ZAEE ve Star): kullanıcı dergiyi sonradan beğenmedi. `s02-*` kapakları "durduruldu"; kullanıcı yeniden onaylamadan paylaşma.
- Sayı 02 fotoğraf kapakları (`s02b-*`, 16 adet): kullanıcı 29 Aralık 2026'da onayladı, sıraya alındı. Eski `s02-*` hâlâ durduruldu. O02_03 (Star füme) Sayı 01 kapağı 010 ile aynı fotoğraf olduğu için alınmadı. `s02b-i36` durduruldu: hoodie'de karakter figürü var.
- Üçüncü tur (`y3-*`, 24 adet, 1–2 Ocak 2027): kullanıcı 29 Aralık 2026'da istedi. Daha önce kullanılmamış Instagram fotoğrafları. SYNCL yazılı eşofmanlar (i366, i516) bilerek alınmadı.
- Marka Dergisi sayfaları (`marka-dergisi/md-01..36.jpg`, 2–4 Ocak 2027): kullanıcı 30 Aralık 2026'da her sayfanın paylaşım listesine eklenmesini istedi. Sayfa sırasıyla, saatte 1.
- Dördüncü tur (`y4-*`, 24 adet, 4–5 Ocak 2027): 31 Aralık 2026. Kullanılmamış Instagram fotoğrafları, eski kapaklar ve Marka Dergisi sayfalarıyla karşılaştırıldı. Kod: `kod/kap7.py`, kenar temizliği `kod/kap7b.py`.

- Beşinci tur (31 Aralık 2026): sitedeki stüdyo çekimlerinden, daha önce kapağı yapılmamış ürünler. Dosyalar `y5-*`, kod `kod/kap8.py` + `kod/md8.json`. Son 3 kayıt bir sonraki tur için bekliyor.
- Altıncı tur (31 Aralık 2026): kalan stüdyo çekimleri ve nakışlı/baskılı eşofmanlar. Dosyalar `y6-*` ve `y5-u34-0`, `y5-u35-2`, `y5-u119-1`.
