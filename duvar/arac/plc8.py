exec(open('plc5.py').read().split("T='star-tasli")[0])
g=lambda p:[k for k in J if k.startswith(p)][0]
F=g('desert-nomad-nakisli-b');K=g('anatolia-rug')
def ko(n,S,i,b,w,x,y,hm):c=kirp(S,i,b,w);yapis(n,c.crop((0,0,w,min(c.height,hm))),x,y)
def f1():
    z=yeni(W,H,101);bas(z,'desert nomad',1250);z.logo(lg,2960,150,400,1.);yaz(z,'bulut ve\npalmiyeler',2180,560,150,-1);ok(z,[(2160,720),(1700,800),(960,1010)]);yaz(z,'turuncu kumda at',2180,1060,150,1);ok(z,[(2160,1140),(1700,1300),(900,1560)]);yaz(z,'çadır önünde\nateş ve göçebe',2180,1560,150,-1);ok(z,[(2160,1680),(1950,1640),(1620,1560)]);kay(z,'s4a');ko('s4a',F,0,(.10,.27,.90,.95),1480,330,520,1900)
def f2():
    z=yeni(W,H,102);bas(z,'iplik renkleri',1050);z.logo(lg,2960,150,400,1.)
    for i,(c,n) in enumerate((((190,84,30),'çöl turuncusu'),((84,120,70),'palmiye yeşili'),((226,202,150),'bulut kremi'),((140,30,34),'çadır kırmızısı'))):z.boya(330,600+i*400,560,250,c,24+i);yaz(z,n,1000,630+i*400,170)
    kay(z,'s4b');ko('s4b',F,0,(.17,.31,.46,.56),1250,2040,560,1700)
def f3():
    z=yeni(H,W,103);bas(z,'çadır yakın',950);z.logo(lg,1930,150,400,1.);yaz(z,'ateş başında göçebe',230,2650,150,-1);yaz(z,'palmiyeler çadırın arkasında',230,2900,150,-1);kay(z,'s4c');ko('s4c',F,0,(.52,.505,.88,.765),1980,250,560,1950)
def f4():
    z=yeni(H,W,104);bas(z,'önü sade',850);z.logo(lg,1930,150,400,1.);yaz(z,'ön düz siyah,\nbel ipli',230,2780,170,-1);kay(z,'s4d');ko('s4d',F,2,(.10,.07,.90,.80),1700,390,560,2100)
def k1():
    z=yeni(W,H,111);bas(z,'anatolia rug',1150);z.logo(lg,2960,150,400,1.);yaz(z,'halı göbeği\nbaldırda',2180,620,150,-1);ok(z,[(2160,740),(1700,900),(900,1330)]);yaz(z,'paçada bordür,\nlastiğin üstünde',2180,1160,150,1);ok(z,[(2160,1300),(1800,1700),(960,2110)]);yaz(z,'tek bacakta,\ndiğeri düz siyah',2180,1720,150,-1);kay(z,'t4a');ko('t4a',K,0,(.13,.285,.87,.955),1480,330,520,1900)
def k2():
    z=yeni(W,H,112);bas(z,'iplik renkleri',1050);z.logo(lg,2960,150,400,1.)
    for i,(c,n) in enumerate((((138,24,44),'halı kırmızısı'),((206,186,160),'yün beji'),((232,230,224),'kırık beyaz'),((24,24,26),'siyah zemin'))):z.boya(330,600+i*400,560,250,c,34+i);yaz(z,n,1000,630+i*400,170)
    kay(z,'t4b');ko('t4b',K,0,(.19,.53,.49,.79),1250,2040,560,1700)
def k3():
    z=yeni(H,W,113);bas(z,'bordür yakın',1000);z.logo(lg,1930,150,400,1.);yaz(z,'çiçek dizisi, üstte saçak',230,2650,150,-1);yaz(z,'paça lastiğinin hemen üstünde',230,2900,150,-1);kay(z,'t4c');ko('t4c',K,0,(.14,.70,.495,.93),1980,250,560,1950)
def k4():
    z=yeni(H,W,114);bas(z,'önü sade',850);z.logo(lg,1930,150,400,1.);yaz(z,'ön düz siyah,\nbel ipli',230,2780,170,-1);kay(z,'t4d');ko('t4d',K,2,(.10,.07,.90,.80),1700,390,560,2100)
k=sys.argv[1];[f() for f in {'s':(f1,f2,f3,f4),'t':(k1,k2,k3,k4)}[k]]
if k=='s':tablet_('s4t','Desert Nomad nakışlı eşofman',F,0,(.17,.52,.47,.90),'at nakışı, yakından')
else:tablet_('t4t','Anatolia Rug nakışlı eşofman',K,0,(.18,.34,.50,.84),'halı göbeği, yakından')
q=Image.open(f'tex/{k}4t.png')
d=ImageDraw.Draw(q);d.rectangle((0,1848-40,2620,1848),fill='white');q.save(f'tex/{k}4t.png')
O=Image.new('RGB',(2010,1300),(90,90,90))
for n,x,y,w in((k+'4a',0,0,660),(k+'4b',670,0,660),(k+'4t',1340,0,660),(k+'4c',0,480,560),(k+'4d',670,480,560)):q=Image.open(f'tex/{n}.png').convert('RGB');q=q.resize((w,int(q.height*w/q.width)),3);O.paste(q,(x,y))
O.save(f'plc_{k}.jpg')
