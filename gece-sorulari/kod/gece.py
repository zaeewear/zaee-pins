import re,json,random,sys,os
from hik import *
from pin import alt

# ürün: (kısa ad, yeni metin, etiketler)
A={0:("444 Nakışlı Baggy Eşofman Altı","Belin hemen altında küçük 444 nakışı, geri kalanı sade.","nakışlıeşofman"),
1:("777 Baggy Eşofman Altı","Üç yedi, küçük bir detay olarak önde. Dört mevsim giyilecek ağırlıkta.","baggyeşofman"),
3:("Acid Wash NMT Eşofman Altı","Yıkama kumaşta bulut gibi açık koyu geçişler bırakıyor, nakış bacak boyunca iniyor.","acidwash"),
12:("Blade Star Nakışlı Eşofman Altı","Üst bacakta ince, sivri uçlu yıldız. Baggy kesim, ayarlanabilir paça.","nakışlıeşofman"),
13:("Boxer Detaylı Baggy Eşofman Altı","Yazılı bel bandı eşofmana dikili, katmanlı görünüm hazır geliyor.","baggyeşofman"),
17:("Çift Kemerli Baggy Eşofman Altı","Bel üst üste iki kemerli, bacakta panel dikişler var.","baggyeşofman"),
18:("Creation Baggy Eşofman Altı","Üst bacakta birbirine uzanan iki el. Küçük nakış, bol kesim.","nakışlıeşofman"),
26:("Dino Nakışlı Baggy Eşofman Altı","Çevrimdışı ekranındaki piksel dinozor, bu kez nakış.","nakışlıeşofman"),
29:("Dragon Nakışlı Baggy Eşofman Altı","Yuvarlak amblem içinde küçük bir ejderha, baggy kesim.","dragon"),
30:("Dragon Logo Nakışlı Eşofman Altı","Kıvrılan ejderha küçük bir logo gibi duruyor. Paçası ayarlanabilir.","dragon"),
35:("Dumbbell Nakışlı Eşofman Altı","Küçük dambıl nakışı, rahat baggy kalıp.","gym"),
36:("Eye of Horus Eşofman Altı","Horus gözü ince çizgilerle üst bacağa işlendi.","eyeofhorus"),
40:("Flame Nakışlı Baggy Eşofman Altı","Üst bacakta tek bir alev nakışı, kumaşın geri kalanı düz.","nakışlıeşofman"),
46:("VNM Nakışlı Baggy Eşofman Altı","Minimal VNM nakışı, dört mevsim giyilen kumaş.","nakışlıeşofman"),
49:("Inferno Taşlı Baggy Eşofman Altı","Alev formu tamamen taşlardan, iki bacağın önünde.","taşlıeşofman"),
52:("Japanese Taşlı Eşofman Altı","Bacak boyunca dikey Japonca yazı, taş işleme. Kışlık kumaş.","taşlıeşofman"),
56:("Kamuflaj Zip Hoodie Takım","Üstü altı aynı desende kamuflaj takım, bol paça.","kamuflaj"),
62:("Kışlık NMT Taşlı Eşofman Altı","Bacakta taşlı NMT yazısı, içi şardonlu kışlık kumaş.","taşlıeşofman"),
63:("Kışlık STAR Nakışlı Eşofman Altı","Küçük yıldız nakışı kışlık kumaşın üzerinde. Paça büzgülü.","kışlıkeşofman"),
80:("Dragon Taşlı Eşofman Altı, Özel Seri","Arka bacağı kaplayan ejderha taşlarla işlendi.","taşlıeşofman"),
81:("NMT CLTIVE Nakışlı Eşofman Altı","El yazısı nakış tek bacakta paçaya kadar iniyor.","nakışlıeşofman"),
83:("Parça Geçişli Oversize Eşofman Altı","Koyu gövde, yanda açık renk panel. Oversize kalıp, bol paça.","oversizeeşofman"),
85:("Patch Nakışlı Baggy Eşofman Altı","Üst bacakta dikdörtgen patch nakışı, ayarlanabilir paça.","nakışlıeşofman"),
90:("R Drop Baggy Eşofman Altı","Grafiksiz ön yüz, geniş ve dökümlü kalıp.","baggyeşofman"),
91:("Racer Nakışlı Baggy Eşofman Altı","Racer yazısı üst bacakta küçük bir nakış.","nakışlıeşofman"),
92:("RAVAGE 23 Baskılı Eşofman Altı","Üst bacakta RAVAGE 23 baskısı, yanlarda kontrast şerit.","baskılıeşofman"),
93:("Raven Nakışlı Baggy Eşofman Altı","Üst bacakta beyaz nakışla küçük bir kuzgun.","nakışlıeşofman"),
104:("Scuba Bol Paça Eşofman Altı","Formunu koruyan tok scuba kumaş, tamamen düz yüzey.","scuba"),
105:("Şerit Detaylı Baggy Eşofman Altı","Beyaz şeritler yandan inip paçaya yakın önde kesişiyor.","şeritlieşofman"),
106:("Şeritli Kışlık Baggy Eşofman","Üç yan şerit belden paçaya, içi şardonlu.","şeritlieşofman"),
113:("Spider Taşlı Baggy Eşofman Altı","Gümüş taşlardan örülmüş ağ, tek bacakta.","taşlıeşofman"),
114:("Street Alien Nakışlı Eşofman Altı","Street Alien üst bacakta küçük beyaz bir nakış.","nakışlıeşofman"),
123:("Tiger Fang Nakışlı Eşofman Altı","İnce çizgili diş nakışı, geniş baggy kesim.","nakışlıeşofman"),
125:("Track Star Baggy Eşofman Altı","Geyik ve yıldız önde, şeritler yanlarda.","trackpants"),
126:("Track Suit Eşofman Altı","Logosuz, baskısız, balona yakın bol form.","eşofmanaltı"),
127:("Tribal Star Nakışlı Eşofman Altı","Tribal çizgilerle kurulmuş küçük bir yıldız nakışı.","tribal"),
131:("VNM Kışlık Oversize Eşofman Altı","Kanat formunda VNM nakışı, kalın kışlık kumaş.","kışlıkeşofman"),
133:("Wolf Nakışlı Baggy Eşofman Altı","Tek çizgiyle çizilmiş gibi duran küçük kurt başı nakışı.","nakışlıeşofman"),
135:("Yazlık Basic Baggy Eşofman Altı","Nakış da baskı da yok, hafif kumaş ve bol kesim var.","basic"),
136:("Yazlık Kareli Pijama Altı","İnce kumaş üzerine kareli desen, bol kesim.","kareli"),
137:("Yıkamalı Parçalı Baggy Eşofman Altı","Parça dikişler ve yıkama efekti yüzeyi hareketlendiriyor.","yıkamalı"),
138:("ZAEE Astro Silikon Eşofman Altı","Logo kabartma silikon baskı, dokununca hissediliyor.","baggyeşofman"),
139:("ZAEE FC Nakışlı Eşofman Altı","Futbol armasından gelen küçük bir ZAEE FC nakışı.","zaeefc"),
140:("ZAEE Kışlık Lastikli Paça Eşofman Altı","Paça lastikli ve toplu, önde küçük ZAEE nakışı.","kışlıkeşofman"),
142:("ZAEE NMT Taşlı Baggy Eşofman Altı","Bacağın yanından paçaya inen el yazısı, taşlarla.","taşlıeşofman")}
TON={'Siyah':'gri','Gri':'gri','Gümüş Gri':'gri','Light Grey':'gri','Çimento Gri':'gri','Füme':'duman','Kurşun':'duman','Antrasit':'duman','Lacivert':'mavi','Gece Mavi':'mavi','Kobalt Mavi':'mavi','Saks Mavi':'mavi','Mavi':'mavi','Bordo':'kirmizi','Kırmızı':'kirmizi','Koyu Kırmızı':'kirmizi','Ateş':'kirmizi','Mürdüm':'mor','Pembe':'pembe','Bebek Pembesi':'bebek','Haki Yeşil':'yesil','Çam Yeşili':'yesil','Kamuflaj':'yesil','Krem':'krem','Beyaz':'krem','Bej':'krem','Buğday':'krem','Sarı':'krem','Acı Kahve':'kahve','Kahverengi':'kahve','Siyah Eskitme':'duman','Fırtına Gri':'gri'}
R={'gri':('#f0f0ee','#c2c4c6'),'duman':('#e3e5e6','#a9afb4'),'kirmizi':('#f6dfda','#d79e97'),'mavi':('#e0e7f2','#9fafcc'),'pembe':('#fce5ed','#efafc6'),'bebek':('#fff0f3','#f3ccd6'),'krem':('#f6f0e5','#d8c8aa'),'yesil':('#e6ebdf','#afbca0'),'mor':('#ebe2ec','#bca5c0'),'kahve':('#efe4d9','#c6ab93')}
def ek(k):
    v=[c for c in k.lower().replace('ı','ı') if c in 'aeıioöuü'][-1]; return {'a':'mı','ı':'mı','e':'mi','i':'mi','o':'mu','u':'mu','ö':'mü','ü':'mü'}[v]
kucuk=lambda s:s.replace('I','ı').replace('İ','i').lower()
def ciftler(n):
    ks=[k for k in renkler(n) if k in TON and dosya(n,k)]; o=[]
    r=random.Random(n); 
    while len(ks)>1:
        a=ks.pop(0); f=[k for k in ks if TON[k]!=TON[a]] or ks; b=r.choice(f); ks.remove(b); o.append((a,b))
    return o[:2]
def kart(n,a,b):
    ink='#17130f'; t,sub,son,tm,pal,mo=M[n]; o=''
    for k,c in((a,'0 0,620px 0,460px 1620px,0 1620px'),(b,'620px 0,100% 0,100% 100%,460px 100%')):
        c1,c2=R[TON[k]]; o+=f'<div style="position:absolute;inset:0;clip-path:polygon({c});--b2:{c2};background:linear-gradient(165deg,{c1},{c2})">{getattr(tema,tm)(PAL[pal][2],mo,random.Random(n))}</div>'
    o+='<svg style="position:absolute;inset:0" width="1080" height="1620"><path d="M620 0L460 1620" stroke="#fff" stroke-width="7"/></svg>'; o2=''
    for k,x in((a,278),(b,802)):
        f=dosya(n,k); pw,ph,_=bilgi(f); w=min(500,690*pw/ph); s,l,h=urun(f,x,1236-w*ph/pw,w,k,ink); o+=s; o2+=l
    o+=o2+f'<div style="position:absolute;left:488px;top:790px;width:104px;height:104px;border-radius:50%;background:#fff;color:{ink};font:700 30px/100px Inter;text-align:center;box-shadow:0 10px 26px rgba(0,0,0,.22)">ya da</div>'
    B_=b if TON[b]!='' else b
    return sayfa(o,pal,logo(ink,96)+baslik(f'{a[0]+kucuk(a[1:])} {ek(a)},|{kucuk(b)} {ek(b)}?',A[n][0],ink,176,92)+alt(ink,'Hangisi? Yorumlara yaz'),1620)
def liste():
    p1=[];p2=[]
    for n in A:
        c=ciftler(n)
        if c: p1.append((n,)+c[0]+(1,))
        if len(c)>1: p2.append((n,)+c[1]+(2,))
    return p1,p2
if __name__=='__main__':
    os.makedirs(B+'gc',exist_ok=True); p1,p2=liste(); P=p1+p2; print(len(p1),len(p2)); i,m=map(int,sys.argv[1].split('/'))
    ciz([(f'{B}gc/{n:03d}-{sl(a)}-{sl(b)}.jpg',kart(n,a,b),1620) for n,a,b,_ in P[i::m]])
