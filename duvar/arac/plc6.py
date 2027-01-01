exec(open('plc5.py').read().split("T='star-tasli")[0])
g=lambda p:[k for k in J if k.startswith(p)][0]
F=g('falling-angel');K=g('kamuflaj-desenli-ekstra-baggy')
def ko(n,S,i,b,w,x,y,hm):c=kirp(S,i,b,w);yapis(n,c.crop((0,0,w,min(c.height,hm))),x,y)
def f1():
    z=yeni(W,H,61);bas(z,'falling angel',1150);z.logo(lg,2960,150,400,1.);yaz(z,'bulutlar ve\nışık huzmesi',2180,620,150,-1);ok(z,[(2160,800),(1900,860),(1120,1150)]);yaz(z,'kanatlı figür\nbaldırda',2180,1120,150,1);ok(z,[(2160,1260),(1800,1450),(1080,1590)]);yaz(z,'sağ paçada\nikinci melek',2180,1640,150,-1);ok(z,[(2160,1800),(1900,1900),(1620,1960)]);kay(z,'m4a');ko('m4a',F,0,(.10,.10,.92,.985),1480,330,520,1900)
def f2():
    z=yeni(W,H,62);bas(z,'iplik renkleri',1050);z.logo(lg,2960,150,400,1.)
    for i,(c,n) in enumerate((((196,160,112),'altın bej'),((120,82,48),'kahve'),((226,222,212),'kırık beyaz'),((24,24,27),'siyah kumaş'))):z.boya(330,600+i*400,560,250,c,4+i);yaz(z,n,1000,630+i*400,170)
    kay(z,'m4b');ko('m4b',F,3,(.15,.02,.60,.50),1250,2040,560,1700)
def f3():
    z=yeni(H,W,63);bas(z,'nakış yakın',950);z.logo(lg,1930,150,400,1.);yaz(z,'iki ton kahve, sık dikiş',230,2650,170,-1);yaz(z,'zemin siyah',230,2900,170,-1);kay(z,'m4c');ko('m4c',F,3,(.11,.50,.735,1.),1980,250,560,1950)
def f4():
    z=yeni(H,W,64);bas(z,'önü sade',850);z.logo(lg,1930,150,400,1.);yaz(z,'ön düz siyah,\nbel ipli',230,2780,170,-1);kay(z,'m4d');ko('m4d',F,2,(.06,.0,.94,.83),1700,390,560,2100)
def k1():
    z=yeni(W,H,71);bas(z,'kamuflaj kargo',1250);z.logo(lg,2960,150,400,1.);yaz(z,'haki bej',560,1930,150,-1);yaz(z,'gri',1660,1930,150,-1);yaz(z,'yeşil',2680,1930,150,-1);kay(z,'n4a')
    for j,i in enumerate((2,4,5)):ko('n4a',K,i,(.02,.10,.98,.93),960,210+j*1050,620,1500)
def k2():
    z=yeni(W,H,72);bas(z,'renkler',700);z.logo(lg,2960,150,400,1.)
    for i,(c,n) in enumerate((((198,182,170),'bej'),((120,122,86),'haki'),((60,70,48),'koyu yeşil'),((150,150,152),'gri'))):z.boya(330,600+i*400,560,250,c,14+i);yaz(z,n,1000,630+i*400,170)
    kay(z,'n4b');ko('n4b',K,5,(.24,.40,.47,.62),1250,2040,560,1700)
def k3():
    z=yeni(H,W,73);bas(z,'yan cep',850);z.logo(lg,1930,150,400,1.);yaz(z,'kapaklı kargo cebi',230,2650,170,-1);yaz(z,'desen cepte de sürüyor',230,2900,170,-1);kay(z,'n4c');ko('n4c',K,0,(.06,.30,.46,.66),1980,250,560,1950)
def k4():
    z=yeni(H,W,74);bas(z,'balon paça',950);z.logo(lg,1930,150,400,1.);yaz(z,'dizden sonra genişler,\nbilekte toplanır',230,2780,160,-1);kay(z,'n4d');ko('n4d',K,3,(.04,.14,.96,.92),1700,390,560,2100)
k=sys.argv[1];[f() for f in {'m':(f1,f2,f3,f4),'n':(k1,k2,k3,k4)}[k]]
if k=='m':tablet_('m4t','Falling Angel nakışlı eşofman',F,0,(.10,.36,.45,.98),'bacak nakışı, yakından')
else:tablet_('n4t','Kamuflaj desenli kargo pantolon',K,4,(.55,.38,.97,.72),'yan cep, yakından')
q=Image.open(f'tex/{k}4t.png')
d=ImageDraw.Draw(q);d.rectangle((0,1848-40,2620,1848),fill='white');q.save(f'tex/{k}4t.png')
O=Image.new('RGB',(2010,1300),(90,90,90))
for n,x,y,w in((k+'4a',0,0,660),(k+'4b',670,0,660),(k+'4t',1340,0,660),(k+'4c',0,480,560),(k+'4d',670,480,560)):q=Image.open(f'tex/{n}.png').convert('RGB');q=q.resize((w,int(q.height*w/q.width)),3);O.paste(q,(x,y))
O.save(f'plc_{k}.jpg')
