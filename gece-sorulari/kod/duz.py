import json,subprocess,os,re,collections,time
from concurrent.futures import ThreadPoolExecutor as T
import numpy as np
from PIL import Image,ImageDraw,ImageFont
t0=time.time()
D=json.load(open('u.json'))
X=re.compile(r'crtz|(^|-)cr-|(^|-)p-nak|^rb-|^stl|2m|motorsport|amerikan|usa-flag|batman|bmw|kitty|stich|akatsuki|kolye|bileklik|kablo|mystery|formula|-la-|beanie|bere|cap|sapka|bardak|legends-club|supreme|liverpool')
rows=[]
for s,v in sorted(D.items()):
    if X.search(s): continue
    r=[(s,k,a[0],a[1][:9]) for k,a in v.get('renk',{}).items() if a[0]>0 and a[1]]
    if len(r)>1: rows+=r
ims={x for r in rows for x in r[3]}; print(len(ims))
def g(im):
    f=f'k2/{im}.webp'
    if not os.path.exists(f): subprocess.run(['curl','-s','-m','12','-o',f,f'https://cdn.myikas.com/images/4887cc85-9c1f-4bd9-af8a-241434f6bd09/{im}/image_180.webp'])
    try:
        A=np.asarray(Image.open(f).convert('RGB')).astype(int); h,w=A.shape[:2]
        e=np.concatenate([A[:3].reshape(-1,3),A[-3:].reshape(-1,3),A[:,:3].reshape(-1,3),A[:,-3:].reshape(-1,3)])
        m=np.median(e,0); return im,bool((np.abs(e-m).max(1)<14).mean()>.97 and m.min()>200)
    except Exception: return im,False
with T(32) as p: F=dict(p.map(g,sorted(ims)))
json.dump(F,open('duz.json','w'))
G=collections.OrderedDict()
for s,k,n,i in rows:
    j=[q for q,x in enumerate(i) if F[x]]
    if j: G.setdefault(s,[]).append((k,n,[(q,i[q]) for q in j]))
G={s:v for s,v in G.items() if len(v)>1}; json.dump(G,open('G.json','w'),ensure_ascii=False)
print(len(G),time.time()-t0)
used={l['link'].rsplit('/',1)[1] for l in json.load(open('/home/user/zaee-pins/gece-sorulari/sira.json'))}
for s,v in G.items(): print('*' if s in used else ' ',s[:70],'|',' '.join(f'{k}:{n}/{[q for q,_ in i]}' for k,n,i in v))
