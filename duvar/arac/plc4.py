exec(open('plc.py').read().split("if __name__=='__main__'")[0])
KU='on-siparis-kamuflaj-uzun-kollu-oversize-tisort';FU='on-siparis-ful-tasli-oversize-premium-hoodie';FLM='flame-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti';ST=[k for k in J if k.startswith('kislik-star-nakisli')][0]
def u1():
    z=yeni(W,H,21);urun(z,KU,0,1240,1060,600);bas(z,'kamuflaj uzun kol',1500);z.logo(lg,2960,150,400,1.);yaz(z,'siyah',930,1990,170,-1);yaz(z,'beyaz',2300,1990,170,-1);kay(z,'u4a');A=np.array(Image.open('tex/u4a.png').convert('RGB')).astype('f4');q=al(KU,2)[...,:3].astype('f4');m=np.abs(q-np.median(q[:20].reshape(-1,3),0)).max(2)>40;ys,xs=np.where(m);q=q[max(0,ys.min()-30):ys.max()+60,max(0,xs.min()-20):xs.max()+20];k=1270/q.shape[1];q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);w_=np.median(q[:20].reshape(-1,3),0);q=np.clip(q/w_,0,1);h=q.shape[0];d=1-q.min(2);g=cv2.GaussianBlur(np.float32(d>.012),(0,0),2);x0,y0=2430-635,575
    q=np.where(d[...,None]<.10,1-(1-q)*1.9,q);A[y0:y0+h,x0:x0+q.shape[1]]*=q.clip(0,1);Image.fromarray(np.uint8(A.clip(0,255))).save('tex/u4a.png')
def u2():
    z=yeni(W,H,22);h=urun(z,KU,0,900,1200,430);urun(z,FLM,0,640,1200,430+int(h*.93));bas(z,'siyah takım',980);z.logo(lg,2960,150,400,1.)
    for i,(c,n) in enumerate((((88,92,60),'haki'),((196,174,134),'bej'),((28,28,28),'siyah'))):z.boya(2050,560+i*320,420,210,c,4+i);yaz(z,n,2600,590+i*320,150)
    yaz(z,'altına Flame\neşofman',2050,1680,170,-2);ok(z,[(2030,1800),(1850,1830),(1600,1800)]);kay(z,'u4b')
def u3():
    z=yeni(H,W,23);bas(z,'kol yazısı',860);z.logo(lg,1930,150,400,1.);yaz(z,'yazı omuzdan bileğe iner',230,2700,170,-1);yaz(z,'zemini kamuflaj',230,2950,170,-1);kay(z,'u4c');c=kirp(KU,0,(.655,.44,.975,.68),1980);print(c.size);yapis('u4c',c.crop((0,0,1980,min(c.height,2030))),250,560)
def u4():
    z=yeni(H,W,24);bas(z,'Flame eşofman',1150);z.logo(lg,1930,150,400,1.);urun(z,FLM,0,1180,1000,620);yaz(z,'alev nakışı',1740,1100,165,1);ok(z,[(1740,1220),(1600,1290),(1350,1290)]);yaz(z,'paçada ip',1760,1900,170,1);ok(z,[(1850,2090),(1790,2230),(1640,2320)]);kay(z,'u4d')
def f1():
    z=yeni(W,H,31);urun(z,FU,2,1480,1750,480);bas(z,'taşlı hoodie',1130);z.logo(lg,2960,150,400,1.);yaz(z,'taşlar omuzdan\naşağı seyrekleşir',160,820,140,-1);ok(z,[(830,1010),(1000,1050),(1210,1080)]);yaz(z,'cep ve etek\ndüz siyah',2700,1700,150,1);ok(z,[(2690,1800),(2560,1830),(2250,1830)]);yaz(z,'kapüşon da\ntaşlı',2650,560,140,1);ok(z,[(2630,650),(2480,690),(2080,720)]);kay(z,'f4a')
def f2():
    z=yeni(W,H,32);bas(z,'kol yakın',900);z.logo(lg,2960,150,400,1.);yaz(z,'kolda da\naynı dizim',2450,950,180,-2);yaz(z,'manşet\ndüz siyah',2450,1500,180,-1);kay(z,'f4b');c=kirp(FU,2,(.07,.52,.40,.78),1980);print(c.size);yapis('f4b',c.crop((0,0,1980,min(c.height,1620))),260,520)
def f3():
    z=yeni(H,W,33);bas(z,'omuz yakın',950);z.logo(lg,1930,150,400,1.);yaz(z,'tek tek dizili gümüş taş',230,2650,170,-1);kay(z,'f4c');c=kirp(FU,2,(.22,.32,.62,.62),1980);print(c.size);yapis('f4c',c.crop((0,0,1980,min(c.height,1950))),250,560)
def f4():
    z=yeni(H,W,34);h=urun(z,FU,2,1130,1080,520);urun(z,FLM,4,800,1080,520+int(h*.94));bas(z,'altına gri',900);z.logo(lg,1930,150,400,1.);yaz(z,'gri\neşofman',1780,2400,165,1);ok(z,[(1770,2520),(1680,2560),(1520,2520)]);kay(z,'f4d')
k=sys.argv[1];[f() for f in {'u':(u1,u2,u3,u4),'f':(f1,f2,f3,f4)}[k]]
if k=='u':tablet_('u4t','Kamuflaj uzun kollu tişört',KU,0,(.63,.42,.97,.70),'kol baskısı, yakından')
else:tablet_('f4t','Full taşlı hoodie',FU,2,(.22,.30,.66,.70),'taşlar, yakından')
G=Image.new('RGB',(2010,1300),(90,90,90))
for n,x,y,w in((k+'4a',0,0,660),(k+'4b',670,0,660),(k+'4t',1340,0,660),(k+'4c',0,480,560),(k+'4d',670,480,560)):q=Image.open(f'tex/{n}.png').convert('RGB');q=q.resize((w,int(q.height*w/q.width)),3);G.paste(q,(x,y))
G.save(f'plc_{k}.jpg')
