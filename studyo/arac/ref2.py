import re,sys,json,concurrent.futures as cf,subprocess,io,os
from PIL import Image,ImageDraw
S=sys.argv[1]
A=[json.loads(l) for l in open(S+'/site/all.jsonl')]
A=[a for a in A if a['n'] and a.get('stock')]
tr=str.maketrans('ıİşŞğĞüÜöÖçÇéÉÀà','iissgguuoocceeaa')
low=lambda s:s.translate(tr).lower()
skip=r'kombin|mystery|bileklik|kolye|parfum|canta|crossbody|mug|gozluk|bracelet|chain|koruyucu|tutucu|bow bile|beanie'
brand=r'\bhonda|supra|groot|hello kitty|kitty|mickey|camo mask|aprilia|syncl?\b|couture club|manchester|akatsuki|kawasaki|yamaha|ducati|batman|juventus|san andreas|milan nakis|hot wheels|venom|\bfcb|liverpool|tottenham|b\*pe|stich|crtz|\bcr \.|oysho|ferrari|\bf1\b|\brm nak|d\.tears|b\.p camo|hoodrich|weekend coll|unlke|unlike humans|bmw|napoli|chatgpt|heart logo|^p nakis|h\. star|^sp\. |^spr\.|spider tas detay|turkiye crest|brazil nak|formula|blue archive'
U=[];nb=[]
seen=set()
for a in A:
    l=low(a['n'])
    if l in seen or re.search(skip,l): continue
    seen.add(l)
    (nb if re.search(brand,l) else U).append(a)
print(len(U),'secilen',len(nb),'marka')
def get(u): return subprocess.run(['curl','-s','-m','40',u],capture_output=True).stdout
def f(x):
    i,a=x; p=f'{S}/ref2/{i:03d}.jpg'
    L=[]
    if not os.path.exists(p):
        for u in a['im'][:4]:
            try: y=Image.open(io.BytesIO(get(u))).convert('RGB'); L.append(y.resize((round(y.width*1000/y.height),1000),Image.LANCZOS))
            except Exception: pass
        if not L: return i,0
        W=Image.new('RGB',(sum(y.width for y in L)+16*(len(L)-1),1000),'white'); X=0
        for y in L: W.paste(y,(X,0)); X+=y.width+16
        W.save(p,quality=80,optimize=True)
    return i,1
json.dump(U,open(S+'/site/u.json','w'),ensure_ascii=False); json.dump([a['n'] for a in nb],open(S+'/site/nb.json','w'),ensure_ascii=False)
with cf.ThreadPoolExecutor(12) as e: bad=[r for r in e.map(f,enumerate(U)) if not r[1]]
print('eksik',bad)
for s in range(0,len(U),50):
    W=Image.new('RGB',(5*480,10*180),'white'); d=ImageDraw.Draw(W)
    for k,a in enumerate(U[s:s+50]):
        X,Y=k%5*480,k//5*180
        try: y=Image.open(f'{S}/ref2/{s+k:03d}.jpg'); y.thumbnail((470,164)); W.paste(y,(X,Y))
        except Exception: pass
        d.text((X,Y+166),f'{s+k} '+low(a['n'])[:60],fill='black')
    W.save(f'{S}/img/r{s//50}.jpg',quality=88)
