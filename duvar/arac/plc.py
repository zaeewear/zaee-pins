import plb;from plb import *
FT=lambda s,w=500:(lambda q:(q.set_variation_by_axes([w]),q)[1])(ImageFont.truetype('fonts/Jost.ttf',s))
def kirp(s,i,b,w):a=al(s,i);h,ww=a.shape[:2];c=Image.fromarray(a[int(b[1]*h):int(b[3]*h),int(b[0]*ww):int(b[2]*ww)]).convert('RGB');return c.resize((w,int(c.height*w/c.width)),3)
def yapis(n,im,x,y):A=Image.open(f'tex/{n}.png').convert('RGB');A.paste(im,(x,y));A.save(f'tex/{n}.png')
def tablet_(n,bas_,s,i,b,cap):
    tw,th=2620,1848;im=Image.new('RGB',(tw,th),(255,255,255));d=ImageDraw.Draw(im);d.rectangle((0,0,tw,96),fill=(24,24,28));d.text((60,48),bas_,font=FT(40),fill=(240,240,240),anchor='lm');d.rounded_rectangle((tw-260,22,tw-50,74),26,fill=(70,100,235));d.text((tw-155,48),'Paylaş',font=FT(32),fill='white',anchor='mm')
    q=Image.fromarray(al(s,i)).convert('RGB');q=q.resize((1220,int(q.height*1220/q.width)),3);im.paste(q,(40,110));c=kirp(s,i,b,1240);im.paste(c,(1310,300));d.text((1310,230),cap,font=FT(46),fill=(40,40,44),anchor='lm');im.save(f'tex/{n}.png')
SM='samuray-nakisli-oversize-double-zip-hoodie';P7=[k for k in J if k.startswith('777-premium')][0];HR='hrdstudios-baskili-oversize-tisort';FL=[k for k in J if k.startswith('flash-premium')][0]
def a1():
    z=yeni(W,H,21);h=urun(z,SM,3,1500,1750,520);bas(z,'samuray zip',1050);z.logo(lg,2960,150,400,1.);yaz(z,'dal koldan\nsırta iniyor',190,820,150,-1);ok(z,[(760,960),(900,1010),(1080,1120)]);yaz(z,'sırtın tamamı\nnakış',2740,1150,150,1);ok(z,[(2720,1290),(2600,1330),(2330,1380)]);yaz(z,'düşük omuz',2720,560,140,1);ok(z,[(2700,650),(2550,720),(2360,860)]);kay(z,'s4a')
def a2():
    z=yeni(W,H,22);h=urun(z,SM,3,860,1250,420);urun(z,P7,3,610,1250,420+int(h*.93));bas(z,'siyah takım',980);z.logo(lg,2960,150,400,1.)
    for i,(c,n) in enumerate((((176,24,30),'kırmızı'),((150,124,92),'bronz'),((20,20,22),'siyah'))):z.boya(2050,560+i*320,420,210,c,4+i);yaz(z,n,2600,590+i*320,150)
    yaz(z,'altına düz\nsiyah eşofman',2050,1680,170,-2);ok(z,[(2030,1800),(1850,1830),(1640,1800)]);kay(z,'s4b')
def a3():
    z=yeni(H,W,23);bas(z,'nakış yakın',980);z.logo(lg,1930,150,400,1.);yaz(z,'zırh bronz, çiçekler kırmızı',230,2590,170,-1);yaz(z,'iplik yönü zırha göre',230,2850,170,-1);kay(z,'s4c');yapis('s4c',kirp(SM,3,(.27,.37,.77,.72),1980).crop((0,0,1980,1900)),250,560)
def a4():
    z=yeni(H,W,24);bas(z,'777 eşofman',1050);z.logo(lg,1930,150,400,1.);urun(z,P7,0,1180,1000,620);yaz(z,'777 nakışı',1750,1100,170,1);ok(z,[(1740,1220),(1600,1270),(1380,1240)]);yaz(z,'paçada ip',1760,1900,170,1);ok(z,[(1850,2090),(1790,2230),(1640,2320)]);kay(z,'s4d')
def b1():
    z=yeni(W,H,31);urun(z,HR,2,1230,1080,600);urun(z,HR,0,1230,2440,600);bas(z,'HrdStudios tişört',1580);z.logo(lg,2960,150,400,1.);yaz(z,'sırt',1010,1960,170,-1);yaz(z,'ön',2390,1960,170,-1);yaz(z,'baskı belde',2740,1890,140,2);ok(z,[(2900,1870),(2930,1700),(2760,1330)]);kay(z,'h4a')
def b2():
    z=yeni(W,H,32);bas(z,'beyazı',650);z.logo(lg,2960,150,400,1.)
    for i,(c,n) in enumerate((((190,40,46),'kırmızı'),((238,238,238),'beyaz'),((20,20,22),'siyah'))):z.boya(2050,560+i*320,420,210,c,14+i);yaz(z,n,2600,590+i*320,150)
    yaz(z,'aynı baskı,\niki renk kumaş',2050,1680,170,-2);kay(z,'h4b');A=np.array(Image.open('tex/h4b.png').convert('RGB')).astype('f4');c=np.array(kirp(HR,4,(.0,.17,1,.95),1560)).astype('f4');c=np.clip(c/np.median(c[:30].reshape(-1,3),0),0,1)**1.25;y,x=520,330;h=min(c.shape[0],A.shape[0]-y);A[y:y+h,x:x+1560]*=c[:h];Image.fromarray(np.uint8(A)).save('tex/h4b.png')
def b3():
    z=yeni(H,W,33);bas(z,'sırt baskısı',1000);z.logo(lg,1930,150,400,1.);yaz(z,'yazı kontürlü',230,2150,180,-1);yaz(z,'altında küçük metin',230,2420,180,-1);yaz(z,'en altta 1991',230,2690,180,-1);kay(z,'h4c');yapis('h4c',kirp(HR,2,(.20,.235,.80,.50),1980),250,600)
def b4():
    z=yeni(H,W,34);urun(z,FL,3,830,1080,1700);urun(z,HR,2,1250,1080,560);bas(z,'siyah takım',900);z.logo(lg,1930,150,400,1.);yaz(z,'bol paça\neşofman',1700,2450,170,1);ok(z,[(1690,2590),(1600,2620),(1480,2580)]);kay(z,'h4d')
if __name__=='__main__':
    T={'s':(a1,a2,a3,a4),'h':(b1,b2,b3,b4)}[sys.argv[1]];[f() for f in T]
    if sys.argv[1]=='s':tablet_('s4t','Samuray nakışlı double zip',SM,3,(.27,.38,.77,.72),'sırt nakışı, yakından')
    else:tablet_('h4t','HrdStudios baskılı tişört',HR,2,(.20,.235,.80,.56),'sırt baskısı, yakından')
    k=sys.argv[1];G=Image.new('RGB',(2010,1300),(90,90,90))
    for n,x,y,w in((k+'4a',0,0,660),(k+'4b',670,0,660),(k+'4t',1340,0,660),(k+'4c',0,480,560),(k+'4d',670,480,560)):q=Image.open(f'tex/{n}.png').convert('RGB');q=q.resize((w,int(q.height*w/q.width)),3);G.paste(q,(x,y))
    G.save(f'plc_{k}.jpg')
