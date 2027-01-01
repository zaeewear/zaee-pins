import sys;PF=sys.argv[1];sys.argv=sys.argv[:1]
s=open('n6u.py').read();s=s[:s.index("foy('ZIP")].replace("tex/n6{n}","tex/"+PF+"{n}");s=s.replace('sira(ust,uw,640);sira(altr,aw,1500)','sira(ust,uw,640 if altr else 1000-int(uw*.12));sira(altr,aw,1345 if aw==545 else 1500)');exec(s)
X='ekose-oversize-ic';RD='r-drop-premium-keten';FL='flame-nakisli';EY='eye-of-horus';M2='2m-motive-tasli-oversize-zip';YD='yildiz-desenli';CH='cheetah';SA='star-arc';K6='2026/27';K7='KIŞ 26/27'
US='zaee-usa-flag';LO='on-siparis-london';FU='on-siparis-ful';KU='on-siparis-kamuflaj-uzun';KI='on-siparis-kirmizi-nakis';DA='on-siparis-dantel';ZE='zaee-edition-nakisli';SC='star-nakisli-premium-oversize-cropped';VN='vnm-nakisli-premium';TK='tasli-kanat-oversize';BZ='baskili-oversize-zipp-hoodie';RB='rb-nakisli';DD='desenli-oversize-triko-kazak'
from ps6 import *
if PF=='p6':A=[('FERMUARLI',K7,[(KZ,106),(SK,102),(KT,5)],[(KZ,107),(KZ,108),(YS,3)],0,640,590),
('CEKET',K7,[(LP,100),(VJ,106),(KD,104)],[(UP,100),(LP,102),(VJ,105)],1,640,590),
('TİŞÖRT',K7,[(SB,107),(VB,108),(SA,3)],[(DT,107),(VP,2),(SB,100)],2,640,600),
('TAŞLI',K7,[(M2,105),(M2,107)],[(VP,2),(TM,105)],3,720,640),
('EŞOFMAN',K7,[(TS,0),(DR,5),(CR,0),(GH,6),(DR,0)],[(CR,7),(GH,5),(DN,0),(CR,6),(DR,4)],4,410,410),
('TRİKO',K7,[(PT,102),(SS,105)],[],5,900,600)]
else:A=[('KIRMIZI',K6,[(M2,107),(SA,3),(KD,104)],[(GH,6),(CR,6),(DR,6)],0,510,545),
('MAVİ',K6,[(KZ,107),(KZ,108)],[(GH,5),(DR,5),(CR,5)],1,510,545),
('SİYAH BEYAZ',K6,[(PT,102),(SS,105),(KT,5)],[(DT,100),(SB,106),(SB,100)],2,620,590),
('GRİ',K6,[(SK,102),(KZ,105),(VJ,100)],[(CR,0),(DN,0),(DR,4)],3,510,545),
('PEMBE',K6,[],[],4,620,500),
('TOPRAK',K6,[(CB,103),(LP,100),(VJ,106)],[],5,780,600)]
if PF!='p6':A[4]=('PEMBE',K6,[(TS,0),(CR,7),(DN,7),(DR,7)],[],4,640,600)
from multiprocessing import Pool
def g(i):return foy(*A[i])
with Pool(2) as p:p.map(g,range(6))
O=Image.new('RGB',(2110,1000))
for i in range(6):q=Image.open(f'tex/{PF}{i}.png').convert('RGB').resize((700,495),3);O.paste(q,(i%3*705,i//3*500))
O.save(PF+'_k.jpg')
