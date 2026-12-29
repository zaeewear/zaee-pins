from m import *
from b3 import multi,U
from b1 import mk
def paperlay(im,a,c,sh=.7,z=9):return lay(im,c,a,sh,z)
@L(71,'ZAEELEOPAR','Flok baskı','Bal rengi polar','Leopar deseninin benekleri rastgele görünür, bizimkiler değil. Harflerin içinde sıklaşıp büyüyor, dışında seyrelip kayboluyor.','Fular, overshirt')
def f71():
    im=ground('fleece','#D9A768',71);g=np.maximum(tx('ZA','dela-gothic-one',150,340,1450,980,.0,False),tx('EE','dela-gothic-one',150,1030,1450,1670,.0,False));r=rng(71);q=[];
    d=sdf(g)
    for _ in range(16000):
        x,y=r.uniform(0,N-1),r.uniform(0,M-1);i=d[int(y),int(x)];R=40 if i>8 else 50
        if -26<i<14:continue
        if all((x-a)**2+(y-b)**2>((R+c)/1.0)**2*.72 for a,b,c in q):q.append((x,y,R))
    A=np.zeros((M,N),'u1');B=np.zeros((M,N),'u1')
    for x,y,R in q:
        i=d[int(y),int(x)]>0;k=.76 if i else .15;n=24;a=np.linspace(0,6.283,n,endpoint=False);rr=R*k*(1+gf(r.normal(0,1,n),1.6,mode='wrap')*.26);P=np.c_[x+rr*np.cos(a),y+rr*np.sin(a)*1.12];poly(A,P)
        if i:
            P2=np.c_[x+rr*.55*np.cos(a+.3),y+rr*.55*np.sin(a+.3)];poly(B,P2)
            for _ in range(2):b=r.uniform(0,6.283);poly(B,[(x,y),(x+R*1.2*np.cos(b),y+R*1.2*np.sin(b)),(x+R*1.2*np.cos(b+.34),y+R*1.2*np.sin(b+.34))])
    a=A/255.;b=B/255.*a;im=mix(im,ground('fleece','#9A5526',3),b*.95);a=a*(1-b);d2=sdf(a);l,_=light(np.sqrt(np.clip(d2/7,0,1))*5);return lay(im,np.clip(hx('#23150E')*(.55+.75*l)[...,None]*(1+.10*noise(3,2,2))[...,None],0,1),aa(d2),.35,4)
@L(72,'ZAEEEKOSE','Dokuma ekose','Yün flanel','Ekosenin kuralı iki yönde aynı şerit sırasıdır. Harflerin olduğu yerde çözgü ile atkı yer değiştirdi, renk değil sıra değişti.','Oduncu gömleği, atkı')
def f72():
    g=np.maximum(tx('ZA','rubikmonoone',170,360,1430,970,.0,False),tx('EE','rubikmonoone',170,1030,1430,1640,.0,False))>.5;S=[(0,'#7E1F28',150),(1,'#1E2B45',44),(2,'#E9D9B4',12),(3,'#1E2B45',44),(4,'#2F5A46',110),(5,'#D79A2B',10),(6,'#2F5A46',30)];per=sum(s[2] for s in S);P=np.concatenate([np.tile(hx(c),(w,1)) for _,c,w in S]);a=P[(X.astype(int)+60)%per];b=P[(Y.astype(int)+20)%per];t=((X.astype(int)+Y.astype(int))//4)%2==0;t2=((X.astype(int)-Y.astype(int))//4)%2==0;w=np.where(g,.18+.0*t2,.5);k=np.where(g,((X-Y)/10%1)<.20,((X+Y)/10%1)<.5);C=np.where(k[...,None],a,b);inv=P[(X.astype(int)+60+per//2)%per]*.35+hx('#F1E3C2')*.65;C=np.where(g[...,None],np.where((((X-Y)/10%1)<.5)[...,None],hx('#F1E3C2'),C*.55+hx('#F1E3C2')*.45),C);tw=np.where(g,np.sin(np.pi*((X-Y)/10%1)),np.sin(np.pi*((X+Y)/10%1)));return np.clip(C*(.76+.28*tw**.6+.05*noise(3,2,2)+.04*noise(9,3,2))[...,None],0,1)
@L(73,'Z MOZAİK','Kesintisiz desen, iki renk','Kiremit ve pudra dokuma','Z harfi kendi negatifiyle hiç boşluk bırakmadan birleşebiliyor. Bir parça marka ismi, bin parça kumaş deseni.','Astar, ipek gömlek, ambalaj')
def f73():
    im=ground('twill','#EBC9B8',73);u=44;i=np.floor(X/u).astype(int);j=np.floor(Y/u).astype(int);K=np.zeros((M,N));Zp=[(0,0),(1,0),(1,1),(1,2),(2,2)] if 0 else [(0,0),(1,0),(2,0),(2,1),(1,1),(0,1)]
    x,y=X-Y*0,Y;row=np.floor(y/(u*4)).astype(int);v=y/u-row*4;c=x/u+row*2;cell=np.floor(c/8);w=c-cell*8
    inZ=((v<1)&(w<5))|((v>=3)&(w<5))|((v>=1)&(v<3)&(w>=(3-v)*1.5+.0)&(w<(3-v)*1.5+2));m=inZ*1.;m=gf(m,.7);im=ink(im,wear(m,1,.1),'#A63A26');s=((row//1)%4==1)&(cell%3==1)&inZ;return ink(im,gf(s*1.,.7),'#1F2F4A')
@L(74,'ZAEEKAMUFLAJ','Dört renk rotasyon baskı','Ripstop pamuk','Askeri desen saklanmak için, bizimki bulunmak için. Zemindeki yeşil lekelerin her biri de Z, A ve E harfi, turuncu olanlar adımızı söylüyor.','Kargo pantolon, anorak')
def f74():
    im=ground('twill','#A7A27E',74);r=rng(12);T_={c:glyph(c,'bowlbyone') for c in 'ZAEE'}
    for c,n,sz,k in(('#6E7350',17,560,1),('#3D4A36',17,440,2),('#1F2621',13,330,4),('#D7743A',9,560,3)):
        m=np.zeros((M,N));P=[]
        for _ in range(4000):
            p=(r.uniform(0,N),r.uniform(0,M))
            if all(np.hypot(p[0]-a[0],p[1]-a[1])>sz*.86 for a in P):P.append(p)
            if len(P)>=n:break
        if k==3:P=[(440,560),(1150,620),(420,1380),(1130,1440)]
        for i,(x,y) in enumerate(P):
            g=T_['ZAEE'[i%4]];h,w=g.shape;f=sz/h;t=np.radians(r.uniform(-28,28)*(.45 if k==3 else 1));u=((X-x)*np.cos(t)+(Y-y)*np.sin(t))/f+w/2;v=(-(X-x)*np.sin(t)+(Y-y)*np.cos(t))/f+h/2;m=np.maximum(m,remap(g.astype('f4'),u,v))
        d=sdf(gf(m,6)>.5)+noise(70,k,2)*(5 if k==3 else 7);im=im*(1-aa(gf(d,2))[...,None])+ground('twill',c,74)*aa(gf(d,2))[...,None]
    return im
@L(75,'ZAEEMENDİL','Bandana kompozisyonu, tek renk','Safran sarısı pamuk','Bandana cepten sarkan ilk aksesuarımızdı. Şal desenini bıraktık; bordür noktalardan, köşeler lalelerden, ortası dönen dört Z\'den oluştu.','Bandana, astar')
def f75():
    im=ground('canvas','#E3A427',75);im=ground('jersey','#E3A427',75);W_=np.zeros((M,N));cx,cy=800,1000;x,y=X-cx,Y-cy;ax,ay=np.abs(x),np.abs(y);a=np.arctan2(y,x);q=np.hypot(x,y);f=np.zeros((M,N),'u1')
    for R,n,r_,w,o in((470,24,120,20,0),(330,16,110,24,.2),(560,48,54,9,0)):
        for i in range(n):t=6.283*i/n+o;poly(f,petal(cx+(R-r_/2)*np.cos(t),cy+(R-r_/2)*np.sin(t),r_,t,w))
    m=f/255.;h=np.zeros((M,N),'u1')
    for R,n,r_,w,o in((470,24,84,9,0),(330,16,74,11,.2)):
        for i in range(n):t=6.283*i/n+o;poly(h,petal(cx+(R-r_/2)*np.cos(t),cy+(R-r_/2)*np.sin(t),r_,t,w))
    m=m*(1-h/255.);dt=np.zeros((M,N),'u1')
    for R,n,s in((398,48,7),(520,72,5),(600,96,6),(250,40,7)):
        for i in range(n):t=6.283*i/n;cv2.circle(dt,(int((cx+R*np.cos(t))*8),int((cy+R*np.sin(t))*8)),s*8,255,-1,cv2.LINE_AA,3)
    z=np.zeros((M,N))
    for k in range(4):z=np.maximum(z,rotm(tx('Z','bowlbyone',812,858,942,988,0,False),90*k,cx,cy))
    m=np.maximum.reduce([m,dt/255.,z]);B=lambda e,w:band(rect(70+e,70+e,1530-e,1930-e),0,w);m=np.maximum.reduce([m,B(0,20),B(34,5),B(150,5),B(164,12)]);dd=np.zeros((M,N),'u1')
    for i in range(18):
        for yy in(162,1838):cv2.circle(dd,(int(162+i*(1276/17)),yy),15,255,-1,cv2.LINE_AA);cv2.circle(dd,(int(162+i*(1276/17)),yy),6,0,-1,cv2.LINE_AA)
    for i in range(1,23):
        for xx in(162,1438):cv2.circle(dd,(xx,int(162+i*(1676/23))),15,255,-1,cv2.LINE_AA);cv2.circle(dd,(xx,int(162+i*(1676/23))),6,0,-1,cv2.LINE_AA)
    L_=np.zeros((M,N),'u1')
    for sx in(1,-1):
        for sy in(1,-1):
            x0,y0=cx+sx*500,cy+sy*700;t0=np.arctan2(-sy*1.,-sx*1.)
            for da,l,w in((0,190,34),(.42,170,24),(-.42,170,24)):poly(L_,petal(x0-0,y0-0,l,t0+da,w))
            for da in(1.2,-1.2,2.1,-2.1):poly(L_,petal(x0,y0,120,t0+da,15))
    m=np.maximum.reduce([m,dd/255.,L_/255.*aa(q-618)]);return ink(im,wear(m,3,.14),'#7A1420')
@L(76,'ZAEETRİBÜN','Jakar örgü atkı','Akrilik yün örgü','Atkı başın üstünde iki elle tutulduğunda okunmalı. Bu yüzden harfler atkının bütün enini kaplıyor, ince detay yok.','Atkı')
def f76():
    im=ground('felt','#D8D3C6',76);w,h=46,150;I=np.zeros((h,w),int);g=np.rot90(gtx('ZAEE','bowlbyone',104,34,.5),1);I[:]=1
    for y in range(h):
        if (y//6)%2==0:I[y]=2
    I[18:132]=1;I[23:127,6:40][g]=3;I[14:18]=3;I[132:136]=3
    cw,ch=17.4,10.6;c,a=stitchgrid(I,['#000000','#15543F','#F08BA0','#F7EBD2'],'knit',cw,ch,3);x0,x1=(N-w*cw)/2,(N+w*cw)/2;y0,y1=(M-h*ch)/2,(M+h*ch)/2;im=lay(im,c,a,.85,13);r=rng(6);fr=np.zeros((M,N),'u1');tn=np.zeros((M,N),'u1')
    for y,s in((y0,-1),(y1,1)):
        for k in range(23):
            bx=x0+18+k*(x1-x0-36)/22
            for _ in range(11):P=bez([(bx+r.normal(0,5),y-s*4),(bx+r.normal(0,7),y+s*60),(bx+r.normal(0,14),y+s*r.uniform(105,150))],16);cv2.polylines(fr,[np.round(P*16).astype(np.int32)],False,255,4,cv2.LINE_AA,4);cv2.polylines(tn,[np.round(P*16).astype(np.int32)],False,int(r.uniform(90,255)),4,cv2.LINE_AA,4)
    f=fr/255.;im=lay(im,np.clip(hx('#F7EBD2')*(.35+.70*tn[...,None]/255.),0,1),f*(1-a),.7,6);return im
@L(77,'ZAEEGAR','Yaprak dönen pano','Mat siyah plaka','Garda beklerken panonun çıkardığı ses unutulmaz. Kelime tam yerine otururken yakalandı, üçüncü harf hâlâ dönüyor.','Poster, tişört sırtı')
def f77():
    im=np.ones((M,N,3),'f4')*hx('#1B1B1D')*(1+.05*noise(3,1,2)+.04*noise(400,2,2))[...,None];rows=['KALKIS','ANKARA','ZAEE  ','PERON6','20:06 ',' ZAMAN']
    rows=['ANKARA','ZAEE 6','PERON 6','GECE   '];rows=['ANKARA','PERON6',' ZAEE ','GECE 06','SOKAK ','MESAI '];rows=['GECE  ','ANKARA',' ZAEE ','PERON ','SOKAK ','   06 ']
    cw,ch=226,286;ox,oy=(N-6*cw)/2,(M-6*ch)/2
    for j,r in enumerate(rows):
        for i,c in enumerate(r):
            x0,y0=ox+i*cw+9,oy+j*ch+11;x1,y1=x0+cw-18,y0+ch-22;p=rect(x0,y0,x1,y1,12);im=lay(im,'#0B0B0C',grow(p,4),0);v=(Y-y0)/(y1-y0);t=np.where(v<.5,.92+.32*v,1.02-.30*(v-.5));im=mix(im,np.clip(hx('#2B2B2E')*t[...,None]*(1+.03*noise(3,5,1))[...,None],0,1),p);hi=j==2
            if c!=' ':
                m=tx(c,'leaguegothic',x0+34,y0+24,x1-34,y1-24,0,False)
                if hi and i==3:
                    up=m*(v<.5);lo=tx('B','leaguegothic',x0+34,y0+24,x1-34,y1-24,0,False)*(v>=.5);m=np.maximum(up,0);sq=(v-.5)/.62;f=remap(tx('E','leaguegothic',x0+34,y0+24,x1-34,y1-24,0,False),X,y0+(y1-y0)*(.5+(v-.5)/.66))*(v>=.5)*(v<.5+.5*.66);fl=p*(v>=.5)*(v<.83);im=lay(im,np.clip(hx('#3A3A3E')*(1.1-.5*(v-.5))[...,None],0,1),fl,.9,8);m=np.maximum(m,f)
                im=mix(im,'#F6B52E' if hi else '#E9E6DC',wear(m,i+j*6,.06)*.96)
            im=im*(1-.85*aa(2.6-np.abs(Y-(y0+y1)/2))*p)[...,None]
            for xx in(x0,x1):im=mix(im,'#0B0B0C',rect(xx-7,(y0+y1)/2-17,xx+7,(y0+y1)/2+17,3))
    return im
@L(78,'ZAEEYAĞMUR','Kesik çizgi illüstrasyon','Fırtına grisi penye','Yağmur her yere aynı yağar, harflerin üstüne gelince yön değiştirir. Şemsiye çizmek yerine damlayı saptırdık.','Yağmurluk, tişört')
def f78():
    im=ground('jersey','#56646F',78);g=np.maximum(tx('ZA','bowlbyone',190,380,1410,960,.02,False),tx('EE','bowlbyone',190,1040,1410,1620,.02,False));r=rng(78);A=np.zeros((M,N),'u1');B=np.zeros((M,N),'u1')
    for x in np.arange(-500,2100,17.):
        y=r.uniform(-200,0)
        while y<M+80:
            l=r.uniform(38,110);px=x+(y)*.26;py=y
            if 0<=px<N and 0<=py<M:
                if g[int(py),int(px)]<.5:cv2.line(A,(int(px*8),int(py*8)),(int((px+l*.26)*8),int((py+l)*8)),255,2,cv2.LINE_AA,3)
            y+=l+r.uniform(14,40)
    for x in np.arange(-900,2500,12.):
        y=r.uniform(-200,0)
        while y<M+80:
            l=r.uniform(20,60);px=x-(y-1000)*.55;py=y
            if 0<=px<N and 0<=py<M and g[int(py),int(px)]>.5:cv2.line(B,(int(px*8),int(py*8)),(int((px-l*.55)*8),int((py+l)*8)),255,6,cv2.LINE_AA,3)
            y+=l+r.uniform(8,18)
    im=ink(im,A/255.*(1-g)*aa(-sdf(g)-8),'#B9C7CF',.8);return ink(im,B/255.*g,'#F7E36B')
@L(79,'ZAEEMETRO','Hat haritası','Beyaz mat kâğıt','Metro haritası şehri değil, nasıl gezdiğini çizer. Dört hat dört harf; aktarma durakları harflerin değdiği yerlerde.','Poster, tişört sırtı')
def f79():
    im=ground('paper','#F6F4EC',79);w=40;S=[]
    H=[('#D8322B',[(170,450),(700,450),(700,520),(220,900),(220,960),(760,960)]),('#1E5FA8',[(850,960),(850,620),(960,450),(1250,450),(1390,620),(1390,960)]),('#1E5FA8',[(850,760),(1390,760)]),('#1F8A5B',[(740,1130),(260,1130),(180,1210),(180,1560),(260,1640),(740,1640)]),('#1F8A5B',[(180,1385),(640,1385)]),('#F0A21F',[(1430,1130),(960,1130),(880,1210),(880,1560),(960,1640),(1430,1640)]),('#F0A21F',[(880,1385),(1330,1385)])]
    for a,b,c in(((760,960),(850,960),'#9AA3A8'),((1390,960),(1430,1130),'#9AA3A8'),((740,1640),(880,1600),'#9AA3A8'),((220,960),(260,1130),'#9AA3A8')):im=mix(im,c,ln([a,b],14))
    for c,P in H:
        q=[np.array(P[0],float)]
        for i in range(1,len(P)-1):
            p0,p,p1=[np.array(v,float) for v in P[i-1:i+2]];a=(p0-p)/np.linalg.norm(p0-p);b=(p1-p)/np.linalg.norm(p1-p);r=min(46,np.linalg.norm(p0-p)/2,np.linalg.norm(p1-p)/2);q+=list(bez([p+a*r,p,p+b*r],14))
        q.append(np.array(P[-1],float));m=np.zeros((M,N),'u1');cv2.polylines(m,[np.round(np.array(q)*16).astype(np.int32)],False,255,w,cv2.LINE_AA,4);im=mix(im,c,m/255.)
    st=[(170,450,'Ulus',0),(430,450,'Sıhhiye',0),(460,718,'',0),(490,960,'Tandoğan',1),(1105,450,'Kızılay',0),(1120,760,'Kolej',1),(500,1130,'Bahçeli',0),(180,1385,'',0),(640,1385,'Emek',0),(500,1640,'Dikmen',1),(1200,1130,'Ayrancı',0),(1330,1385,'Tunalı',0),(1430,1640,'Çankaya',1)]
    for x,y,s,b in st:
        im=mix(im,'#1C1E22',disk(x,y,17));im=mix(im,'#FFFFFF',disk(x,y,11))
        if s:im=mix(im,'#1C1E22',place(glyph(s,'syne',200),x-90,(y+32 if b else y-66),x+90,(y+66 if b else y-32),True))
    for x,y in((220,960),(760,960),(850,960),(1390,960),(1430,1130),(260,1130),(740,1640),(880,1590)):im=mix(im,'#1C1E22',disk(x,y,31));im=mix(im,'#FFFFFF',disk(x,y,22))
    return im
@L(80,'ZAEEKALIP','Dikiş kalıbı çizimi','Kalıp kâğıdı','Her ürün önce kâğıt olur. Dikiş payı, çıt işareti, düz boy iplik oku; hepsi gerçek kalıp dili, yalnız parça bir kol değil Z.','Etiket arkası, paket kâğıdı')
def f80():
    im=ground('paper','#D9BE94',80);im=mix(im,'#B5946A',((X%80<1.6)|(Y%80<1.6))*.5);K='#26211C';R='#C23A2C';z=pg([(330,470),(1270,470),(1270,790),(760,1290),(1270,1290),(1270,1590),(330,1590),(330,1270),(840,770),(330,770)]);im=lay(im,ground('paper','#EBD9B6',3),z,.45,9);im=mix(im,K,band(z,-5,0));d,s=arc(z,44.);im=mix(im,K,aa(2-np.abs(d-30))*(s%44<28))
    for x,y,a in((800,470,90),(1270,640,0),(330,1430,0),(800,1590,90),(560,1040,-45),(1010,1040,-45)):im=mix(im,K,ln([(x-16*np.cos(np.radians(a)),y-16*np.sin(np.radians(a))),(x+16*np.cos(np.radians(a)),y+16*np.sin(np.radians(a)))],7))
    im=mix(im,R,ln([(1010,560),(590,1500)],0+5)*0);im=mix(im,R,ln([(480,1370),(480,1500)],5)*0);im=mix(im,R,np.maximum.reduce([ln([(420,620),(1160,620)],5),pg([(400,620),(436,606),(436,634)]),pg([(1180,620),(1144,606),(1144,634)])]));im=mix(im,R,tx('DÜZ BOY İPLİĞİ','leaguegothic',610,570,970,602,.12));im=mix(im,K,tx('ZAEE','bowlbyone',420,1370,760,1480,.0));im=mix(im,K,tx('ÖN PARÇA  2 KAT KES','leaguegothic',420,1505,880,1540,.05));im=mix(im,K,tx('1','bowlbyone',1060,1360,1180,1510))
    for x,y in((160,250),(1440,250),(160,1750),(1440,1750)):im=mix(im,K,np.maximum.reduce([ln([(x-34,y),(x+34,y)],3),ln([(x,y-34),(x,y+34)],3),band(disk(x,y,20),0,3)]))
    im=im*(1-.16*np.exp(-((X-560)/6)**2)-.12*np.exp(-((Y-1130)/7)**2))[...,None];return im
@L(81,'ZAEEBULMACA','Çengel bulmaca dizgisi','Gazete kâğıdı','Pazar gazetesinin arka sayfası. Dokuz kelime kumaştan, sokaktan ve Ankara\'dan geliyor, yalnızca biri renkli.','Tişört sırtı, gazete ambalaj')
def f81():
    im=ground('paper','#E4DDCB',81)*(1+.03*noise(2.4,3,1))[...,None];W=[('ZAEE',4,5,0),('KAZAK',4,2,1),('ANKARA',5,3,1) ,('EPRİK',7,5,1),]
    G={}
    def put(w,x,y,v):
        for i,c in enumerate(w):
            p=(x,y+i) if v else (x+i,y)
            if p in G and G[p]!=c:raise ValueError(w+str(p)+G[p]+c)
            G[p]=c
    put('ZAEE',4,6,0);put('KAZAK',4,4,1);put('ANKARA',5,3+0,1) if 0 else put('KAPAK',5,5,1);put('DENİM',6,5,1);put('BEDEN',7,5,1) if 0 else put('ETEK',7,6,1);put('KEÇE',4,8,0) if 0 else None;put('SOKAK',0,4,0) if 0 else put('SOKAK',0,4,0)
    G={};put('ZAEE',4,6,0);put('KAZAK',4,4,1);put('KUMAŞ',4,8,0);put('DOKUMA',7,3,1) if 0 else None;put('SOKAK',0,4,0);put('OYA',1,4,1);put('NAKIŞ',8,4,1);put('DENİM',6,11,0) if 0 else put('ŞAPKA',8,8,1);put('PAMUK',4,10,0) if 0 else put('PENYE',8,10,0) if 0 else None;put('TERZİ',5,4,0) if 0 else None;put('ANKARA',3,12,0);put('İPLİK',1,9,0) if 0 else None;put('KOT',4,8,1);put('KANVAS',5,12,1) if 0 else None
    xs=[p[0] for p in G];ys=[p[1] for p in G];x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys);n=x1-x0+1;h=y1-y0+1;s=min(1300//n,1500//h);ox,oy=(N-n*s)/2,(M-h*s)/2;K='#1E1B18';k=0
    for (x,y),c in sorted(G.items(),key=lambda t:(t[0][1],t[0][0])):
        px,py=ox+(x-x0)*s,oy+(y-y0)*s;hi=y==6 and 4<=x<=7;im=mix(im,K,rect(px-4,py-4,px+s+4,py+s+4));im=mix(im,'#D83A2B' if hi else '#F4EEDF',rect(px+3,py+3,px+s-3,py+s-3));im=mix(im,'#F4EEDF' if hi else K,wear(tx(c,'alfaslabone',px+s*.24,py+s*.24,px+s*.78,py+s*.84),x*7+y,.25,3))
        if ((x-1,y) not in G and (x+1,y) in G) or ((x,y-1) not in G and (x,y+1) in G):k+=1;im=mix(im,'#F4EEDF' if hi else K,tx(str(k),'saira',px+10,py+9,px+42,py+36))
    return im
@L(82,'ZAEEFİŞ','Termal yazıcı dizgisi','Termal rulo kâğıt, lacivert keçe','Fişi atmadan önce bir kere okuruz. Bu fişte ürün yerine bir günün parçaları yazıyor, toplam kısmında yalnızca adımız var.','Tişört arka baskı, hediye kartı')
def f82():
    im=ground('felt','#1F2C4F',82);r=rng(2);t=np.arange(0,N+1,26);p=rect(470,150,1130,1840)*aa(Y-(166+np.abs((X/26)%1-.5)*26))*aa((1826-np.abs((X/26)%1-.5)*26)-Y);p=remap(p,X+6*np.sin(Y/260),Y);l=1+.05*np.sin(Y/170+1)+.035*np.sin(X/200);im=lay(im,ground('paper','#F6F3EA',4)*l[...,None],p,.95,16);K='#2B2A33';F='vt323';m=tx('ZAEE','bowlbyone',620,250,980,380,.02)
    def T_(s,y,h=38,x0=530,x1=1070,al='l'):
        g=glyph(s,F,64);w=h*g.shape[1]/g.shape[0]
        if w>x1-x0:h=h*(x1-x0)/w;w=x1-x0
        x=x0 if al=='l' else x1-w if al=='r' else (x0+x1-w)/2;return place(g,x,y,x+w,y+h)
    L_=[m,T_('ANKARA',410,26,al='c')];y=480;ds=lambda y:(np.abs(Y-y)<2)*((X%16)<9)*rect(530,0,1070,2000)
    L_+=[ds(y)];y+=34
    for a,b in(('SABAH CAYI','1'),('OTOBUSTE YER','1'),('YENI SARKI','3'),('KISA YOL','2'),('ESKI DOST','1'),('GEC KALAN KEDI','1'),('GECE YURUYUSU','1'),('ISLIK','4')):L_+=[T_(a,y,27,x1=980),T_('x'+b,y,27,al='r')];y+=66
    L_+=[ds(y+4)];y+=44;L_+=[T_('TOPLAM',y,40),T_('ZAEE',y,40,al='r')];y+=100;L_+=[ds(y)];y+=40;L_+=[T_('NAKIT YA DA KARTLA',y,24,al='c'),T_('ALINAMAZ',y+44,24,al='c')];y+=120;x=560;b=np.zeros((M,N));r=rng(1)
    while x<1036:w=r.choice([4,4,7,11]);b=np.maximum(b,rect(x,y,x+w,y+130));x+=w+r.choice([4,7,11])
    a=np.clip(sum(L_)+b,0,1);a=a*(.86+.10*np.sin(Y/3.2)*0+.10*noise(140,3,2)).clip(.4,1);return mix(im,K,a*p)
@L(83,'ZAEETERRAZZO','Dökme mozaik','Cilalı terrazzo','Eski apartman girişlerinin zemini. Taş kırıkları her yerde aynı, yalnız harflerin içinde renklenip sıklaşıyor.','Mağaza zemini, düğme, poster')
def f83():
    r=rng(83);g=np.maximum(tx('ZA','bagelfatone',170,350,1430,970,.0,False),tx('EE','bagelfatone',170,1040,1430,1660,.0,False));d=sdf(g);im=np.ones((M,N,3),'f4')*np.where((d>0)[...,None],hx('#F3D9CF'),hx('#E9E6DE'));im*=(1+.02*noise(4,1,2)+.02*noise(60,2,2))[...,None];q=[]
    for it in range(30000):
        x,y=r.uniform(0,N-1),r.uniform(0,M-1);i=d[int(y),int(x)]>0;s=r.choice([9,15,26,40],p=[.45,.3,.17,.08])*(1.05 if i else .85)
        if abs(d[int(y),int(x)])<s*.95+3:continue
        if not i and r.random()>.18:continue
        if all((x-a)**2+(y-b)**2>((s+c)*.93)**2 for a,b,c in q[-9000:]):
            q.append((x,y,s));n=r.integers(4,7);a=np.sort(r.uniform(0,6.283,n)+0);a=np.linspace(0,6.283,n,endpoint=False)+r.normal(0,.28,n);rr=s*r.uniform(.72,1.05,n);P=np.c_[x+rr*np.cos(a),y+rr*np.sin(a)];x0,y0,x1,y1=int(max(x-s*1.3,0)),int(max(y-s*1.3,0)),int(min(x+s*1.3,N)),int(min(y+s*1.3,M));m=np.zeros((y1-y0,x1-x0),'u1');cv2.fillPoly(m,[np.round((P-[x0,y0])*16).astype(np.int32)],255,cv2.LINE_AA,4);m=(m/255.)[...,None];c=hx(['#C8412F','#1F5E5B','#E3A33A','#2B3A67','#8E3B52','#F6EFE2'][r.integers(6)] if i else ['#B9B4A8','#D8D2C4','#8E8B85','#C9BBA2'][r.integers(4)])*r.uniform(.9,1.08);im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-m)+c*m
        if len(q)>2600:break
    im=mix(im,'#B08A4A',aa(3.4-np.abs(d)));sp=np.exp(-((gf(noise(700,2,1),30)+(X-Y)/900)/.35)**2)*.10;return np.clip(im+sp[...,None],0,1)
@L(84,'ZAEEKAKMA','Ahşap kakma','Ceviz, akçaağaç, kiraz','Marangoz rengi boyayla değil damarla ayırır. Her parçanın damarı farklı yöne bakıyor, bu yüzden ışıkta sırayla parlıyorlar.','Kutu, askı, mağaza tabelası')
def f84():
    def wd(c,a,s,k=1.):
        t=np.radians(a);u=X*np.cos(t)+Y*np.sin(t);v=-X*np.sin(t)+Y*np.cos(t);w=v/9+2.2*noise(420,s,2)+u*.002;g=np.sin(w*1.7+np.sin(w*.37)*2.4);r=rng(s);p=gf(r.normal(0,1,(M,N)),(1,1));n=remap(gf(r.normal(0,1,(M,N)).astype('f4'),(.6,16)),np.abs((u+4*N)%(2*N-2)-(N-1)),np.abs((v+4*M)%(2*M-2)-(M-1)));n/=n.std();return np.clip(hx(c)*(1+.12*g*k+.07*n)[...,None],0,1)
    im=wd('#4B2E1E',90,1);R=[(130,190),(1470,190),(1470,1810),(130,1810)];b=pg(R);im=lay(im,wd('#6B4329',0,2),b,.4,3);cx,cy=800,1000;a=np.arctan2(Y-cy,X-cx);k=np.floor((a+np.pi)/(np.pi/12)).astype(int)%24;I=rect(170,230,1430,1770);S=np.zeros((M,N,3))
    A_=wd('#8A5A34',30,3);B_=wd('#A8743F',120,4);im=mix(im,np.where((k%2==0)[...,None],A_,B_),I);e=aa(1.2-np.abs(((a+np.pi)/(np.pi/12)+.5)%1-.5)*np.hypot(X-cx,Y-cy)*.26);im=im*(1-.5*e*I)[...,None]
    im=mix(im,wd('#3A2216',0,9),disk(cx,cy,600,430));im=mix(im,wd('#E2C08E',0,8),band(disk(cx,cy,600,430),10,20))
    for i,(c,co,an) in enumerate((('Z','#EBCB97',20),('A','#C77B47',75),('E','#F0DBB2',-30),('E','#B4532F',50))):
        m=tx(c,'chonburi',320+i*246,810,320+i*246+226,1190,0,False);im=im*(1-.6*band(m,-3,0))[...,None];im=mix(im,wd(co,an,20+i,1.1),m)
    l,_=light(gf(noise(900,5,1),40)*40,-42,55);return np.clip(im*(.55+.60*l)[...,None],0,1)
@L(85,'ZAEEKİRAZ','Emaye rozet','Pirinç çerçeve, lacivert keçe','Yaka rozeti, bir kıyafete eklenebilen en küçük cümledir. Her kirazın üstünde bir Z var, emaye bölmeleri ince pirinç tellerle ayrılıyor.','Rozet, fermuar ucu')
def f85():
    im=ground('felt','#25346B',85);a=stroke([(620,1130),(640,900),(760,680),(960,560)],24);b=stroke([(1000,1220),(990,980),(940,760),(960,560)],24);c1,c2=disk(610,1270,185),disk(1000,1360,185);lf=pg(petal(940,565,330,np.pi-.05,92));lf2=pg(petal(960,570,270,.25,74));zz=np.maximum(tx('Z','bowlbyone',535,1200,685,1340),tx('Z','bowlbyone',925,1290,1075,1430));P=[(a,'#2F7D4F'),(b,'#2F7D4F'),(c1,'#D42A3C'),(c2,'#D42A3C'),(lf,'#3FA268'),(lf2,'#3FA268')];al=np.zeros((M,N))
    for m,_ in P:al=np.maximum(al,m)
    d=sdf(al);base=aa(d+20);h=np.clip((d+20)/9,0,1);im=lay(im,'#000000',base,.95,16);C=np.ones((M,N,3))*hx('#D9A94E');cell=np.zeros((M,N))
    for m,c in P:
        e=aa(sdf(m)-11);C=C*(1-grow(m,0)[...,None])+hx('#D9A94E')*grow(m,0)[...,None];C=mix(C,c,e);cell=cell*(1-grow(m,0))+e
    vein=np.maximum(ln([(920,570),(660,580)],9),ln([(980,575),(1190,628)],9));z2=np.maximum(zz,vein*np.maximum(lf,lf2));cell=cell*(1-z2);C=mix(C,'#D9A94E',z2);H=np.sqrt(h)*9-gf(cell,3)*3.4;l,n=light(gf(H,1.4)+noise(500,3,1)*2);met=np.clip(.35+.9*l+.5*np.sin(X/150+Y/90)*.25,0,1.5);S=C*np.where(cell[...,None]>.5,(.62+.42*l)[...,None],met[...,None]);gl=np.zeros((M,N))
    for x,y in((545,1190),(935,1280)):gl=np.maximum(gl,gf(rotm(disk(x,y,48,20),35,x,y),5))
    S=S+gl[...,None]*.55*cell[...,None]+(np.clip(l-.86,0,1)*2.6*(1-cell))[...,None];return mix(im,np.clip(S,0,1),base)
@L(86,'ZAEEMÜHÜR','Mum mühür','Mavi mektup zarfı','Mühür, zarfın açılmadığının kanıtıydı. Kenarı her seferinde farklı taşar; bu yüzden iki aynı mühür yoktur.','Davet, hediye kutusu, etiket')
def f86():
    im=ground('paper','#A9BFD6',86)*(1+.02*np.sin((X+Y)*.8))[...,None];fl=pg([(-10,-10),(1610,-10),(800,1120)]);im=lay(im,ground('paper','#B6CADF',2),fl,.8,12);cx,cy=800,1080;a=np.arctan2(Y-cy,X-cx);q=np.hypot(X-cx,Y-cy);R=400+gf(noise(260,4,2),10)*17+16*np.sin(a*3+1);d=R-q;r0=300;h=np.sqrt(np.clip(1-(1-np.clip(d/62,0,1))**2,0,1))*44;rim=np.clip((r0+18-q)/16,0,1);h=h*(1-.62*rim)+gf(noise(70,6,2),7)*1.1;m=np.maximum.reduce([grow(tx('Z','greatvibes',655,945,945,1215),6),aa(5-np.abs(q-272)),circ('ZAEE  ANKARA  ZAEE  ANKARA  ','bowlbyonesc',cx,cy,226,42,-174,171)]);h=h+gf(np.clip(sdf(m)/6,-.2,1),1.4)*11*rim;im=lay(im,shade(hx('#A5182A')*np.ones((M,N,3)),gf(h,1.6),1,.30,.84,.34,22),aa(d),.95,14);return im
@L(87,'ZAEETERZİ','Terzi sabunu ve teyel','Çizgili kaşe','Terzi önce sabunla çizer, sonra düşünür, sonra bir daha çizer. Harfin üç denemesi üst üste duruyor, doğrusu teyelle işaretlendi.','Blazer iç astarı, etiket')
def f87():
    im=ground('twill','#2D3138',87);im=mix(im,'#79818D',aa(1.6-np.abs((X%110)-55))*.7);ch=lambda m,s:m*(noise(3,s,2)*.35+noise(10,s+2,2)*.22+.62).clip(0,1);g=arch(each('ZAEE','chonburi',40,330,640),180,1420,U(640),U(1260));A=np.zeros((M,N))
    for i,(dx,dy,e) in enumerate(((-16,-12,8),(12,9,4),(0,0,0))):A=np.maximum(A,ch(band(np.roll(g,(dy,dx),(0,1)),-3-e*.0,3),i+1)*(.45 if i<2 else 1.))
    for y in(640,1260,900):A=np.maximum(A,ch(aa(2.4-np.abs(Y-y-6*np.sin(X/500)))*aa(X-90)*aa(1510-X),9)*.7)
    for x in(180,490,800,1110,1420):A=np.maximum(A,ch(aa(2-np.abs(X-x))*aa(Y-560)*aa(1340-Y),12)*.6)
    th=np.linspace(0,1,2);A=np.maximum(A,ch(np.maximum(band(disk(1330,430,120),0,5)*aa(Y-430),tx('ölç, sonra kes','caveatbrush',220,1420,820,1520,None)),14));im=mix(im,'#F3F1EA',gf(A,.8)*.95);c,s=im,None;d,s=arc(g,56.);o=s%56;x=np.clip(np.maximum(-o,o-34),0,None);q=np.hypot(d-26,x)/3.4;a=aa((1-q)*3.4);return lay(im,np.clip(hx('#F0563A')*(.6+.5*np.sqrt(np.clip(1-q**2,0,1)))[...,None],0,1),a,.7,3)
@L(88,'ZAEEAFİŞ','Katmanlı yırtık afiş','Duvar afişi kâğıdı','Şehrin duvarında on afiş üst üste yaşar. En üsttekini yırtınca altından biz çıktık.','Poster, tişört sırtı')
def f88():
    im=ground('paper','#E9DFC9',88);im=ink(im,np.maximum(tx('ZA','dela-gothic-one',130,350,1470,990,-.02,False),tx('EE','dela-gothic-one',130,1030,1470,1670,-.02,False)),'#D9342B');L_=[('#1D4E89',3,[(-50,-50),(1650,-50),(1650,480),(1180,330),(760,250),(330,330),(150,760),(90,1300),(-50,1420)],'KONSER'),('#F2C230',4,[(1650,2050),(-50,2050),(-50,1890),(360,1800),(720,1840),(1120,1720),(1380,1500),(1510,1000),(1650,860)],'SOKAK'),('#17171A',5,[(-50,2050),(-50,1660),(130,1720),(230,1880),(360,2050)],'')]
    for c,s,P,t in L_:
        m=pg(P);d=sdf(m)+noise(120,s,3)*22+noise(14,s+1,2)*5;w=26+10*noise(60,s+3,2);edge=aa(d+w)*(1-aa(d));f=ground('paper',c,s);
        if t:f=ink(f,rotm(np.maximum(tx(t,'leaguegothic',60 if s==3 else 860,-10 if s==3 else 1740,980 if s==3 else 1570,240 if s==3 else 1985,.02),0),-3 if s==3 else 2),'#F3EAD6' if s==3 else '#17171A')
        if s==3:f=ink(f,((X//46+Y//46)%2==0)*rect(1040,60,1500,340),'#F3A0A8')
        im=lay(im,ground('paper','#F7F2E6',s+9)*(1+.05*noise(5,s,2))[...,None],aa(d+w),.85,11);im=mix(im,f,aa(d))
    cr=noise(260,31,2)+.35*noise(60,32,2);l,_=light(gf(cr,3)*7);return np.clip(im*(.42+.78*l)[...,None],0,1)
@L(89,'ZAEELALE','Saten sarma, gölgeli iplik','Kırık beyaz dimi','Ortadaki lalenin yaprağında bir A saklı. İplik rengi tek tek değişmedi, koyudan açığa üç tonla geçti.','Saten bomber sırtı')
def f89():
    im=ground('twill','#E9E1D0',89);
    def tul(cx,cy,s,c1,c2,c3,an,im,k):
        R=lambda P:[(cx+(x*np.cos(an)-y*np.sin(an))*s,cy+(x*np.sin(an)+y*np.cos(an))*s) for x,y in P];mk_=lambda sg:pg(R(np.r_[bez([(0,0),(sg*190,-30),(sg*230,-260),(sg*110,-470)],40),bez([(sg*110,-470),(sg*60,-330),(sg*20,-200),(0,0)],40)]));mid=pg(R(np.r_[bez([(0,10),(-150,-90),(-110,-330),(0,-520)],40),bez([(0,-520),(110,-330),(150,-90),(0,10)],40)]))
        for sg in(1,-1):c,a=satin2(mk_(sg),c1,4.4,60*s,12,k);im=lay(im,c,a,.6,6);t=noise(30,k,2)*8
        c,a=satin3(mid,c2,90+np.degrees(an),4.4,70*s,14,k+3);im=lay(im,c,a,.6,7);c,a=satin3(gf(mid,1)*aa(sdf(mid)-34*s),c3,90+np.degrees(an),4.4,50*s,10,k+4);return lay(im,c,a,.3,3)
    G=np.maximum.reduce([stroke([(800,1010),(790,1300),(800,1620)],22),stroke([(430,1110),(520,1350),(790,1590)],18),stroke([(1170,1110),(1080,1350),(810,1590)],18)]);c,a=satin2(G,'#2F6B4F',4.2,12,8);im=lay(im,c,a,.6,5)
    for P in(bez([(790,1600),(560,1560),(330,1420),(230,1200)],40),bez([(810,1600),(1040,1560),(1270,1420),(1370,1200)],40)):
        d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];u=np.linspace(0,1,40);W=np.sin(np.pi*u)**.7*52;nn=np.c_[-d[:,1],d[:,0]];c,a=satin2(pg(np.r_[P+nn*W[:,None],(P-nn*W[:,None]*.5)[::-1]]),'#3F8A63',4.2,40,10,5);im=lay(im,c,a,.6,6)
    im=tul(430,1120,.82,'#C22A3A','#E2523F','#F59A6A',-.34,im,1);im=tul(1170,1120,.82,'#C22A3A','#E2523F','#F59A6A',.34,im,2);im=tul(800,1030,1.18,'#8E1730','#C9263C','#EE6A4C',0,im,3);c,a=satin3(tx('A','bowlbyone',735,760,865,900),'#F9E7C0',0,4.2);im=lay(im,c,a,.5,3);c,a=satin3(tx('ZAEE','cinzel',590,1690,1010,1790,.16),'#2F6B4F',0,4);return lay(im,c,a,.5,3)
@L(90,'ZAEEBALIK','Pul pul keçe aplike','Lagün mavisi keçe','Balığın pulları dikilirken her sıra bir öncekinin dikişini örtüyor. Dört pul diğerlerinden ayrıldı ve harf oldu.','Bez çanta, çocuk sweatshirt')
def f90():
    im=ground('felt','#1E7F8C',90);t=np.linspace(0,np.pi,60);B=np.r_[np.c_[250+(1-np.cos(t))/2*920,1000-np.sin(t)**.85*330],np.c_[250+(1-np.cos(t[::-1]))/2*920,1000+np.sin(t[::-1])**.85*300]];tail=pg(np.r_[bez([(1080,1000),(1240,900),(1330,760),(1430,700)],30),bez([(1430,700),(1370,880),(1370,1110),(1430,1300)],30),bez([(1430,1300),(1330,1240),(1240,1100),(1080,1000)],30)]);fn=pg(bez([(560,720),(700,500),(900,520),(930,740)],40));fn2=pg(bez([(620,1270),(700,1440),(800,1430),(800,1280)],40))
    for m,c in((tail,'#E2592F'),(fn,'#E2592F'),(fn2,'#E2592F')):
        c_,a=felt(m,c,7,3);im=lay(im,c_,a,.8,9);im=run_(im,m,14,'#FFE3B0',16,9,4)
    b=pg(B);c_,a=felt(b,'#F3B23C',9,4);im=lay(im,c_,a,.85,12);R=74;P=['#F6C75B','#EE8A3C','#F3E3BC','#E2592F'];sc=aa(X-560)*b;r=rng(3);L_={(4,3):'Z',(4,4):'A',(4,5):'E',(4,6):'E'}
    for i in range(9,-1,-1):
        for j in range(9):
            x=600+i*62;y=640+j*92+(i%2)*46;d=disk(x,y,R)*aa(X-(x-14))*sc
            if d.max()<.5:continue
            hi=(i==3 and 640+j*92+46>820 and 640+j*92+46<1200);c_,a=felt(d,P[(i*2+j)%3],7,i*10+j);im=lay(im,c_,a,.75,7);im=run_(im,d,11,'#8C3A1A',12,8,3.2)
    for k,ch in enumerate('ZAEE'):
        x,y=[(724,870),(848,870),(724,1054+0),(848,1054)][k];d=disk(x+30,y,56);c_,a=felt(d,'#17455C',6,k);im=lay(im,c_,a,.8,7);im=lay(im,'#FFF1D2',tx(ch,'bowlbyone',x+30-28,y-28,x+30+28,y+28),.4,2)
    hd=b*aa(560-X+44*np.cos((Y-1000)/210));c_,a=felt(hd,'#F08A3A',8,8);im=lay(im,c_,a,.7,7);im=run_(im,hd,13,'#8C3A1A',16,9,4);e=disk(420,925,44);c_,a=felt(e,'#FFF6E4',6,2);im=lay(im,c_,a,.7,5);im=mix(im,'#17212B',disk(414,928,21));im=mix(im,'#FFFFFF',disk(406,920,6));return im
@L(91,'ZAEEPORTAKAL','Meyve etiketi','Portakal kabuğu','Dünyanın en küçük reklam panosu bir portakalın üzerindedir. Üç santimlik etikete koca bir manzara sığdırdık.','Sticker, ürün etiketi')
def f91():
    cx,cy,R=800,1010,1180;x,y=(X-cx)/R,(Y-cy)/R;z=np.sqrt(np.clip(1-x*x-y*y,0,1));r=rng(91);q=r.uniform((0,0),(N,M),(5200,2));s=r.uniform(3,8,5200);D,I=cKDTree(q).query(np.c_[X.ravel(),Y.ravel()],1,workers=2);D=D.reshape(M,N);p=np.exp(-(D/s[I].reshape(M,N))**2);h=-gf(p,1.1)*3.0+noise(60,3,2)*.7;l,n=light(h);sh=np.clip(-x*.42-y*.55+z*.78,0,1);C=hx('#F08A1C')*(1+.05*noise(200,5,2))[...,None];sp=np.exp(-(((X-420)/210)**2+((Y-330)/150)**2))*(.35+.65*(l>.72));im=np.clip(C*((.20+.88*sh)*(.40+.84*l))[...,None]+sp[...,None]*.55,0,1);e=rotm(disk(cx,cy,430,330),-8);d=sdf(e);sty=np.zeros((M,N,3))+hx('#1D5B46');rr=lambda m:rotm(m,-8);sky=rr(disk(cx,cy,388,288));sty=mix(sty,'#F7E3B0',sky);a=np.arctan2(Y-1010,X-800);sty=mix(sty,'#F2B24A',sky*aa((.25-np.abs(a*28/6.283%1-.5))*40)*(Y<1040));sty=mix(sty,'#D8432B',sky*rr(disk(800,1000,120)));hill=lambda y0,a_,f,o:aa(Y-(y0+a_*np.sin(X/f+o)));sty=mix(sty,'#3E8A5A',sky*hill(1040,26,130,0));sty=mix(sty,'#2B6B4A',sky*hill(1095,20,90,2));t=rr(rect(330,1035,1270,1190,0)*0+tx('ZAEE','holtwoodonesc',500,1050,1100,1215,.0,False));sty=mix(sty,'#1D5B46',grow(t,11)*e);sty=mix(sty,'#FFF4D8',t);sty=mix(sty,'#FFF4D8',rr(circ('ANKARA','bowlbyonesc',800,1010,0.1,1,0,1)*0));sty=mix(sty,'#FFF4D8',band(e,14,20));l2,_=light(gf(h,2.4)*.55+np.sqrt(np.clip(d/6,0,1))*2);im=lay(im,np.clip(sty*((.30+.80*sh)*(.42+.80*l2))[...,None]*1.12+sp[...,None]*.2,0,1),aa(d),.8,6);return im
@L(92,'ZAEEGÖLGE','Yalnız gölge','Alçı beyazı yüzey','Harfler zeminle aynı renkte ve kenarları çizilmedi. Güneş alçalınca, yalnızca gölgeleri sayesinde okunuyorlar.','Beyaz üstüne beyaz kabartma, poster')
def f92():
    g=np.maximum(tx('ZA','anton',430,430,1130,980,.04,False),tx('EE','anton',430,1040,1130,1590,.04,False));S=np.zeros((M,N));n=230
    for i in range(1,n):S=np.maximum(S,np.roll(g,(int(i*.72),i),(0,1))*(1-i/n*.62))
    S=S*(1-g);dist=gf(S,1.2)*.35+gf(S,7)*.65;b=1+.012*noise(3,1,1)+.014*noise(30,2,3)+.02*noise(700,3,1);l,_=light(gf(noise(16,4,3),1)*.8+gf(g,1.2)*2);C=hx('#EFECE6')*(b*(.45+.72*l)*(1.02-.10*(X+Y)/3600))[...,None];im=C*(1-dist*.80)[...,None]+hx('#5B6B9A')*(dist*.16)[...,None];return np.clip(im,0,1)
@L(93,'ZAEEORİGAMİ','Kâğıt katlama, dört ton','Mercan zemin','Harfler şerit kâğıdın katlanışı gibi kuruldu. Tonların hepsi aynı kâğıt, değişen yalnızca yüzün ışığa açısı.','Ambalaj, tişört göğsü')
def f93():
    im=ground('paper','#EE6A57',93);T_=['#FBF3E3','#E8D8BD','#CDB694','#A98E6B'];F=[]
    def tri(x,y,s,L_):
        for P,t in L_:F.append(([(x+a*s,y+b*s) for a,b in P],t))
    s=560;tri(200,360,s,[([(0,0),(1,0),(.72,.27),(0,.27)],0),([(1,0),(1,.27),(.72,.27)],2),([(1,.0),(1,.27),(.30,1),(0,1),(0,.72)],1),([(0,.72),(.36,.73),(0,1)],3),([(0,1),(.28,.73),(1,.73),(1,1)],0),([(1,.73),(1,1),(.80,1)],2)])
    tri(850,360,s,[([(.5,0),(.5,.42),(.27,1),(0,1)],0),([(.5,0),(1,1),(.73,1),(.5,.42)],2),([(.25,.62),(.75,.62),(.83,.82),(.17,.82)],1),([(.5,0),(.62,.24),(.5,.42)],3)])
    E=[([(0,0),(.28,.14),(.28,.86),(0,1)],1),([(0,0),(1,0),(.86,.27),(.28,.27),(.28,.14)],0),([(1,0),(1,.20),(.86,.27)],2),([(0,.38),(.28,.38),(.84,.38),(.72,.62),(.28,.62)],0),([(.84,.38),(.84,.55),(.72,.62)],3),([(0,1),(.28,.73),(.86,.73),(1,1)],0),([(.28,.73),(.28,.86),(0,1)],2),([(.86,.73),(1,.80),(1,1)],2)]
    tri(200,1050,s,E);tri(850,1050,s,E);al=np.zeros((M,N))
    for P,_ in F:al=np.maximum(al,pg(P))
    im=im*(1-.55*shadow(al,16,24,16)-.3*shadow(al,4,6,5))[...,None]
    for P,t in F:
        m=pg(P);P=np.array(P);c=P.mean(0);g=((X-P[:,0].min())/(np.ptp(P[:,0])+1)*.5+(Y-P[:,1].min())/(np.ptp(P[:,1])+1)*.5);im=im*(1-.28*shadow(m,3,5,5)*al)[...,None];im=mix(im,np.clip(ground('paper',T_[t],3)*(1.05-.12*g)[...,None],0,1),m);im=np.clip(im+(band(m,0,2.2)*.05)[...,None],0,1)
    return im
@L(94,'ZAEEPİST','Tartan pist, kulvar çizgisi','Tartan zemin','Pistin virajı normalde yumuşaktır, biz iki kez keskin döndük. Beş kulvar yan yana Z çiziyor, numaraları başlangıç çizgisinde.','Eşofman sırtı, spor çantası')
def f94():
    gr=noise(2.6,1,2)*.09+noise(7,2,1)*.05;im=np.clip(hx('#2F6E57')*(1+gr)[...,None],0,1);P=[(100,520),(1090,520),(1220,600),(1200,730),(470,1300),(400,1420),(500,1500),(1620,1500)];A=np.array([(-60,520),(900,520)]);from scipy.interpolate import CubicSpline as CS
    def rnd(P,r):
        q=[np.array(P[0],float)]
        for i in range(1,len(P)-1):p0,p,p1=[np.array(v,float) for v in P[i-1:i+2]];a=(p0-p)/np.linalg.norm(p0-p);b=(p1-p)/np.linalg.norm(p1-p);q+=list(bez([p+a*r,p,p+b*r],40))
        return np.array(q+[np.array(P[-1],float)])
    c=rnd([(-80,560),(1230,560),(370,1440),(1700,1440)],250);m=np.zeros((M,N),'u1');cv2.polylines(m,[np.round(c*16).astype(np.int32)],False,255,1,cv2.LINE_8,4);D=edt(m==0);w=62.;im=mix(im,np.clip(hx('#C4472E')*(1+gr)[...,None],0,1),aa(w*2.5+6-D));s=np.linspace(0,1,9);k=c;t=cKDTree(c0:=np.c_[np.interp(np.linspace(0,1,4000),np.linspace(0,1,len(c)),c[:,0]),np.interp(np.linspace(0,1,4000),np.linspace(0,1,len(c)),c[:,1])]);_,I=t.query(np.c_[X.ravel(),Y.ravel()],1,workers=2);I=I.reshape(M,N).clip(1,3998);tg=c0[I+1]-c0[I-1];sg=np.sign((X-c0[I][...,0])*tg[...,1]-(Y-c0[I][...,1])*tg[...,0]);sd=D*sg
    L_=np.zeros((M,N))
    for i in range(6):L_=np.maximum(L_,aa(3.6-np.abs(sd-(i-2.5)*w)))
    for i in range(5):yy=560-(i-2)*w*1.0;L_=np.maximum(L_,rotm(tx(str(i+1),'bowlbyone',165,yy-21,215,yy+21),0));
    L_=np.maximum(L_,rect(120,560-w*2.5,130,560+w*2.5));L_=np.maximum(L_,tx('ZAEE','racingsansone',1080,1640,1500,1770,.03));return ink(im,wear(L_,4,.18,4),'#F5F1E6')
@L(95,'ZAEEGECE','Bina cephesi, yanan pencereler','Gece mavisi penye','Eve geç dönenler bilir, her apartmanda birkaç ışık hep yanıktır. O gece yananlar yan yana gelip adımızı yazdı.','Hoodie sırtı')
def f95():
    im=ground('jersey','#111831',95);w,h=30,44;g=np.zeros((h,w),bool);g[7:19,2:28]=gtx('ZAEE','jersey10' if 0 else 'silkscreen',26,12,.45);g=np.zeros((h,w),bool);F={'Z':["11111","00011","00110","01100","11000","11111"],'A':["01110","11011","11011","11111","11011","11011"],'E':["11111","11000","11110","11000","11000","11111"]};
    for k,c in enumerate('ZAEE'):
        a=np.array([[int(v) for v in r] for r in F[c]],bool);a=np.repeat(np.repeat(a,2,0),2,1);y,x=[(6,3),(6,17),(23,3),(23,17)][k];g[y:y+12,x:x+10]=a
    cw,ch=42,38;ox=(N-w*cw)/2;oy=230;B=rect(ox-26,oy-34,N-ox+26,M+50);im=ink(im,B,'#232F57');im=ink(im,rect(ox-44,oy-58,N-ox+44,oy-30),'#2E3C6B');im=ink(im,np.max([rect(420,96,428,oy-50),rect(330,104,540,110)]+[rect(338+i*32,107-34+i*4,343+i*32,107+34-i*4) for i in range(7)]+[rect(1085,96,1255,oy-66),rect(1100,oy-70,1108,oy-50),rect(1232,oy-70,1240,oy-50),rect(1075,86,1265,98)],0),'#2E3C6B');r=rng(95);r2=rng(951);on=np.zeros((M,N));C=np.zeros((M,N,3),'f4');off=np.zeros((M,N))
    for j in range(h):
        for i in range(w):
            x,y=ox+i*cw,oy+j*ch;sl=np.s_[int(y+7):int(y+31),int(x+7):int(x+35)]
            if g[j,i] or r.random()<.018:
                on[sl]=1;C[sl]=hx(['#FFD27A','#FFC25A','#FFE3A6','#F9B24A'][r.integers(4)])*r.uniform(.92,1.05);y0,x0=int(y+7),int(x+7);k=r2.integers(6);C[y0:y0+24,x0+13:x0+15]*=.55
                if k==0:C[y0:y0+24,x0:x0+9]*=.68
                elif k==1:C[y0:y0+24,x0+19:x0+28]*=.68
                elif k==2:C[y0:y0+24,x0:x0+7]*=.7;C[y0:y0+24,x0+21:x0+28]*=.7
                elif k==3:C[y0:y0+9,x0:x0+28]*=.66
            else:off[sl]=1
    im=ink(im,off,'#18224A');gl=gf(on,22);im=im+gl[...,None]*hx('#FFB347')*.16;im=mix(im,np.clip(C,0,1),on*.97);return np.clip(im,0,1)
@L(96,'ZAEEASFALT','Yol çizgi boyası','Eski asfalt','Yola yazılan yazı uzatılarak çizilir, sürücü ancak öyle doğru görür. Lastikler geçtikçe aşındı ve asfalt çatlağı harfi böldü.','Poster, tişört sırtı')
def f96():
    r=rng(96);q=r.uniform((0,0),(N,M),(90000,2));D,I=cKDTree(q).query(np.c_[X.ravel(),Y.ravel()],2,workers=2);e=np.clip((D[:,1]-D[:,0]).reshape(M,N)/3,0,1);v=r.normal(1,.20,90000)[I[:,0]].reshape(M,N);l,_=light(gf(e,.8)*2.6);A=hx('#4B4C50')*(v*(.34+.88*l)*(1+.05*noise(260,2,3)))[...,None];g=tx('ZAEE','anton',170,230,1430,1770,.05,False);n=noise(7,3,3)*.5+noise(120,4,3)*.55;ty=np.exp(-((X-560-20*np.sin(Y/300))/90)**2)+np.exp(-((X-1130-20*np.sin(Y/300))/90)**2);w=aa((1.35-n-ty*.85)*4)*g*(.70+.30*np.clip(e*1.4,0,1));im=mix(np.clip(A,0,1),np.clip(hx('#EFEBDD')*(.50+.62*l)[...,None],0,1),w);im=im*(1-.16*ty[...,None]);p=rng(31).uniform((-300,-300),(N+300,M+300),(13,2));wx=noise(190,41,2)*20+noise(46,42,2)*9+noise(12,43,2)*4;wy=noise(190,44,2)*20+noise(46,45,2)*9+noise(12,46,2)*4;D,I=cKDTree(p).query(np.c_[(X+wx).ravel(),(Y+wy).ravel()],2,workers=2);q=p[I[:,0]]-p[I[:,1]];c=((D[:,1]**2-D[:,0]**2)/(2*np.hypot(q[:,0],q[:,1])+1e-6)).reshape(M,N);wd=(2.4+2.6*noise(150,2,2)).clip(-1.5,7);k=aa(wd-c);sh=np.roll(k,(4,3),(0,1))*(1-k);im=im+sh[...,None]*.10*(im>.05);cr=np.exp(-(c/26)**2)*aa((noise(7,48,2)-.75)*4)*(wd>1.5);im=mix(im,np.clip(A*.75,0,1),cr*g*.9);return np.clip(im*(1-.86*gf(k,.7)[...,None]),0,1)
@L(97,'ZAEEDANTEL','File tığ işi','Beyaz pamuk iplik, gül kurusu zemin','Anneannelerin sehpa örtüsünde bir kare ya doludur ya boş. Bütün desen bu iki karardan çıkıyor, harfler de öyle.','Tığ işi yaka, bez çanta')
def f97():
    im=ground('canvas','#B2586A',97);w,h=48,60;I=np.zeros((h,w),bool);F={'Z':["11111","00011","00110","01100","11000","11111"],'A':["01110","11011","11011","11111","11011","11011"],'E':["11111","11000","11110","11000","11000","11111"]}
    I[9:23,5:43]=0
    for k,c in enumerate('ZAEE'):
        a=np.array([[int(v) for v in r] for r in F[c]],bool);a=np.repeat(np.repeat(a,2,0),1,1);a=np.repeat(a,2,1)[:, :9] if 0 else a;a=np.repeat(a,1,1);x=9+k*8;b=np.zeros((12,7),bool);b[:,1:6]=a;I[24:36,x:x+7]=b
    yy,xx=np.mgrid[:h,:w];ds=np.abs(xx-23.5)+np.abs(yy-29.5);I|=(yy<2)|(yy>h-3)|(xx<2)|(xx>w-3)
    for cx,cy in((23.5,12),(23.5,47),(11.5,12),(35.5,12),(11.5,47),(35.5,47)):q=np.abs(xx-cx)+np.abs(yy-cy);a=np.maximum(np.abs(xx-cx),np.abs(yy-cy));I|=((q<6.2)&(q>3.6))|(q<1.6)|((a<5.2)&(np.abs(np.abs(xx-cx)-np.abs(yy-cy))<.6)&(a>2.2))
    I|=((yy==19)|(yy==40))&(xx%2==0)&(xx>4)&(xx<43)
    c=27;ox,oy=(N-w*c)/2,(M-h*c)/2;u=(X-ox)/c;v=(Y-oy)/c;i=np.floor(u).astype(int);j=np.floor(v).astype(int);ok=(i>=0)&(i<w)&(j>=0)&(j<h);fu,fv=u-i,v-j;fil=I[j.clip(0,h-1),i.clip(0,w-1)];gx=np.minimum(fu,1-fu)*c;gy=np.minimum(fv,1-fv)*c;R=4.6;H=np.maximum(np.sqrt(np.clip(1-(gx/R)**2,0,1))*(.8+.2*np.sin(Y*.9)),np.sqrt(np.clip(1-(gy/R)**2,0,1))*(.8+.2*np.sin(X*.9)));b=np.abs((fu*3)%1-.5)*2;Hf=np.sqrt(np.clip(1-b**2.2,0,1))*(.84+.16*np.sin(Y*.85+X*.3));H=np.where(fil,np.maximum(H,Hf*.92),H)*ok;ed=band(rect(ox-2,oy-2,N-ox+2,M-oy+2),-7,5);a=aa((H-.16)*7)
    sc=np.zeros((M,N))
    for k in range(0,w,3):
        for y in(oy-4,M-oy+4):sc=np.maximum(sc,aa(5.5-np.abs(np.hypot(X-(ox+(k+1.5)*c),(Y-y))-38))*((Y<oy) if y<M/2 else (Y>M-oy)))
    for k in range(0,h,3):
        for x in(ox-4,N-ox+4):sc=np.maximum(sc,aa(5.5-np.abs(np.hypot(X-x,Y-(oy+(k+1.5)*c))-38))*((X<ox) if x<N/2 else (X>N-ox)))
    H=np.maximum(H,sc);a=np.maximum(a,sc);l,_=light(H*4.6);return lay(im,np.clip(hx('#FBF6EA')*((.30+.86*l)*(.50+.56*H))[...,None],0,1),a,.85,6)
@L(98,'ZAEEİZ','Renk kaydırmalı tekrar','Gece moru penye','Kelime elinden kaydı ve arkasında iz bıraktı. Dokuz kopya, dokuz renk; en öndeki tek başına da logo olarak çalışıyor.','Tişört sırtı')
def f98():
    im=ground('jersey','#2A1540',98);g=arch(each('ZAEE','shrikhand',0,360,520),180,1420,U(1330),U(1690));g=tx('ZAEE','shrikhand',180,1270,1420,1680,.0,False);P=['#3D2C8D','#5A3FB0','#8E3FA8','#C73E8C','#E8505B','#F27C4C','#F6A93B','#FAD155','#FFF6DC'];n=9
    for i in range(n):
        k=n-1-i;x=130*np.sin(k*.62);y=-k*112;m=np.roll(g,(int(y),int(x)),(0,1));im=ink(im,grow(m,9),'#2A1540');im=ink(im,m,P[i])
    return im
@L(99,'ZAEE SESSİZ','Tek satır mikro nakış','Devetüyü kaşe','Koca bir palto, on iki milimetrelik bir isim. Boşluk eksiklik değil; logonun asıl zemini o.','Palto iç cebi, kaşkol köşesi')
def f99():
    im=ground('felt','#B98A5A',99);c,a=satin2(grow(tx('ZAEE','josefin' if 0 else 'federo',690,972,910,1036,.22),1.6),'#F5EAD3',3.4,6,5);im=lay(im,c,a,.6,3);return im
@L(100,'ZAEE 99+1','Kolaj, önceki 99 logo','Bu dergideki her şey','Yüzüncü logo yeni bir çizim değil. Önceki doksan dokuz tasarım küçülüp yan yana geldi ve hepsinin ortak adını yazdı.','Dergi kapağı, poster')
def f100():
    d='/tmp/claude-0/s/162512435947/scratchpad/kk/';T_=[np.asarray(Image.open(f'{d}{i:03d}.jpg').resize((80,100),Image.LANCZOS)).astype('f4')/255 for i in range(1,100)];im=ground('paper','#F4EFE4',100);r=rng(100);o=np.zeros((M,N,3),'f4');K=[]
    while len(K)<460:K+=list(r.permutation(99))
    k=0
    for y in range(0,M,100):
        for x in range(0,N,80):o[y:y+100,x:x+80]=T_[K[k]];k+=1
    m=np.maximum(tx('ZA','anton',110,130,1490,970,.02,False),tx('EE','anton',110,1030,1490,1870,.02,False));gl=((X%80<2)|(Y%100<2));o=o*(1-.35*gl[...,None]);return lay(im,o,m,.6,8)
if __name__=='__main__':go(D)
