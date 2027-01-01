import sys;PF=sys.argv[1];sys.argv=sys.argv[:1]
s=open('n6u.py').read();s=s[:s.index("foy('ZIP")].replace("tex/n6{n}","tex/"+PF+"{n}");exec(s)
X='ekose-oversize-ic';RD='r-drop-premium-keten';FL='flame-nakisli';EY='eye-of-horus';M2='2m-motive-tasli-oversize-zip';YD='yildiz-desenli';CH='cheetah';SA='star-arc';K6='2026/27';K7='KIŞ 26/27'
US='zaee-usa-flag';LO='on-siparis-london';FU='on-siparis-ful';KU='on-siparis-kamuflaj-uzun';KI='on-siparis-kirmizi-nakis';DA='on-siparis-dantel';ZE='zaee-edition-nakisli';SC='star-nakisli-premium-oversize-cropped';VN='vnm-nakisli-premium';TK='tasli-kanat-oversize';BZ='baskili-oversize-zipp-hoodie';RB='rb-nakisli';DD='desenli-oversize-triko-kazak'
from ps5 import *
if PF=='k6':A=[('YILDIZ',K7,[(AC,106),(AC,100),(AC,107)],[(TS,100),(SP,113),(VS,100)],0,660,600),
('TRİKO',K7,[(ST,100),(DP,105),(SG,104)],[(DP,106),(ST,106),(SG,100)],1,640,590),
('NAKIŞ',K7,[(SK,102),(GU,0),(AA,106)],[(SH,107),(SH,102),(SH,108)],2,620,570),
('EŞOFMAN',K7,[(FH,7),(S7,4),(CR,6),(F4,5),(DR,0)],[(CR,7),(S7,6),(FH,5),(DR,4),(N5,7)],3,410,410),
('SIRT',K7,[(LG,102),(LG,110),(L6,102)],[(AN,100),(KP,105),(CF,106)],4,640,600),
('SCUBA',K7,[(SC,100),(SC,105),(SC,106)],[(SC,107),(SC,108)],5,620,570)]
else:A=[('SİYAH',K6,[(SH,102),(KP,105),(IL,100)],[(AN,100),(LG,102),(TS,100)],0,650,590),
('GRİ',K6,[(KS,102),(SC,105)],[(FH,4),(S7,4),(DR,4)],1,720,440),
('BORDO',K6,[(SH,108),(SC,106),(ST,106)],[(DP,105),(SG,103),(S7,6)],2,600,430),
('LACİVERT',K6,[(AC,107),(SC,107)],[(SG,104),(DP,106),(F4,5)],3,620,440),
('KAHVE',K6,[(AC,106),(SC,108)],[(CF,106),(AA,106)],4,620,570),
('AÇIK',K6,[(IL,103),(LG,110)],[(VS,100),(L6,102)],5,700,600)]
from multiprocessing import Pool
def g(i):return foy(*A[i])
with Pool(2) as p:p.map(g,range(6))
O=Image.new('RGB',(2110,1000))
for i in range(6):q=Image.open(f'tex/{PF}{i}.png').convert('RGB').resize((700,495),3);O.paste(q,(i%3*705,i//3*500))
O.save(PF+'_k.jpg')
