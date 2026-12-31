import sys;PF=sys.argv[1];sys.argv=sys.argv[:1]
s=open('n6u.py').read();s=s[:s.index("foy('ZIP")].replace("tex/n6{n}","tex/"+PF+"{n}");exec(s)
X='ekose-oversize-ic';RD='r-drop-premium-keten';FL='flame-nakisli';EY='eye-of-horus';M2='2m-motive-tasli-oversize-zip';YD='yildiz-desenli';CH='cheetah';SA='star-arc';K6='2026/27';K7='KIŞ 26/27'
US='zaee-usa-flag';LO='on-siparis-london';FU='on-siparis-ful';KU='on-siparis-kamuflaj-uzun';KI='on-siparis-kirmizi-nakis';DA='on-siparis-dantel';ZE='zaee-edition-nakisli';SC='star-nakisli-premium-oversize-cropped';VN='vnm-nakisli-premium';TK='tasli-kanat-oversize';BZ='baskili-oversize-zipp-hoodie';RB='rb-nakisli';DD='desenli-oversize-triko-kazak'
if PF=='h6':A=[('TAŞLI',K6,[(US,8),(FU,2),(LO,2)],[('cherry-kiss',0),('cherry-tasli',0),('vnm-premium-tasli',2)],0,680,620),
('KAMUFLAJ',K6,[('zaee-camo-nakisli-oversize-premium',0),('zaee-camo-nakisli-oversize-double',2)],[(KU,0),(KI,3)],1,700,680),
('ZİP',K6,[(BZ,7),(BZ,5),('zs-tasli-oversize-double',0)],[(ZE,0),(SC,0),(VN,0)],2,660,640),
('EŞOFMAN',K6,[(FL,7),(EY,5),('dino-nakisli',6),(FL,4),(EY,4)],[('dino-nakisli',0),(FL,0),(EY,7),('dino-nakisli',5)],3,410,410),
('TRİKO',K6,[(DD,0),('graffiti-desenli',0),(YD,5)],[(RB,7),(RB,6),(RB,0)],4,680,660),
('BERE',K6,[('zstudio-premium-beanie',0),('star-premium-beanie',2),('zstudio-premium-beanie',3)],[('dis-desenli-premium-beanie',2),('dis-desenli-premium-beanie',3)],5,560,560)]
else:A=[('CROPPED',K7,[(ZE,0),(SC,0),(VN,0)],[(ZE,4),(SC,5),(VN,4)],0,680,680),
('PEMBE',K7,[(YD,5),('cherry-kiss',0),(M2,6)],[('zstudio-premium-beanie',3),(FL,7),('tribal-star',0)],1,620,480),
('SIRT',K7,[('samuray-nakisli-oversize-d',3),(DA,6),('desert-soul-premium-d',3)],[(TK,8),('hrdstudios',2),(M2,3)],2,660,640),
('LACİVERT',K7,[(SC,5),(FL,5),(EY,5)],[('dino-nakisli',5),(RD,5),(X,6)],3,430,400),
('KAHVE',K7,[(RB,6),(BZ,7)],[(RD,4),('cherry-tasli',0) if 0 else (X,5),('desenli-oversize-triko-hirka',0) if 0 else (KU,0)],4,740,560),
('BORDO',K7,[(RB,7),('dis-desenli-oversize-triko-kazak',3),(X,4)],[(FL,6),('dino-nakisli',6),(EY,6)],5,620,420)]
from multiprocessing import Pool
def g(i):return foy(*A[i])
with Pool(2) as p:p.map(g,range(6))
O=Image.new('RGB',(2110,1000))
for i in range(6):q=Image.open(f'tex/{PF}{i}.png').convert('RGB').resize((700,495),3);O.paste(q,(i%3*705,i//3*500))
O.save(PF+'_k.jpg')
