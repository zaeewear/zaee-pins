# Pin başlığı ve açıklaması dili

Kaynak: kullanıcının 27 Aralık 2026 marka dili kılavuzu, pano sohbeti (session_01GygeAMbhPGh2oeH7qFy1vs) üzerinden iletildi. Aynı günkü "kısa vuruş + İngilizce kapanış" kuralının yerine geçer.

Ses: genç ama çocuksu değil; premium ama ağır ya da kurumsal değil; cool görünmeye çalışmadan cool; özgüvenli ama kibirli değil; minimal ama kişiliksiz değil. Modern, doğal, tasarım odaklı.

Yap:
- Ürünün gerçek tasarımını, kesimini, dokusunu, grafiğini, taşını, rengini anlat.
- Renk adına güvenme, görsele bakıp yaz (VNM tişört "Pembe" aslında siyah, pembe olan taşları).
- Ana dil Türkçe. İngilizce yalnız ürün adı, moda terimi, koleksiyon adı.
- 3-4 ilgili etiket. Yayından önce her metni doğallık için oku.
- Başlık ürün adını ve rengi taşısın: "Star Taşlı Beanie, Bordo | ZAEE" (en çok 100 karakter).
- Posterdeki renk stokta yoksa "Stok durumu için linke dokun." ekle.

Yapma: zorlama sokak jargonu, yapay asilik, klişe slogan, edebi anlatım, rastgele TR/EN karışımı, anahtar kelime doldurma, doğrulanmamış ürün bilgisi, tekrar eden cümle kalıbı, fiyat, indirim, emoji.
Yasak örnekler: "Düz tişört arayan yanlış yerde", "Sokakların kurallarını yeniden yaz", "Tarzınla fark yarat", "Sıradanlığa meydan oku", "Cesur ruhların vazgeçilmezi", "Zamansız zarafetin rafine yansıması", "Kendini ifade etmenin en güçlü yolu".

Örnek açıklama: "Yıldızın tamamı taş kaplı, zemin bordo örgü. #zaee #taşlıbere #beanie #bordo"

# Hız (planlamadan önce bak)

Kullanıcı, 28 Aralık 2026, pano sohbeti üzerinden iletildi: "herkese söyle yavaş yavaş sırayla yapsınlar, spam falan yemeyelim, dikkatli olun". 27 Aralık gecesi hesap "rate_limited" verdi.
- list_pins'te deferred ya da queued pin varken yeni pin planlama; o çalışmayı atla, sonraki 12:40'ta bak ve kullanıcıya kısaca yaz.
- Pinleri create_schedule ile en az 10 dakika arayla sırala, toplu gönderme. rate_limited olanı yeniden gönderme.
- Başka sohbetlerin bugün çıkan pinleri 65 sınırına sayılır.
