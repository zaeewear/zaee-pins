from m import *
def U(v):return lambda u:v+0*u
def multi(im,items,wr=.35,seed=0):
    for m,c in items:im=ink(im,wear(m,seed,wr),c)
    return im
@L(21,'ZAEEGOTH','Aşınmış tek renk serigrafi','Yosun yeşili penye','Dört gotik harf satıra dizilmedi, birbirine kilitlenip tek bir mühür oldu. Baskı bilerek eskitildi, sanki yıllardır giyiliyor.','Tişört sırtı, hoodie')
def f21():
    im=ground('jersey','#3E4631',21);z=lambda c,x,y,r=0:tx(c,'unifrakturcook',x,y,x+640,y+700,0,False,r);m=np.maximum.reduce([z('Z',190,330),z('A',770,330),z('E',190,975),z('E',770,975)]);d=sdf(m);m=aa(gf(d,2)+3);fr=band(rotm(rect(300,500,1300,1500),45),0,12);k=aa(-sdf(m)-16);m=np.maximum(m,fr*k)
    return ink(im,wear(crack(m,3,46,.35),4,.62,5,22),'#E9DDB9')
@L(22,'ZAEE FC','Çatlak plastizol, forma arması','File forma kumaşı','Tribün armalarının ağırlığını sevdik, renklerini sevmedik. Kırmızı beyaz yerine mor ve şeftali; aslan ve taç yerine ortadan bölünen dev bir Z.','Futbol forması, kısa kol tişört')
def f22():
    im=ground('mesh','#E9E2D2',22);t=np.linspace(0,1,40);R=[(260,430)]+[(800+540*np.cos(a),0) for a in []];sh=np.r_[[[250,440],[800,360],[1350,440]],bez([(1350,440),(1400,1000),(1240,1420),(800,1680)],50),bez([(800,1680),(360,1420),(200,1000),(250,440)],50)];S=pg(sh);d=sdf(S);Zz=tx('Z','bowlbyone',470,740,1130,1330,0,False);ring_=aa(d)
    st=((X-800)//110%2==0)*1.;im=lay(im,'#2B1747',ring_,.25,5);inn=aa(d-24);im=ink(im,crack(inn,1,40,.8),'#F5A27A');im=ink(im,crack(aa(d-44),1,40,.8),'#4B2A7B');im=ink(im,crack(aa(d-44)*st,1,40,.8),'#5F3A95')
    im=ink(im,crack(grow(Zz,16)*aa(d-44),1,40,.8),'#2B1747');im=ink(im,crack(Zz,1,40,.9),'#F6E7CF');b=np.maximum(rect(190,520,1410,690,10),0);im=ink(im,b,'#2B1747');im=ink(im,crack(rect(206,536,1394,674,4),1,40,.8),'#F5A27A');return ink(im,crack(tx('ZAEE FUTBOL','bowlbyonesc',260,560,1340,650,.05),1,40,.6),'#2B1747')
@L(23,'ZAEE 06','İki renk baskı, hız kesikleri','Kırık beyaz penye','06 Ankara\'nın plakası, bizim de yarış numaramız. Rakamların arkasında kalan şeritler hızı değil, kalemin sağa kaçan alışkanlığını gösteriyor.','Tişört sırtı, yarış ceketi')
def f23():
    im=ground('jersey','#EFE9DC',23);n=tx('06','racingsansone',330,560,1420,1320,.0,False);k=np.zeros((M,N));
    for i,y in enumerate(range(600,1320,72)):
        L0=[60,180,110,240,40,150,90,220,130,60][i%10];k=np.maximum(k,rect(L0,y,760,y+34-i*2))
    k=k*aa(-sdf(n)-18);im=multi(im,[(k,'#1C7C7D')],.3,2);im=multi(im,[(drop(n,26,30)*aa(-sdf(n)-7),'#1B1B1F'),(n,'#E4422D')],.32,3);b=pg([(300,1400),(1500,1400),(1450,1560),(250,1560)]);im=multi(im,[(b,'#1B1B1F')],.3,4);t=tx('ZAEE RACING','racingsansone',330,1430,1420,1532,.06);im=ink(im,wear(t,5,.3),'#EFE9DC');q=((X//44+Y//44)%2==0)*rect(1090,430,1486,518);return multi(im,[(q,'#1B1B1F')],.3,6)
@L(24,'ZAEESOUND','Tram baskı, plak yüzeyi','Kömür gri penye','Plağın olukları aslında bir ses kaydının çizimi. Burada oluklar ZAEE harflerine rastlayınca kalınlaşıyor, yani plak bizim adımızı çalıyor.','Oversize tişört')
def f24():
    im=ground('jersey','#2A2A2E',24);cx,cy=800,960;q=np.hypot(X-cx,Y-cy);a=np.arctan2(Y-cy,X-cx);g=circ('ZAEE  ZAEE  ZAEE  ','anton',cx,cy,470,230,-180,180);e=gf(g,3);w=q+0*e;l=aa(((.13+.31*gf(g,1))-np.abs(w/12.5%1-.5))*9)*aa(700-q)*aa(q-262);sh=.55+.45*np.abs(np.cos(a+.7))**6;l=l*np.where(noise(2,1,1)*.12+sh>.52+.12*noise(3,2,1),1,.30);im=ink(im,l,'#EDE4D3');lb=aa(250-q)*aa(q-20);im=ink(im,wear(lb,3,.2),'#E9623A');im=ink(im,wear(tx('SOUND','bowlbyonesc',610,780,990,890,.05),2,.2),'#2A2A2E');im=ink(im,tx('SIDE Z  33 RPM','michroma',640,1050,960,1080,.05)*1.,'#2A2A2E');im=ink(im,band(disk(cx,cy,232),0,4),'#2A2A2E')
    return im
@L(25,'ZAEEHEAT','Grenli renk geçişi, su bazlı baskı','Siyah penye','Termal kameradan bakınca kumaş değil sıcaklık görünür. Harfin ortası en sıcak yer, kenara doğru soğuyor.','Hoodie, uzun kollu')
def f25():
    im=ground('jersey','#17151C',25);m=arch(each('ZAEE','climatecrisis' if 0 else 'dela-gothic-one',26,330,760),130,1470,lambda u:560+90*np.cos(u*3.14*2),lambda u:1440-90*np.cos(u*3.14*2));d=sdf(m);t=np.clip(gf(np.clip(d,-60,60),16)/52+.42+.10*noise(300,3,2)+.05*noise(1.6,4,1),0,1);P=[(0,'#17151C'),(.18,'#3A1C71'),(.38,'#B5179E'),(.56,'#F3553C'),(.74,'#FFB02E'),(.95,'#FFF6C9')];C=np.stack([np.interp(t,[p[0] for p in P],[hx(p[1])[i] for p in P]) for i in range(3)],-1);return ink(im,np.clip(t/.10,0,1),C.astype('f4'),.98)
@L(26,'ZAEEPOST','Posta pulu, iki renk ofset','Kraft kâğıt','Mektup göndermek yavaş ve özenliydi. Pulun üstündeki güvercin yerine, kanadını Z gibi kıran bir kuş var; damga dalgası harflerin üstünden geçiyor.','Etiket, paket bandı, tişört göğsü')
def f26():
    im=ground('paper','#B98F62',26)*(1+.03*noise(2,1,1))[...,None];r=rect(300,330,1300,1670);hol=np.zeros((M,N),'u1')
    for x in range(300,1301,50):
        for y in(330,1670):cv2.circle(hol,(x,y),15,255,-1,cv2.LINE_AA)
    for y in range(330,1671,50):
        y=int(330+(y-330)*1340/1300) if 0 else y
        for x in(300,1300):cv2.circle(hol,(x,y),15,255,-1,cv2.LINE_AA)
    s=r*(1-hol/255.);im=lay(im,ground('paper','#F5EEDC',3),s,.7,8);b=rect(362,392,1238,1608);im=mix(im,'#1F5A55',b*.97);sk=rect(382,412,1218,1588)
    t=np.clip((Y-412)/1100,0,1);im=mix(im,'#F2B8A0',sk*lines(.15+.75*(1-t),13,0));B=np.zeros((M,N),'u1');poly(B,np.r_[bez([(480,760),(640,640),(860,700),(1130,560)]),bez([(1130,560),(960,820),(800,850),(720,860)]),bez([(720,860),(840,930),(980,960),(1100,1100)]),bez([(1100,1100),(860,1130),(640,1050),(600,930)]),bez([(600,930),(560,860),(500,850),(480,760)])]);B=B/255.;im=mix(im,'#F5EEDC',grow(B,10)*sk);im=mix(im,'#C4412F',B);im=mix(im,'#F5EEDC',disk(560,790,11));fe=np.zeros((M,N))
    for i in range(5):fe=np.maximum(fe,ln(bez([(700+i*52,800-i*18),(840+i*40,760-i*20),(980+i*22,680-i*14)],20),7))
    for i in range(4):fe=np.maximum(fe,ln(bez([(720+i*46,930+i*18),(820+i*42,980+i*20),(960+i*24,1030+i*12)],20),7))
    im=mix(im,'#F5EEDC',fe*B);im=mix(im,'#1F5A55',rect(382,1220,1218,1588));im=mix(im,'#F5EEDC',tx('ZAEE','chonburi',440,1275,1160,1455,.05));im=mix(im,'#F2B8A0',tx('POSTA','michroma',650,1500,950,1540,.35))
    c=np.zeros((M,N));qq=np.hypot(X-1180,Y-470);c=np.maximum(aa(6-np.abs(qq-190)*2),aa(5-np.abs(qq-140)*2));c=np.maximum(c,circ('ZAEE  ANKARA  ZAEE  ANKARA  ','michroma',1180,470,165,26,-180,180))
    for i in range(6):c=np.maximum(c,aa(5-np.abs(Y-(370+i*42)-13*np.sin(X/38))*1.6)*aa(980-X)*aa(X-330))
    c=wear(c,8,.7,5);return im*(1-.80*c)[...,None]
@L(27,'ZAEETICKET','Tipo baskı bilet, koçan perforesi','Buz mavisi karton','Elimizde kalan son bilet hep cepte unutulandır. Kalkış Ankara, varış boş bırakıldı; gerisini giyen doldursun.','Cep baskısı, kartvizit, ürün etiketi')
def f27():
    im=ground('paper','#2B2F3A',27);p=rect(230,240,1370,1760,30)*(1-disk(230,1330,46))*(1-disk(1370,1330,46));c=ground('paper','#BFDDE3',4);im=lay(im,c,p,.9,16);I='#1D2A52';R='#D9402B';W=lambda m,s=1:wear(m,s,.35,3)
    def K(im,m,c,s=1):return mix(im,hx(c)*np.ones((M,N,1)),W(m,s)*p*.95)
    im=K(im,band(rect(270,280,1330,1290,14),0,8),I);im=K(im,rect(300,310,1300,440),I);im=K(im,rect(0,0,1,1),I);im=mix(im,c,tx('TEK YÖN BİLET','leaguegothic',340,335,1260,420,.12)*.97)
    im=K(im,tx('ZAEE','ultra',320,480,1280,860,0,False),R,3);im=K(im,rect(320,890,1280,898),I)
    for (a,b,y) in(('KALKIŞ','ANKARA',930),('VARIŞ','· · · · · · ·',1100)):im=K(im,place(glyph(a,'michroma',300),330,y+44,560,y+80,True),I);im=K(im,place(glyph(b,'graduate',400),620,y,1270,y+120,True),I)
    im=K(im,((Y//9)%2==0)*0+np.abs(Y-1330).__lt__(3)*((X%34)<18)*(X>280)*(X<1320)*1.,I);im=K(im,tx('KOÇAN','leaguegothic',310,1400,560,1500,.1),I);im=K(im,rotm(tx('Nº 0006','vt323',900,1400,1290,1500),0),R);r=rng(3);x=310;b=np.zeros((M,N))
    while x<1280:w=r.choice([5,5,9,14]);b=np.maximum(b,rect(x,1540,x+w,1690));x+=w+r.choice([6,9,14])
    return K(im,b,I)
@L(28,'ZAEESWAN','Tek çizgi amblem, flok baskı','Vişne çürüğü penye','Z harfini bir kez kırmadan, kuğu boynu gibi kıvırarak çizdik. Harf mi kuş mu olduğuna bakan karar veriyor.','Göğüs amblemi, şapka')
def f28():
    im=ground('jersey','#4A1428',28);n=stroke([(560,610),(700,520),(870,540),(920,680),(800,850),(620,1010),(520,1180),(620,1330),(860,1370),(1110,1290),(1240,1090)],lambda u:np.interp(u,[0,.05,.16,.42,.7,.88,1],[26,54,58,56,118,150,8]));bk=pg([(585,585),(430,672),(600,655)]);w=np.zeros((M,N))
    for i in range(5):w=np.maximum(w,stroke([(700+i*34,1330-i*6),(840+i*42,1180-i*36),(960+i*48,1010-i*52),(1130+i*28,900-i*66)],lambda u:58*np.sin(np.pi*np.clip(u*.9+.05,0,1))**.7+4))
    gap=np.zeros((M,N))
    for i in range(5):gap=np.maximum(gap,stroke([(726+i*34,1345-i*6),(866+i*42,1196-i*36),(986+i*48,1026-i*52),(1150+i*28,920-i*66)],9))
    m=np.maximum(n,w)*(1-gap*(X>690)*(Y>560));m=m*(1-disk(690,592,12));im=puff(im,m,'#F6E9E1',10,.5,.02,.8);im=puff(im,bk,'#F08A4B',9,.5,.02,.6);wv=np.zeros((M,N))
    for i in range(3):wv=np.maximum(wv,stroke([(430+i*90,1500+i*52),(600+i*50,1475+i*52),(800,1505+i*52),(1000-i*50,1475+i*52),(1180-i*90,1500+i*52)],14))
    im=puff(im,wv,'#F6E9E1',7,.4,.02,.6);return puff(im,tx('ZAEE','poiretone',640,1690,960,1770,.3)*0+tx('ZAEE','federo',650,1690,950,1770,.35),'#F6E9E1',5,.4,.02,.3)
@L(29,'ZAEEFLUX','Çizgi kaydırma, op-art','Krem penye','Tek bir harf bile çizilmedi. Düz inen şeritler, ZAEE\'nin olduğu yerde yana kayıyor ve göz kelimeyi kendi tamamlıyor.','Tişört, poster')
def f29():
    im=ground('jersey','#F1EADB',29);g=np.maximum(tx('ZA','dela-gothic-one',210,350,1390,960,.0,False),tx('EE','dela-gothic-one',210,1040,1390,1650,.0,False));h=gf(g,9);x=X+Y*.0+h*34;l=aa((.27-np.abs(x/34%1-.5))*34);b=rect(110,190,1490,1810);c=np.where((X+Y*0)[...,None]<9999,hx('#17407A'),hx('#000000'));k=gf(g,2)[...,None];return ink(im,wear(l*b,2,.12),(hx('#17407A')*(1-k)+hx('#E2472F')*k).astype('f4'))
@L(30,'ZAEECHECK','Dama deformasyonu','Fıstık yeşili penye','Dama zemini masa örtüsü kadar düzdür, altına bir şey koyana kadar. Harfler kumaşın altından yukarı itiyor.','Kısa kol gömlek, skate tişört')
def f30():
    im=ground('jersey','#C9DE9B',30);g=arch(each('ZAEE','rubikmonoone',30,330,640),170,1430,lambda u:640+60*np.cos(u*6.28),lambda u:1330+60*np.cos(u*6.28));d=sdf(g);h=np.sqrt(np.clip(1-(1-np.clip(d/52,0,1))**2,0,1));h=gf(h,5);gy,gx=np.gradient(gf(h,4));x=X-gx*1500-h*26;y=Y-gy*1500-h*38;c=((np.floor(x/62)+np.floor(y/62))%2==0)*1.;c=gf(c,.7);b=rect(120,200,1480,1800,0);C=np.where((d>0)[...,None],hx('#E0452F'),hx('#22402F'));im=ink(im,c*b,C.astype('f4'));l,_=light(h*34);im=im*(1-aa(d+6)*(1-(.62+.5*l)))[...,None];return im
@L(31,'ZAEETYPE','Ahşap tipo, üst üste baskı','Pamuk kâğıt','Tipo ustasının kasasında aynı boydan dört harf kalmamıştı. O yüzden her harf başka bir aileden geldi, mürekkepler birbirinin üstüne bindi.','Poster, tişört sırtı')
def f31():
    im=ground('paper','#F0E7D3',31);r=[('Z','ultra','#E23D28',130,260,900,1010,-2),('A','leaguegothic','#1B6CA8',700,230,1290,1230,3),('E','dela-gothic-one','#F2A71B',210,860,1000,1740,2),('E','rye','#1D5B4F',820,1010,1480,1760,-3)]
    for i,(c,f,k,x0,y0,x1,y1,a) in enumerate(r):
        m=tx(c,f,x0,y0,x1,y1,0,False,a);g=np.sin(X/5.5+1.6*noise(180,i,2)+Y/900)*.5+.5;gr=aa((g+.45*noise(40,i+5,3)+.9)*3-.2);w=wear(m*np.clip(.80+.2*gr,0,1)*(1-.5*(1-gr)*(noise(5,i+9,2)>.3)),i+3,.34,3);im=im*(1-w[...,None]*(1-hx(k)*1.02))
    return im
@L(32,'ZAEERISO','Riso baskı, iki mürekkep üç renk','Ham kâğıt','Yalnızca pembe ve mavi mürekkep var. Üçüncü renk, ikisi çakıştığı için kendiliğinden doğuyor; hafif kayma hata değil, imza.','Afiş, zine kapağı, tişört')
def f32():
    im=ground('paper','#F4EEE1',32);pk,bl=hx('#FF5C7A'),hx('#1F6FD1');gA=.35+.5*(Y/M);a=np.maximum(disk(620,760,430)*dots(np.clip(1.05-Y/1500,0,1),11,18),tx('ZA','chango',180,860,1420,1420,-.02,False)*0+tx('ZAEE','chango',170,1010,1430,1420,-.03,False));b=np.maximum(disk(1010,1010,430)*dots(np.clip(Y/1650-.05,0,1),11,48),rotm(np.maximum(tx('ZAEE','chango',182,1000,1442,1410,-.03,False)*0,rect(180,1500,1420,1530)),0));s=np.maximum(b,tx('RISO','chango',860,1570,1420,1720,.02));a=np.maximum(a,rect(180,1570,800,1720));w=lambda m,k:wear(m,k,.25,3)*(.93+.07*noise(3,k,1));im=im*(1-w(a,1)[...,None]*(1-pk));return np.clip(im*(1-w(s,2)[...,None]*(1-bl)),0,1)
@L(33,'ZAEESTREET','Sprey şablon','Ham kanvas','Şablon kesildi, sprey biraz fazla yakın tutuldu. Taşan boya ve akan damla temizlenmedi, çünkü sokakta kimse temizlemez.','Bez çanta, iş ceketi')
def f33():
    im=ground('canvas','#CDBB98',33);m=np.maximum(tx('ZA','stardosstencil',250,330,1350,960,.0,False),tx('EE','stardosstencil',250,1010,1350,1640,.0,False));r=rng(4);sp=noise(1.6,2,1);o=np.clip(gf(m,30)*.9,0,1);ov=(o*.42+sp*.10>.20)*np.clip(gf(m,26)*1.6,0,1)*.55;fr=rotm(band(rect(120,190,1480,1790),0,3),0);im=mix(im,'#1D1C1F',gf(ov.astype('f4'),.7)*aa(sdf(rect(150,220,1450,1760))));im=mix(im,'#1D1C1F',np.clip(m*(.94+.08*noise(60,5,2)),0,1));dr=np.zeros((M,N),'u1')
    ys,xs=np.where((m>.5)&(np.roll(m,-3,0)<.5))
    for i in r.choice(len(ys),16,False):l=int(r.uniform(40,230));x,y=int(xs[i]),int(ys[i]);w=int(r.uniform(5,9));cv2.line(dr,(x,y-6),(x,y+l),255,w,cv2.LINE_AA);cv2.circle(dr,(x,y+l),w,255,-1,cv2.LINE_AA)
    im=mix(im,'#1D1C1F',dr/255.);pts=r.normal(0,1,(900,2))*[420,560]+[800,1000];d_=np.zeros((M,N),'u1')
    for x,y in pts:cv2.circle(d_,(int(x*8),int(y*8)),int(r.exponential(1.6)*8+5),255,-1,cv2.LINE_AA,3)
    return mix(im,'#E4502A',d_/255.*.0+0*m)*1. if 0 else mix(im,'#1D1C1F',d_/255.*.9)
@L(34,'ZAEEWORLD','Küre üzerine oturan yazı','Gece yeşili penye','Harita çizmedik, sınır da çizmedik. Dünya yalnızca kelimenin tekrarından oluşuyor; kutuplara gidildikçe harfler inceliyor.','Tişört sırtı')
def f34():
    im=ground('jersey','#0F2F2B',34);cx,cy,R=800,980,640;x,y=(X-cx)/R,(Y-cy)/R;q=x*x+y*y;z=np.sqrt(np.clip(1-q,0,1));a=np.radians(-18);y2=y*np.cos(a)-z*np.sin(a);z2=y*np.sin(a)+z*np.cos(a);b=np.radians(14);x3=x*np.cos(b)-y2*np.sin(b);y3=x*np.sin(b)+y2*np.cos(b);lat=np.arcsin(np.clip(y3,-1,1));lon=np.arctan2(x3,z2);n=7;bn=lat/(np.pi/n)+n/2;j=np.floor(bn);v=bn-j;g=glyph('ZAEE','anton',300,.03).astype('f4')/255;g=np.pad(g,((22,22),(30,30)));gh,gw=g.shape;u=(lon/(2*np.pi)*4+j*.33)%1;m=cv2.remap(g,(u*(gw-1)).astype('f4'),(v*(gh-1)).astype('f4'),cv2.INTER_LINEAR)*(q<1);al=(j%2==0);C=np.where(al[...,None],hx('#F1E7CE'),hx('#F27A54'));ring_=aa(5-np.abs(np.hypot(X-cx,Y-cy)-R-14));im=ink(im,np.maximum(wear(gf(m,.6),3,.25)*aa((1-np.sqrt(q))*R),ring_),np.where((ring_>.5)[...,None],hx('#F1E7CE'),C).astype('f4'));return im
@L(35,'ZAEECOPY','Fotokopi kayması','Fümeye çalan gri penye','Kelimeyi tarayıcının camında, ışık geçerken çektik. Makine satır satır okuduğu için hareket yazıya geçti.','Uzun kollu, zine')
def f35():
    im=ground('jersey','#B9B7B2',35);g=tx('ZAEE','bowlbyone',150,620,1450,1380,.0,False);r=rng(5);y=np.arange(M);sh=95*np.exp(-((y-1000)/95.)**2)-70*np.exp(-((y-1210)/60.)**2);st=np.repeat(r.normal(0,1,M//26+1),26)[:M]*(np.abs(y-1010)<260)*9;m=remap(g,X+(sh+st)[:,None],Y+30*np.sin(Y/90.)*np.exp(-((Y-900)/260)**2));t=np.clip(m*.98+.16*noise(1.5,1,1)*m-.03,0,1);t=(t+.10*noise(1.3,3,1)*(gf(m,20)>.02)>.5)*1.;sp=(noise(2.2,8,1)>3.1)*1.;ln_=(np.abs(X-1130)<1.6)*(noise(60,2,2)>-.2);return ink(im,np.clip(gf(np.maximum.reduce([t,sp,ln_]),.7),0,1),'#19181B')
@L(36,'ZAEEBIT','Bir bitlik piksel dizgi','Leylak penye','Eski ekranlar grinin ne olduğunu bilmezdi, yalnızca açık ve kapalı vardı. Güneşi ve gölgeyi o kısıtla, nokta nokta dizdik.','Tişört, telefon kılıfı')
def f36():
    im=ground('jersey','#C7B5E3',36);c=8;w,h=170,210;yy,xx=np.mgrid[:h,:w];B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.;T_=np.tile(B,(h//4+1,w//4+1))[:h,:w];q=np.hypot(xx-85,yy-78);t=np.where(q<62,1.05-(yy-16)/125.,0);t=np.where((q<62)&(yy>84)&((yy-84)%12<(yy-84)/9),0,t);hz=yy>126;t=np.where(hz,.12+.55*np.abs(np.sin((yy-126)**.62*1.9))*np.exp(-np.abs(xx-85)/60.),t);I=(t>T_)*1;g=gtx('ZAEE','silkscreen',150,46,.5) if 0 else gtx('ZAEE','pressstart2p',148,42,.5);I[150:192,11:159]=np.where(cv2.dilate(g.astype('u1'),np.ones((7,7)))>0,0,I[150:192,11:159]);I[150:192,11:159][g]=1
    m=np.repeat(np.repeat(I,c,0),c,1).astype('f4');F=np.zeros((M,N));F[160:160+h*c,120:120+w*c]=m;return ink(im,wear(gf(F,.8),2,.12),'#2C1A5B')
@L(37,'ZAEEGARAGE','İğne fırça çizgisi, iki renk','Siyah gabardin','Kaporta ustaları tek kılla, nefesini tutarak simetrik çizgi çeker. Desenin tamamı soldaki tek elin çizgileri, sağı onun aynası.','Çalışma ceketi sırtı, kasket')
def f37():
    im=ground('twill','#19181C',37);A=[[(800,1480),(640,1180),(300,1120),(250,860),(470,800),(560,960),(400,1010)],[(800,1330),(700,1010),(420,700),(200,560)],[(800,1240),(730,880),(560,560),(620,330),(740,430),(660,560)],[(800,1560),(560,1400),(330,1330),(130,1420)],[(800,1080),(690,760),(770,470),(800,250)],[(800,1640),(700,1530),(500,1520),(400,1640),(520,1720),(600,1640)]];B=[[(800,1420),(610,1080),(360,1040),(330,890),(470,860)],[(800,1290),(660,980),(370,790),(120,760)],[(800,1190),(700,820),(640,540),(700,280)],[(800,1610),(620,1460),(430,1440),(240,1560)],[(800,960),(740,760),(800,560)],[(800,1500),(660,1330),(420,1250),(180,1250)]]
    f=lambda u:3+9*np.sin(np.pi*np.clip(u,0,1))**.8
    for P,c in((B,'#D8362F'),(A,'#EFE2C2')):
        m=np.zeros((M,N))
        for p in P:q=stroke(p,f);m=np.maximum(m,q)
        m=np.maximum(m,m[:,::-1]);im=im*(1-aa(sdf(m)+7)*.75)[...,None];im=ink(im,m,c,.97)
    t=rect(470,1000,1130,1180,0);im=mix(im,ground('twill','#19181C',37),aa(sdf(tx('ZAEE','rye',500,1010,1100,1170,.04))+26));return ink(im,tx('ZAEE','rye',500,1010,1100,1170,.04),'#EFE2C2')
@L(38,'ZAEESUNNY','Psikedelik daire yazısı','Kavuniçi penye','Yetmişlerin konser afişlerinde harf boşluk bırakmaz, kabına yayılırdı. Dört harf bir güneşi dilim dilim paylaşıyor.','Plaj gömleği, plak çantası')
def f38():
    im=ground('jersey','#F29A3F',38);cx,cy,R=800,960,520;g=each('ZAEE','chango',16,330,900).astype('f4')/255;gh,gw=g.shape;R2=R*.87;u=(X-(cx-R2))/(2*R2);h=np.sqrt(np.clip(1-((X-cx)/R)**2,0,1))*R;wv=26*np.sin(u*9);v=(Y-(cy-h)+0)/(2*h+1e-3);m=cv2.remap(g,(u*(gw-1)).astype('f4'),(v*(gh-1)).astype('f4'),cv2.INTER_LINEAR);m=m*aa(R-np.hypot(X-cx,Y-cy));a=np.arctan2(Y-cy,X-cx);q=np.hypot(X-cx,Y-cy);ry=np.zeros((M,N))
    for lo,hi,c,k in((548,590,'#7A1E3A',0),(610,690,'#7A1E3A',1)):
        ry=np.maximum(ry,aa(q-lo)*aa(hi-q)) if k==0 else np.maximum(ry,aa(q-lo)*aa((.36-np.abs(a*32/6.283%1-.5))*60)*aa(hi+22*np.sin(a*16)-q))
    im=ink(im,wear(aa(R+0-q),2,.15),'#FBE7C2');im=ink(im,wear(m,3,.2),'#7A1E3A');return ink(im,wear(ry,4,.2),'#7A1E3A')
@L(39,'ZAEEBRU','Ebru dokusu dolgu','Suya bastırılmış kâğıt etkisi, krem zemin','Ebruda desen suyun üstünde kurulur, kâğıt yalnızca onu alır. Aynı teknenin iki farklı anı var: biri harfin içinde, diğeri hiç basılmadı.','İpek fular, gömlek astarı')
def f39():
    im=ground('paper','#F3ECDD',39);x,y=X.copy(),Y.copy()
    for k,(a,p,o) in enumerate(((46,210,0),(30,120,1),(17,64,2))):x=x+a*np.sin(y/p*2+k)+a*.6*noise(p*1.5,k,2);y=y+a*np.sin(x/p*1.6+k*2)+a*.6*noise(p*1.5,k+9,2)
    cb=(np.abs(((X)/84%1)-.5)*2)**1.5;y=y-cb*74;b=(y/58+.25*noise(200,4,2));j=np.floor(b).astype(int);r=rng(39);P=np.array([hx(c) for c in('#123B5D','#E9DCC0','#C73E3A','#1F7A6D','#E9DCC0','#E0A030','#5B2345')]);C=P[r.integers(0,7,900)[j%900]];f=b-j;C=C*(1-.35*np.exp(-(np.minimum(f,1-f)*58/2.2)**2))[...,None];m=tx('ZAEE','abrilfatface',130,560,1470,1420,-.02,False);im=im*(1-.12*shadow(m,3,4,5))[...,None];return mix(im,np.clip(C*(1+.03*noise(2,7,1))[...,None],0,1),m)
@L(40,'ZAEESELÇUK','Yıldız ve haç karo örgüsü','Sırlı turkuaz ve kobalt çini','Selçuklu saraylarında duvarlar sekiz köşeli yıldız ve haç karolarla örülürdü. Geometriye dokunmadık, ortadaki dört yıldıza kendi harflerimizi yerleştirdik.','İpek gömlek, kapüşon astarı')
def f40():
    S=400.;x=(X%S)-S/2;y=((Y+0)%S)-S/2;i=(X//S).astype(int);j=(Y//S).astype(int);sq=lambda x,y,r:r-np.maximum(np.abs(x),np.abs(y));dm=lambda x,y,r:r-(np.abs(x)+np.abs(y))/1.4142;R=S/2/1.4142+0;st=np.maximum(sq(x,y,R),dm(x,y,R));star=st>0;d=np.abs(st)
    mid=((i>=1)&(i<=2)&(j>=1)&(j<=2)&star);g=np.zeros((M,N))
    for k,c in enumerate('ZAEE'):cx=600+400*(k%2);cy=600+400*(k//2)+200*0;g=np.maximum(g,tx(c,'uncialantiqua',cx-92,cy-96,cx+92,cy+96))
    a=np.arctan2(y,x);q=np.hypot(x,y);orn=aa(7-np.abs(q-(62+20*np.cos(8*a))))+aa(12-q)+aa(5-np.abs(st-20));xc=((X+S/2)%S)-S/2;yc=((Y+S/2)%S)-S/2;qc=np.hypot(xc,yc);ac=np.arctan2(yc,xc);cr=aa(5-np.abs(-st-18))+aa(6-np.abs(qc-(40+22*np.cos(4*ac))))+aa(9-qc)
    r=rng(4);v=r.normal(1,.06,(9,9));tone=np.where(star,v[j.clip(0,8),i.clip(0,8)],r.normal(1,.05,(9,9))[((Y+S/2)//S).astype(int).clip(0,8),((X+S/2)//S).astype(int).clip(0,8)]);n=1+.05*noise(60,3,3)+.02*noise(3,4,1)
    C=np.where(star[...,None],hx('#EDEBDD'),hx('#1C97A3'));C=np.where(mid[...,None],hx('#1B3F94'),C);o=np.where(star,orn*(1-mid),cr).clip(0,1);oc=np.where(star[...,None],hx('#1B4FA0'),hx('#0E4F63'));C=C*(1-o[...,None])+oc*o[...,None];C=mix(C,'#F4EFDF',np.maximum(g,aa(5-np.abs(st-20))*mid));h=np.sqrt(np.clip((d-4)/14,0,1))*9+gf(noise(110,8,2),7)*1.2;l,nn=light(gf(h,1.2));C=np.clip(C*(tone*n*(.38+.86*l))[...,None],0,1);C=mix(C,'#B9B2A0',aa(4.5-d));sp=np.clip(l-.80,0,1)*.55*aa(d-6);return np.clip(C+sp[...,None],0,1)
if __name__=='__main__':go(D)
