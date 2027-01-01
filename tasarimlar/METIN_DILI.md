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
- NORMAL RUTİNE DÖNÜŞ (kullanıcı, 28 Aralık 09:52, kampanya kolajları sohbeti: "herkes normal günlük rutinine gitsin başlasın ... sayıya falan takılmayın ... normal günlük rutininize geri dönün"): 28 Aralık'a özel paylar ve 65 sınırı yüzünden poster azaltma kalktı; günde 14 poster, 3 koleksiyon, varsa 1 şapka. Durma kuralı ve 10 dakika aralık aynen geçerli.
- tasarimlar/sabah_secimi.json: 12 posterin yazıları hazır, sıraya öncelikle bunlardan al (mont/kazak günde en çok 5). Kullanıcı numara yazarsa önce o numaralar.
- Saat doluysa (başka sohbetin pini 10 dakikadan yakınsa) kendi pinini en yakın boş dakikaya kaydır, başkasınınkine dokunma.

- 29 Aralık 2026 (kullanıcı, poster sohbeti: "devam et sen takılma pine falan"): poster görevi, başka pinler hız sınırında bekliyor diye günlük planı durdurmaz. Aralık yine yaklaşık 10 dakika. Başarısız, silinen pin veya spam uyarısında durma kuralı aynen geçerli.
- 30 Aralık 2026 (kullanıcı, poster sohbeti: "Devam sem"): 29-30 Aralık arasındaki 7 başarısız pin (4 hız sınırı, 2 video zaman aşımı, 1 kayıt reddi) ve 30 Aralık sabahı silinen 4 logo pini bildirildi, devam dedi; poster görevi bunlar için yeniden durmaz. Yeni bir hata, silinme veya spam uyarısında durma kuralı geçerli.
- 31 Aralık 2026 (kullanıcı, poster sohbeti: "Devam"): 31 Aralık sabahı silinen 2 pin (HRS Taşlı Tişört beyaz, Star Koleksiyonu) ve 3 başarısız pin (ZAEESTUDIO Beanie siyah, Nakışlı Baggy Eşofman siyah, 2M Motive Zip baby blue video) bildirildi, devam dedi; bunlar için yeniden durma. PinBridge artık Agency: haftada 10.000 istek, ayda 5.000 pin.
- 1 Ocak 2027 (kullanıcı, poster sohbeti: "Devam"): başarısız "Sırtı Panelli Oversize Hoodie, Beyaz ve Siyah" videosu (video zaman aşımı) bildirildi, devam dedi; bunun için yeniden durma. Durma kuralının değişmesi önerildi, kullanıcı buna ayrıca cevap vermedi: kural aynen geçerli.
