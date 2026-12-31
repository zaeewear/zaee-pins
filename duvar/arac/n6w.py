import sys;PF=sys.argv[1];sys.argv=sys.argv[:1]
s=open('n6u.py').read();s=s[:s.index("foy('ZIP")].replace("tex/n6{n}","tex/"+PF+"{n}");exec(s)
X='ekose-oversize-ic';RD='r-drop-premium-keten';FL='flame-nakisli';EY='eye-of-horus';M2='2m-motive-tasli-oversize-zip';YD='yildiz-desenli';CH='cheetah';SA='star-arc';K6='2026/27';K7='KIŞ 26/27'
if PF=='b6':A=[('TİŞÖRT',K6,[('cherry-kiss',0),(SA,3),('cherry-tasli',0),('tribal-heart',0),('cherry-kiss',3)],[(CH,0),('hrdstudios',2),(SA,0),(CH,3),('tribal-heart',3)],0,560,560),
('ŞORT',K6,[(RD,0),(RD,3),(RD,4)],[(RD,5),(RD,2)],1,620,620),
('GÖMLEK',K6,[(X,0),(X,4),(X,5)],[(X,6),(X,3)],2,720,720),
('TRİKO',K7,[(YD,5),(YD,0),('graffiti-desenli',0),(YD,3)],[('dis-desenli-oversize-triko-kazak',3),('vintage-grafik-desenli',4),('dis-desenli-oversize-triko-kazak',4)],3,660,680),
('AKSESUAR',K6,[('canta',3),('star-baskili-cross',0),('canta',2)],[('zaee-parfume',0),('zaee-parfume',2),('zaee-parfume',3),('zaee-parfume',4)],4,600,430),
('EŞOFMAN',K7,[(FL,6),(EY,5),('tribal-star',0),(FL,4),(EY,4)],[('777-premium',0),('ghost-nakisli',4),(FL,5),(EY,6)],5,410,410)]
else:A=[('NAKIŞ',K7,[('samuray-nakisli-oversize-d',3),('desert-soul-premium-d',3),('zs-sirt-baskili',0)],[('desert-soul-premium-d',2),('premium-kontrast-dikis',0) if 0 else ('yikamali-script',3)],0,700,700),
('YILDIZ',K7,[(M2,2),(M2,3),(M2,4),(M2,6),(M2,7)],[(SA,0),(SA,3),('star-premium-beanie',0),('star-premium-beanie',4)],1,600,520),
('BERE',K7,[('zstudio-premium-beanie',0),('star-premium-beanie',2),('zstudio-premium-beanie',3)],[('dis-desenli-premium-beanie',2),('dis-desenli-premium-beanie',3)],2,560,560),
('KIRMIZI',K7,[('cherry-tasli',0),('tribal-heart',0),('hrdstudios',2)],[(FL,6),(X,4),(EY,6)],3,600,470),
('GRİ',K7,[(X,0),('desert-soul-premium-d',2),('yikamali-script',3)],[('ghost-nakisli',4),(FL,4),('dumbbell',4),('dino-nakisli',0)],4,640,410),
('SİYAH',K7,[('zs-tasli-oversize-double',0),('graffiti-desenli',0),(M2,2)],[('777-premium',0),(EY,4),('dragon-nakisli-ayarlanabilir-paca-premium',0),('ghost-nakisli',0)],5,640,410)]
from multiprocessing import Pool
def g(i):return foy(*A[i])
with Pool(3) as p:p.map(g,range(6))
O=Image.new('RGB',(2110,1000))
for i in range(6):q=Image.open(f'tex/{PF}{i}.png').convert('RGB').resize((700,495),3);O.paste(q,(i%3*705,i//3*500))
O.save(PF+'_k.jpg')
