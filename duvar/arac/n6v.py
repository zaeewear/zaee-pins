s=open('n6u.py').read();s=s[:s.index("foy('ZIP")].replace("tex/n6{n}","tex/a6{n}");exec(s)
E='zaee-edition-nakisli-premium';V='vnm-nakisli-premium';B='star-premium-beanie';Zs='zstudio-premium-beanie';D='dis-desenli-premium-beanie'
A=[('CROPPED ZIP','KIŞ 26/27',[(E,0),(V,4),(Z,7),(V,0),(E,4)],[('444-nakisli',0),('95-nakisli',4),('tribal-star',0),('eye-of-horus',4),('creation-premium',0)],0,620,410),
('BERE','KIŞ 26/27',[(B,0),(Zs,0),(B,4),(Zs,2),(B,3)],[(D,2),(B,2),(Zs,3),(D,3)],1,560,560),
('KAMUFLAJ','KIŞ 26/27',[('zaee-camo-nakisli-oversize-premium',0),('on-siparis-kamuflaj-uzun',0),('zaee-camo-nakisli-oversize-double',2),('zaee-camo-nakisli-oversize-double',4),('on-siparis-kirmizi-nakis',3)],[('kamuflaj-desenli-oversize-zip-hoodie-ve-bol',0),('kamuflaj-serit',0),('kamuflaj-desenli-oversize-zip-hoodie-ve-bol',2)],2,640,325),
('TAŞLI','KIŞ 26/27',[('2m-motive-tasli-oversize-zip',3),('angel-pullu-oversize-zip',3),('2m-motive-tasli-oversize-zip',4),('zs-tasli-oversize-double',0),('2m-motive-tasli-oversize-zip',5)],[('cherry-tasli',0),('tribal-heart',0),('cherry-kiss',3),('vnm-premium-tasli',2),('cherry-tasli',3)],3,620,560),
('AKSESUAR','2026/27',[('canta',3),('star-baskili-cross',0),('canta',2)],[('zaee-parfume',0),('zaee-parfume',2),('zaee-parfume',3),('zaee-parfume',4)],4,560,460),
('TRİKO','KIŞ 26/27',[('vintage-grafik-desenli',5),('vintage-grafik-desenli',0),('vintage-grafik-desenli',3),('vintage-grafik-desenli',4)],[('yildiz-desenli',0),('graffiti-desenli',0),('yildiz-desenli',3),('yildiz-desenli',4)],5,720,680)]
from multiprocessing import Pool
f=lambda a:foy(*a)
def g(i):return foy(*A[i])
with Pool(3) as p:p.map(g,range(6))
O=Image.new('RGB',(2110,1000))
for i in range(6):q=Image.open(f'tex/a6{i}.png').convert('RGB').resize((700,495),3);O.paste(q,(i%3*705,i//3*500))
O.save('p1.jpg')
