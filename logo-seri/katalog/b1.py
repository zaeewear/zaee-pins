from m import *
@L(1,'ZAEE MONOGRAM','Saten sargı nakış, elde dikilmiş oval çerçeve','Krem polar','Tek bir Z, terzi imzası gibi tek nefeste yazıldı. İnce kıvrımlarla kalın gövde arasındaki fark, kalemin bastığı ve kalktığı yerleri gösteriyor.','Hoodie göğsü, gömlek manşeti')
def f1():
    im=ground('fleece','#EDE3D0',1);m=np.maximum(tx('Z','greatvibes',330,520,1290,1480),0);m=grow(m,3);c,a=satin2(m,'#1C3F94',4.6,14,9);im=lay(im,c,a,.75,7)
    e=disk(800,1000,640,820);return run_(run_(im,e,0,'#C4452F',26,13,6),e,24,'#C4452F',10,10,4)
@L(2,'ZAEESTUDIO','Zincir işi yazı','Bordo gabardin','Eski atölye gömleklerindeki zincir işi, iğnenin ipliği halka halka ilerlettiği bir tekniktir. Yazı tek hatta aktı, altındaki kuyruk da aynı iplikle devam ediyor.','Ceket sırtı, bowling gömleği')
def f2():
    im=ground('twill','#5E1526',2);z=tx('Zaee','yellowtail',170,520,1430,1160,rot=6);t=stroke([(1330,900),(1420,1010),(1080,1130),(520,1220),(230,1330),(420,1370),(900,1260)],lambda u:46*np.sin(np.pi*np.clip(u*.92+.06,0,1))**.6+8);m=np.maximum(grow(z,5),t);im=lay(im,'#3A0A16',grow(m,16),.5,8);c,a=chain(m,'#FFC9B0',13,17);c=np.clip(c*1.45,0,1);im=lay(im,c,a,.6,5)
    c,a=satin3(tx('STUDIO','bowlbyonesc',560,1390,1330,1510,.12),'#F6E7C8',90,4.2);return lay(im,c,a,.6,4)
@L(3,'ZAEEGARDEN','Saten çiçek nakışı, serbest el','Yıkanmış denim','Harfler tarla gibi düşünüldü: önce sap çekildi, sonra çiçekler harfin izini takip ederek açtı. Yazı yaklaştıkça bahçeye, uzaklaştıkça ZAEE\'ye dönüşüyor.','Denim ceket sırtı')
def f3():
    im=ground('denim','#31486B',3);r=rng(5);g=np.maximum(tx('ZA','bowlbyone',130,330,1470,970,.02,False),tx('EE','bowlbyone',130,1040,1470,1680,.02,False))
    d=sdf(g);ed=np.argwhere(d>30);pts=[];
    for i in r.permutation(len(ed)):
        y,x=ed[i]
        if all((x-a)**2+(y-b)**2>45**2 for a,b in pts):pts.append((x,y))
        if len(pts)>420:break
    G=np.zeros((M,N));lf=[]
    for x,y in pts:
        a=r.uniform(-2.3,-.8);lf+=[petal(x,y,r.uniform(44,66),a+np.pi+r.normal(0,.6),11),petal(x,y,r.uniform(40,60),a+np.pi+r.normal(0,1.2),10)]
    G=np.zeros((M,N),'u1')
    for p in lf:poly(G,p)
    c,a=satin3(g,'#2E6B43',35,4,14,5);im=lay(im,c,a,.7,6);c,a=satin3(G/255.*aa(d+3),'#5E9A62',-35,4,9,6);im=lay(im,c,a,.5,3)
    cols=['#F2C14E','#E8574A','#F7E9DC','#F29CB0','#8FB8E8'];K=[np.zeros((M,N),'u1') for _ in cols];C=np.zeros((M,N),'u1')
    for x,y in pts:
        k=r.integers(5);R=r.uniform(24,34);n=r.integers(5,8);o=r.uniform(0,6)
        for q in range(n):poly(K[k],petal(x,y,R,o+q*6.283/n,R*.30))
        cv2.circle(C,(int(x),int(y)),8,255,-1,cv2.LINE_AA)
    for k,cc in enumerate(cols):c,a=satin2(K[k]/255.,cc,3.6,9,5,k);im=lay(im,c,a,.6,4)
    c,a=satin3(C/255.,'#6B3A1E',0,3.4,8,4);return lay(im,c,a,.5,3)
@L(4,'ZAEEINDIGO','Sashiko, elde yürütme dikişi','Çivit mavisi kanvas','Japon tamir dikişi sashiko, kumaşı hem onarır hem süsler. Burada harfler ayrıca çizilmedi, desen yön değiştirdiği için görünüyorlar.','Kimono kesim ceket, bez çanta')
def f4():
    im=ground('canvas','#1E2E54',4);g=arch(each('ZAEE','rubikmonoone',46,330,620),150,1450,lambda u:690+0*u,lambda u:1310+0*u)>.5
    R=70;S1=np.zeros((M,N));k=np.zeros((M,N),'f4');s=np.zeros((M,N),'f4');best=np.full((M,N),9e9)
    for row_ in range(-1,int(M/(R*.5))+3):
        cy=row_*R*.5;cx=(np.round((X/(2*R))-(row_%2)*.5)+(row_%2)*.5)*2*R;q=np.hypot(X-cx,Y-cy);ins=(q<=R+3)&(Y<=cy+2)
        d=np.min([np.abs(q-R*z) for z in(1,.68,.36)],0);k=np.where(ins,d,k);s=np.where(ins,np.arctan2(Y-cy,X-cx)*np.maximum(q,1),s)
    p=34.;u=np.abs((X+Y)/p/1.414%1-.5)*p;w=np.abs((X-Y)/p/1.414%1-.5)*p;kk=np.minimum(p/2-u,p/2-w);ss=np.where(p/2-u<p/2-w,(X-Y)/1.414,(X+Y)/1.414)
    d=np.where(g,kk,k);t=np.where(g,ss,s);o=(t%21);x=np.clip(np.maximum(-o,o-13),0,None);wd=np.where(g,3.1,2.3);q=np.hypot(d,x)/wd;a=aa((1-q)*wd,1.2);tw=.86+.14*np.sin(o*1.4);C=np.where(g[...,None],hx('#FFF6E4'),hx('#8FA6CF'));return lay(im,np.clip(C*((.6+.5*np.sqrt(np.clip(1-q**2,0,1)))*tw)[...,None],0,1),a,.6,3)
@L(5,'ZAEECAMP','Tam nakış arma, overlok kenar','Haki kanvas','Gün batımı üç iplik rengiyle kuruldu, dağın gölgesi yalnızca dikiş yönü değiştiği için koyu görünüyor. Kamp çantalarına dikilen eski armalar gibi.','Şapka, sırt çantası, mont kolu')
def f5():
    im=ground('canvas','#7C7A55',5);p=np.maximum(disk(800,900,560)*(Y<950),rect(240,900,1360,1420,90));im=patch(im,p,'#F0A24B',30,'#22392F',1,z=14);I=aa(sdf(p)-30)
    for y0,y1,c,k in((880,1010,'#E8683F',2),(1010,1200,'#C2413A',3)):t,a=tatami(rect(0,y0,1600,y1)*I,c,0,4.4,40,k);im=mix(im,t,a)
    t,a=satin3(disk(800,760,170)*I,'#FBE3A2',0,4.6,seed=4);im=lay(im,t,a,.4,3)
    A=pg([(200,1210),(470,860),(560,950),(800,640),(1010,900),(1110,800),(1420,1210),(1420,1500),(200,1500)])*I;t,a=tatami(A,'#2F5A4C',58,4.4,36,5);im=lay(im,t,a,.5,4)
    B=np.maximum(pg([(800,640),(1010,900),(1110,800),(1420,1210),(900,1210),(860,1000),(780,900)]),pg([(470,860),(560,950),(600,1210),(500,1210),(480,1000)]))*I;t,a=tatami(B,'#234539',-52,4.4,36,6);im=mix(im,t,a)
    t,a=satin3(pg([(800,640),(700,765),(760,740),(800,800),(850,740),(905,770)])*I,'#FBF3E0',80,4.2,seed=7);im=lay(im,t,a,.4,3)
    m=tx('ZAEE','bowlbyonesc',370,1120,1230,1350,.04)*I;im=lay(im,'#16241F',grow(m,9),0);t,a=satin3(m,'#FBE3A2',0,4.6);return lay(im,t,a,.5,4)
@L(6,'ZAEEATHLETIC','Şönil harf, keçe altlık','Petrol yün keçe','Kolej ceketinin dilini aldık, kalıbını değiştirdik: dört harf yan yana dizilmek yerine Z\'nin gövdesine tırmanıyor.','Varsity ceket göğsü')
def f6():
    im=ground('felt','#12444A',6);z=tx('Z','graduate',220,330,1380,1650,fit=False);z=grow(z,16);b=grow(z,34);t,a=felt(b,'#F3E6CC',8);im=lay(im,t,a,.9,14);im=run_(im,b,15,'#D9552B',22,10,5);t,a=chenille(z,'#E86A33',1,22);im=lay(im,t,a,.7,7)
    m=tx('ATHLETIC','bowlbyonesc',300,930,1300,1080,.03,rot=49);k=grow(m,20);t,a=felt(k,'#F3E6CC',6);im=lay(im,t,a,.9,10);t,a=satin3(m,'#12444A',49,4.4);return lay(im,t,a,.6,3)
@L(7,'ZAEEFLORA','Kanaviçe','Keten etamin','Çeyiz sandıklarından tanıdık kanaviçe tekniği, bu kez gotik harflerle. Güller harfin arkasından geçiyor, ikisi de aynı haç dikişiyle örülü.','Gömlek cebi, bez çanta')
def f7():
    w,h=118,148;I=np.full((h,w),0);g=gtx('ZAEE','unifrakturcook',96,46,.42);r=rng(3)
    def rose(cx,cy,R):
        yy,xx=np.mgrid[:h,:w];q=np.hypot(xx-cx,yy-cy);a=np.arctan2(yy-cy,xx-cx);e=q+1.1*np.sin(a*5+1)+0
        for k,c in((1,2),(.74,3),(.52,2),(.34,4),(.16,3)):I[e<R*k]=c
        I[(e<R*.9)&(np.abs(((a+q*.42)%1.256)-.6)<.16)]=4
    def leaf(cx,cy,a,R):
        yy,xx=np.mgrid[:h,:w];u=(xx-cx)*np.cos(a)+(yy-cy)*np.sin(a);v=-(xx-cx)*np.sin(a)+(yy-cy)*np.cos(a);z=(u>0)&(u<R)&(np.abs(v)<np.sin(np.clip(u/R,0,1)*np.pi)*R*.27);I[z]=5;I[z&(np.abs(v)<.7)]=6
    for x,y,a in((36,32,3.4),(36,32,2.4),(80,30,-.3),(80,30,.6),(59,24,-1.2),(59,24,-2),(36,116,3.4),(36,116,2.5),(80,118,.2),(80,118,1),(59,124,1.2),(59,124,2)):leaf(x+9*np.cos(a),y+9*np.sin(a),a,16)
    rose(59,26,15);rose(33,34,10);rose(85,34,10);rose(59,121,15);rose(33,113,10);rose(85,113,10)
    I[51:97,11:107][g]=1
    c,a=stitchgrid(I,['#ffffff','#23262E','#C22B3B','#E8707A','#8E1626','#3F7A4B','#6FAE62'],'cross',13,13,1);im=ground('canvas','#E9DDC4',7);return lay(im,c,a*(np.repeat(np.repeat(I,13,0),13,1)[:0].size==0)*mk(I,13),.5,3)
def mk(I,c,z=0):
    h,w=I.shape;i=np.floor((X-(N-w*c)/2)/c).astype(int);j=np.floor((Y-(M-h*c)/2)/c).astype(int);return ((I[j.clip(0,h-1),i.clip(0,w-1)]!=z)&(i>=0)&(i<w)&(j>=0)&(j<h))*1.
@L(8,'ZAEENORD','İntarsia triko','Kalın örgü yün','Kış kazağı motiflerinin ritmi, kar tanesi yerine Z ve E harflerinden kuruldu. Desen baskı değil, her ilmek kendi rengiyle örülmüş gibi çizildi.','Triko kazak, bere')
def f8():
    w,h=72,100;I=np.zeros((h,w),int);z=gtx('Z','silkscreen',8,8);e=gtx('E','silkscreen',6,8)
    for y,c in((0,1),(1,2),(2,1),(24,2),(25,1),(26,2),(73,2),(74,1),(75,2),(97,1),(98,2),(99,1)):I[y]=c
    for i in range(6):
        for y,c in((8,1),(84,1)):I[y:y+8,i*12+2:i*12+10][z if i%2==0 else z[:,::-1]]=c
    for i in range(72):
        for y in(19,79):I[y+abs(i%8-4)-1,i]=2;I[y+abs(i%8-4),i]=1
    I[36:64,4:68][gtx('ZAEE','bowlbyone',64,28,.5)]=1
    for i in range(36):I[31+(i%2),i*2]=2;I[67+(i%2),i*2]=2
    c,a=stitchgrid(I,['#1F4B4A','#F1E6D2','#D8973C'],'knit',22.4,20.2,2);return c
@L(9,'ZAEEDUSK','Duvar halısı dokuması','Yün gobelen','Bir manzara halısı gibi: güneş A\'nın içinde batıyor, tepeler harflerin tabanından başlıyor. Renkler düz geçmiyor, iplik iplik karışıyor.','Battaniye, dokuma ceket')
def f9():
    w,h=160,250;r=rng(4);yy,xx=np.mgrid[:h,:w];n=r.normal(0,1,(h,w));sk=yy/150+n*.045;I=np.digitize(sk,[.22,.42,.6,.78,.95]);q=np.hypot(xx-80,(yy-104)*.64);I[q<34]=6;I[(q<34)&(((yy+0)//5)%2==0)&(yy>104)]=5
    for k,(b,a,f,c) in enumerate(((136,9,.05,7),(158,12,.037,8),(186,10,.06,9),(214,8,.045,10))):I[yy+n*1.1>b+a*np.sin(xx*f+k*2)+4*np.sin(xx*f*2.7+k)]=c
    g=gtx('ZAEE','shrikhand',138,62,.5);S=np.zeros((h,w),bool);S[94:156,14:152]|=g;I[94:156,11:149][g]=11;I[91:153,11:149][g]=12
    I[:4]=11;I[-4:]=11;I[:, :3]=11;I[:,-3:]=11
    return stitchgrid(I,['#28304F','#4B4170','#8A4C7A','#C85F63','#E88C55','#F3B765','#FBE1A0','#3F6B62','#2D5150','#1F3B40','#14282E','#1A1526','#FBF0DA'],'gobelin',10,8,3)[0]
@L(10,'ZAEEWAVE','Tafting halı','Yün ilmek','Harfin sesi duvara çarpıp yayılsa nasıl görünürdü? Her renk halkası ZAEE\'nin konturunu biraz daha büyük tekrar ediyor.','Halı, minder, mağaza duvarı')
def f10():
    m=arch(each('ZAEE','bagelfatone',34,330,620),260,1340,lambda u:780-60*np.sin(u*6.28),lambda u:1230-60*np.sin(u*6.28));d=gf(sdf(m),5);P=['#F4EBD6','#E4572E','#F3A712','#A8C686','#29738F','#E9B7C4','#7A2E3A'];k=np.where(d>0,0,np.ceil(-d/54)).astype(int);C=np.array([hx(P[i]) for i in [0]+[1+j%6 for j in range(40)]])[k.clip(0,40)]
    f=np.abs(((-d/54)%1)-.5)*2;h=np.where(d>0,1,np.clip((1-f)*7,0,1))**.5;r=rng(1);q=r.uniform((0,0),(N,M),(52000,2));D,I=cKDTree(q).query(np.c_[X.ravel(),Y.ravel()],1,workers=2);b=np.exp(-(D.reshape(M,N)/5)**2);return shade(C*r.normal(1,.05,52000)[I].reshape(M,N,1),gf(b,.7)*6+gf(h,2)*13,1,.34,.86)
@L(11,'ZAEEPATCH','Kırkyama, kapitone dikiş','Pamuklu yama kumaşlar','Atölyede artan kumaş çöpe gitmez. Dört harf dört ayrı kumaştan kesildi, etrafı elde kapitone edildi.','Yorgan mont, patchwork gömlek')
def f11():
    im=np.zeros((M,N,3),'f4');P=[('twill','#E9DCC0'),('denim','#5C7698'),('cord','#B5622F'),('canvas','#C9BFA5'),('twill','#8A9A6B'),('jersey','#D9A5A0'),('denim','#24344E'),('twill','#E3B24D')];r=rng(8);xs=[0,400,800,1200,1600];ys=[0,330,1000,1670,2000];G={}
    L_=[[0,1,2,4],[5,6,0,7],[7,0,6,5],[4,2,1,0]];edge=np.zeros((M,N))
    for j in range(4):
        for i in range(4):
            k=L_[j][i]
            if k not in G:G[k]=ground(P[k][0],P[k][1],k+(40 if k==1 else 0))
            im[ys[j]:ys[j+1],xs[i]:xs[i+1]]=G[k][ys[j]:ys[j+1],xs[i]:xs[i+1]]
    dx=np.min([np.abs(X-x) for x in xs[1:-1]],0);dy=np.min([np.abs(Y-y) for y in ys[1:-1]],0);q=np.minimum(dx,dy);im*=(1-.55*np.exp(-(q/7)**2))[...,None]*(.86+.14*np.clip(q/50,0,1))[...,None]
    A=[(0,1,'Z','denim','#24344E'),(1,1,'A','twill','#F1E3C2'),(2,1,'E','canvas','#C4492F'),(3,1,'E','twill','#2E5148')]
    for i,(c,_,ch,k,cc) in enumerate([(0,0,'Z','twill','#C4492F'),(1,0,'A','twill','#6B3F2C'),(0,1,'E','twill','#24453D'),(1,1,'E','denim','#1D2C49')]):
        x,y=c*800+110,335+_*670 if _==0 else 1005;m=tx(ch,'rammettoone',x,y+70,x+580,y+590,0,False);t=ground(k,cc,20+i);d=sdf(m);l,_1=light(np.sqrt(np.clip(d/12,0,1))*9);im=lay(im,np.clip(t*(.42+.8*l)[...,None],0,1),aa(d+noise(4,i,1)*.7),.8,8);im=run_(im,m,17,'#FFF4DC',19,10,4.5);kp=cv2.morphologyEx((m>.5).astype('u1'),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_RECT,(75,75)));fc,_2=cv2.findContours(kp,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cv2.drawContours(kp,fc,-1,1,-1);im=run_(im,grow(np.maximum(m,kp.astype('f4')),30),6,'#FFF4DC',15,11,3.6)
    return im
@L(12,'ZAEEWORKS','İsim arması, elde çekilmiş yazı','Çizgili iş gömleği','Benzin istasyonu gömleklerindeki isim arması herkesin adını taşırdı. Bizimki markanın adını taşıyor, yazısı makine değil el alışkanlığıyla akıyor.','İş gömleği, önlük')
def f12():
    im=ground('twill','#C9D2D6',12);s=((X/64)%1<.16)*1.;im=mix(im,'#33507E',gf(s,1)*.75);pl=np.exp(-((X-1390)/7)**2);im*=(1-.5*pl)[...,None];im=run_(im,rect(1410,-100,2100,2100),8,'#EDEBE2',22,9,5);p=disk(720,980,540,330);im=patch(im,p,'#F6F1E4',26,'#C1272D',2,ang=0,z=13);m=grow(tx('Zaee','molle',330,790,1110,1150,None,rot=4),2);c,a=satin2(m,'#C1272D',4.4,16,9);return lay(im,c,a,.55,4)
@L(13,'ZAEESAIL','Yelken bezi kesme aplike, zikzak dikiş','Ripstop naylon','Dört harf, dört işaret bayrağı gibi tasarlandı. Renkler denizde uzaktan seçilsin diye yan yana en çok ayrışan tonlardan seçildi.','Rüzgârlık, bel çantası')
def f13():
    im=ground('nylon','#F2EDE0',13);B=[(80,'#D7263D','#FFD23F'),(445,'#12355B','#F2EDE0'),(810,'#F46036','#12355B'),(1175,'#1B998B','#F2EDE0')]
    for i,(x,c,c2) in enumerate(B):
        y=[330,520,390,600][i];p=pg([(x,y),(x+345,y),(x+345,y+1050),(x+172,y+930 if i%2 else y+1050),(x,y+1050)]);t=ground('nylon',c,30+i);im=lay(im,t,p,.8,12);ch=tx('ZAEE'[i],'blackopsone',x+38,y+250,x+307,y+760,0,False)
        s=(pg([(x,y),(x+345,y),(x,y+345)]) if i%2==0 else rect(x,y,x+345,y+130));im=mix(im,ground('nylon',c2,40+i),s*.98*p);im=lay(im,ground('nylon',c2,50+i),ch,.6,5)
        d,q=arc(ch,26.);z=np.abs(((q/26)%1)-.5)*2;a=aa(2.6-np.abs(d-6-(z-.5)*15)*.62);im=lay(im,c,a*.95,.4,2);im=run_(im,p,13,'#FFFFFF',20,9,4.5)
    return im
@L(14,'ZAEELABEL','Dokuma etiket','Fitilli bere örgüsü','En küçük logo en çok görülendir. Etiketin zemini bilerek geniş bırakıldı, isim dört köşedeki dikiş kadar sakin duruyor.','Bere, atkı, ense etiketi')
def f14():
    p=58.;u=((X+3*noise(260,3,2))/p)%1;q=np.abs(u-.5)*2;h=np.sqrt(np.clip(1-q**2.4,0,1));v=(Y/15+np.abs(u-.5)*2.0)%1;s=np.sin(np.pi*v)**.4;l,_=light(gf(h,1.5)*22+s*h*3.2);im=np.clip(hx('#D96C2C')*((.20+.92*l)*(.55+.45*h)*(.80+.24*s)*(1+.05*noise(3,5,1)))[...,None],0,1)
    r=rect(330,760,1270,1230,8);g=ground('jersey','#1A1A22',3);w=np.sin(Y*2*np.pi/4.2)*.05+np.sin(X*2*np.pi/3.4)*.03;C=hx('#17171F')*(1+w*2.4)[...,None];m=tx('ZAEE','michroma',440,890,1160,1040,.06);b=np.maximum(m,np.maximum(rect(440,1100,1160,1108),tx('ANKARA','michroma',640,1130,960,1165,.3)));C=mix(C,np.clip(hx('#F2EADB')*(1+w*2.6)[...,None],0,1),np.round(remap(b,np.floor(X/2)*2,np.floor(Y/4)*4)*3)/3)
    l,_=light(gf(noise(400,8,2),10)*10+aa(sdf(r)*.3)*4);im=lay(im,np.clip(C*(.40+.85*l)[...,None],0,1),r,.9,12)
    for x,y,a in((366,796,45),(1234,796,-45),(366,1194,-45),(1234,1194,45)):
        for k in(-7,0,7):c,sn=np.cos(np.radians(a)),np.sin(np.radians(a));t=ln([(x-24*c-k*sn,y-24*sn+k*c),(x+24*c-k*sn,y+24*sn+k*c)],6);im=lay(im,'#F4C542',t,.6,3)
    return im
@L(15,'ZAEENOVA','Tohum boncuk ve tek kat iplik','Lacivert kadife','Gökyüzüne bakan herkes noktaları kendine göre birleştirir. Burada takımyıldızın adı belli, harfler yıldızların arasındaki iplikte saklı.','Gece ceketi, ipek fular')
def f15():
    im=ground('velvet','#141B3D',15);r=rng(15);G={'Z':([(0,0),(1,.06),(.52,.5),(.02,1),(1.02,.95)],[(0,1),(1,2),(2,3),(3,4)]),'A':([(.02,1),(.27,.52),(.5,0),(.74,.5),(1,1.02)],[(0,1),(1,2),(2,3),(3,4),(1,3)]),'E':([(.95,.03),(.05,0),(0,.5),(.72,.47),(.04,1),(1,.96)],[(0,1),(1,2),(2,3),(2,4),(4,5)])}
    S=[];ls=np.zeros((M,N))
    for i,(ch,(x,y,w,h)) in enumerate(zip('ZAEE',((190,330,470,560),(900,470,500,560),(230,1110,440,560),(930,1210,440,540)))):
        P,E=G[ch];P=[(x+a*w+r.normal(0,14),y+b*h+r.normal(0,14)) for a,b in P]
        for a,b in E:ls=np.maximum(ls,ln([P[a],P[b]],3))
        S+=[(p,r.uniform(13,22)) for p in P]
    im=lay(im,np.clip(hx('#C9D4F2')*(.8+.2*np.sin((X+Y)*1.1))[...,None],0,1),ls,.6,3)
    S+=[((r.uniform(60,1540),r.uniform(60,1940)),r.uniform(2.5,6)) for _ in range(330)]
    for (x,y),R in S:
        R=int(R);x0,y0=int(x)-2*R-6,int(y)-2*R-6;w=4*R+12
        if x0<0 or y0<0 or x0+w>=N or y0+w>=M:continue
        sl=np.s_[y0:y0+w,x0:x0+w];q=np.hypot(X[sl]-x,Y[sl]-y)/R;z=np.sqrt(np.clip(1-q**2,0,1));lx=((-(X[sl]-x)-(Y[sl]-y))/R*.5+z*.75);c=hx('#F6E3B4' if R>9 else '#DDE6FF')*np.clip(.25+.85*lx,0,1)[...,None]+(np.clip(lx,0,1)**26*.9)[...,None];a=aa((1-q)*R);im[sl]*=(1-.6*np.exp(-(np.hypot(X[sl]-x-R*.35,Y[sl]-y-R*.5)/R/1.1)**4))[...,None];im[sl]=im[sl]*(1-a[...,None])+np.clip(c,0,1)*a[...,None]
    return im
@L(16,'ZAEERESORT','Havlu üstüne kabarık jakar','Pamuk havlu','Havuz kenarında katlanmış bir havlu düşünün. Yazı boyanmadı, ilmeğin yüksekliği değiştiği için ışıkta beliriyor.','Plaj havlusu, terry gömlek')
def f16():
    y0,y1=560,1440;S=((X//160)%2==0);C=np.where(S[...,None],hx('#F6EBDD'),hx('#E98A6B'));m=np.maximum(tx('Zaee','lobster',250,640,1350,1130,None),tx('RESORT','limelight',470,1200,1130,1330,.2));r=rng(16);q=r.uniform((0,0),(N,M),(62000,2));D,I=cKDTree(q).query(np.c_[X.ravel(),Y.ravel()],1,workers=2);h=np.exp(-(D.reshape(M,N)/4.4)**2);b=rect(-50,y0,1700,y1);hh=(1-b)+m;C=np.where(((b>.5)&(m<.5))[...,None],hx('#1F6F78'),C);C=np.where((m>.5)[...,None],hx('#F6EBDD'),C);flat=np.sin(X*2*np.pi/6)*np.sin(Y*2*np.pi/6)*.6;H=np.where(hh>.5,gf(h,.8)*6.5,flat)+gf(np.clip(hh,0,1),3)*13;return shade(C*r.normal(1,.05,62000)[I].reshape(M,N,1),H,1,.36,.84)
@L(17,'ZAEEHIDE','Sıcak baskı deri','Bitkisel tabaklanmış deri, denim zemin','Deriye mürekkep değmedi. Harf yalnızca ısı ve basınçla çöktü, kenarı bu yüzden biraz daha koyu.','Jean arka etiketi, kemer')
def f17():
    im=ground('denim','#1F2E4A',17);p=rect(230,560,1370,1440,34);t=ground('leather','#B57438',2)*.25+hx('#B57438')*.75*(1+.05*noise(90,3,3))[...,None];g=tx('ZAEE','diplomatasc',330,760,1270,1080,0,False);o=band(rect(290,620,1310,1380,20),0,7);s=tx('ZAEE','rye',700,1150,900,1200)*0;b=np.maximum.reduce([g,o,tx('DENIM ATELIER','rye',470,1170,1130,1250,.08)]);d=sdf(b);h=-np.clip(d/7,0,1)*8;l,_=light(gf(h,1.6)+sdfp(p));t=np.clip(t*((.36+.86*l)*(1-.42*gf(b,2)))[...,None],0,1);im=lay(im,t,p,.95,14);return run_(im,p,22,'#F0C872',26,12,7)
def sdfp(p):d=sdf(p);return np.sqrt(np.clip(d/12,0,1))*9
@L(18,'ZAEECORD','Fitil yönü değişimi','Hardal kadife','Ne nakış ne baskı var. Harfler aynı kadifeden ters yönde kesildi, onları ayıran tek şey fitilin yönü ve ışığı tutuşu.','Kadife overshirt, şapka')
def f18():
    m=tx('ZAEE','gasoekone',130,300,1470,1700,0,False) if 0 else np.maximum(tx('ZA','gasoekone',150,330,1450,980,.02,False),tx('EE','gasoekone',150,1030,1450,1680,.02,False));p=26.;a=((X+2*noise(300,1,2))/p)%1;b=((Y+2*noise(300,2,2))/p)%1;d=sdf(m);H=np.where(d>0,np.sin(np.pi*b),np.sin(np.pi*a))**.55*10-7*np.exp(-(d/6)**2);H=H+np.clip(d/8,0,1)*5;l,_=light(gf(H,.9));fz=1+.09*noise(4,3,2);C=np.where((d>0)[...,None],hx('#D9992E'),hx('#C98A26'));im=np.clip(C*((.20+.95*l)*fz*(1-.45*np.exp(-(d/5)**2)))[...,None],0,1);return run_(im,m,15,'#7A4A12',18,9,4)
@L(19,'ZAEEMOON','Hatıra ceketi nakışı','Gece mavisi dimi','Dalga sırtları tek tek saten sarıldı, üç mavi sırayla döndü. Ay harflerin arkasından doğuyor, onu aydınlatan aslında dikişin yönü.','Sukajan kesim ceket sırtı')
def f19():
    im=ground('twill','#1B2A5C',19);t,a=satin3(disk(800,640,400),'#F3D58B',20,4.6,60,10,1,.4);im=lay(im,t,a,.7,8)
    cl=np.zeros((M,N),'u1')
    for x,y,w in((420,700,300),(610,760,260),(1120,560,300),(1010,610,220)):poly(cl,petal(x-w/2,y,w,0,20))
    t,a=satin3(cl/255.,'#E8EDF7',0,4,seed=2);im=lay(im,t,a,.6,5)
    m=tx('ZAEE','newrocker',230,700,1370,1130,.0,False);im=lay(im,'#0C1433',grow(m,10),.5,5);t,a=satin3(m,'#D8343F',8,4.6,seed=3);im=lay(im,t,a,.7,6)
    cols=['#1F5C8C','#3E8FB8','#8CC7DB']
    for j in range(7):
        y=1240+j*125;W=np.zeros((M,N),'u1');F=np.zeros((M,N),'u1')
        for i in range(-1,6):
            x=i*330+(j%2)*165;R=190
            for q in range(4):cv2.ellipse(W,(x+80,y+70),(R-q*42,R-q*42),0,185,355,255,21,cv2.LINE_AA)
        w=W/255.;C=hx(cols[(j)%3]);bm=np.zeros((M,N),'u1')
        for i in range(-1,6):cv2.circle(bm,(i*330+(j%2)*165+80,y+70),205,255,-1,cv2.LINE_AA)
        bm=bm/255.*(Y<y+80);im=lay(im,'#10305A',bm,.6,7);t,a=satin2(w*(Y<y+78),cols[j%3],4.2,12,8,j);im=lay(im,t,a,.5,4)
    return im
@L(20,'ZAEERAW','Lazerle yakılmış, sökülmüş denim','Koyu indigo denim','Denim güzelliğini eksilterek kazanır. Harfler eklenmedi, indigo o bölgelerden alındı ve atkı ipliği açığa çıktı.','Baggy jean arka cep, denim ceket')
def f20():
    im=ground('denim','#1D2B47',20);m=arch(each('ZAEE','leaguegothic',50,330,1000),150,1450,lambda u:430+0*u,lambda u:1560+0*u) if 0 else tx('ZAEE','leaguegothic',150,420,1450,1580,.02,False);d=sdf(m)+noise(7,1,2)*3;a=aa(d,3);r=rng(2);y=Y/6.2+.10*noise(60,2,2);j=np.floor(y);v=y-j;t=np.sin(np.pi*v)**.5*r.normal(1,.09,900)[j.astype(int)%900]*(.92+.08*np.sin(X/2.4+j*2));blue=(noise(30,5,3)*.5+rng(3).normal(0,.5,(1,N))>1.0);C=np.where(blue[...,None],hx('#5E779C'),hx('#E9E6DC'));im=lay(im,np.clip(C*(.45+.62*t)[...,None],0,1),a*.96,.0);im=im*(1-.45*np.exp(-(d/7)**2))[...,None]
    e=band(m,-26,-4)*(noise(5,7,2)>.3);im=mix(im,'#8EA3C4',e*.6)
    n=ln([(0,0)],1);return im
if __name__=='__main__':go(D)
