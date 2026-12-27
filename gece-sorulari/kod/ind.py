import json,subprocess,re,os,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
D=json.load(open('u.json')); X=re.compile(r'crtz|^cr-|^p-nak|^rb-|^stl|2m|motorsport|amerikan|revenge|usa-flag')
J=[]
for s,v in sorted(D.items()):
    if X.search(s): continue
    r={k:a for k,a in v['renk'].items() if a[0]>=3 and a[1]}
    if len(r)<2: continue
    for k,a in list(r.items())[:6]:
        for n,i in enumerate(a[1][:7]): J.append((s,k,n,i))
def g(j):
    s,k,n,i=j; f=f'k/{i}.webp'
    if not os.path.exists(f): subprocess.run(['curl','-s','-m','20','-o',f,f'https://cdn.myikas.com/images/4887cc85-9c1f-4bd9-af8a-241434f6bd09/{i}/image_360.webp'])
    I=cv2.imread(f)
    if I is None: return None
    h,w=I.shape[:2]; e=np.concatenate([I[:int(h*.05)].reshape(-1,3),I[:,:int(w*.05)].reshape(-1,3),I[:,-int(w*.05):].reshape(-1,3)]).astype(int)
    m=np.median(e,0); u=(np.abs(e-m).max(1)<14).mean()
    return (*j,float(u),float(m.min()),w,h)
with T(24) as p: R=[x for x in p.map(g,J) if x]
json.dump(R,open('r.json','w'),ensure_ascii=False); print(len(J),len(R),sum(r[4]>.9 for r in R))
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Regular.otf',11)
# her urun: temiz zeminli kareler
S={}
for r in R:
    if r[4]>.88: S.setdefault(r[0],[]).append(r)
c=[];
for s,l in S.items():
    if len({x[1] for x in l})<2: print('az',s); continue
    q={}
    for x in l: q.setdefault(x[1],[]).append(x)
    c.append((s,[y for k in q for y in q[k][:4]][:18]))
print(len(c)); json.dump(c,open('c.json','w'),ensure_ascii=False)
for p in range(0,len(c),8):
    A=Image.new('RGB',(18*110,8*165),'white'); d=ImageDraw.Draw(A)
    for i,(s,l) in enumerate(c[p:p+8]):
        d.text((2,i*165),f'{p+i} {s}',fill='red',font=F)
        for j,x in enumerate(l):
            A.paste(Image.open(f'k/{x[3]}.webp').convert('RGB').resize((108,135)),(j*110,i*165+14)); d.text((j*110,i*165+150),f'{x[1][:12]} {x[2]}',fill='black',font=F)
    A.save(f'c{p//8}.jpg',quality=88)
