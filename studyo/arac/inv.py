import re,sys,json,collections,concurrent.futures as cf,subprocess,io
from PIL import Image,ImageDraw
S=sys.argv[1]
x=open(S+'/site/products.xml').read()
P=[(m[0],m[1],m[2]) for m in re.findall(r'<url><loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>(?:<image:image><image:loc>([^<]+))?',x)]
print(len(P),'urun; gorselsiz',sum(not p[2] for p in P))
cat=collections.Counter()
keys=['esofman','pantolon','jean','kot','hoodie','zip','sweat','tisort','t-shirt','triko','kazak','mont','ceket','sort','gomlek','elbise','bluz','crop','atlet','tayt','takim','cap','bere','ayakkabi','canta','corap']
for u,_,_ in P:
    cat[next((k for k in keys if k in u.lower()),'diger')]+=1
print(cat.most_common())
P.sort(key=lambda p:p[1],reverse=True)
json.dump(P,open(S+'/site/p.json','w'))
sel=[p for p in P if p[2]][:240]
def g(p):
    try:
        b=subprocess.run(['curl','-s','-m','25',p[2].replace('/1080/','/360/')],capture_output=True).stdout
        im=Image.open(io.BytesIO(b)).convert('RGB'); im.thumbnail((190,250)); return im
    except Exception: return None
with cf.ThreadPoolExecutor(12) as e: I=list(e.map(g,sel))
for s in range(0,240,60):
    W=Image.new('RGB',(12*195,5*265),'white'); d=ImageDraw.Draw(W)
    for i,im in enumerate(I[s:s+60]):
        X,Y=i%12*195,i//12*265
        if im: W.paste(im,(X,Y))
        d.text((X,Y+252),f'{s+i} '+sel[s+i][0].split('/')[-1][:28],fill='black')
    W.save(f'{S}/img/sheet{s//60}.jpg')
