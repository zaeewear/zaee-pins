"""python3 indir.py <urun-slug> <bos-klasor>  -> src/NN.webp, sheet-<renk>.jpg, urun.json (renk, stok, kareler)"""
import json,os,re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pg import get
slug,out=sys.argv[1:3];os.makedirs(out+'/src',exist_ok=True);os.makedirs(out+'/m',exist_ok=True)
o=get('https://zaeegiyim.com.tr/'+slug)['props']['pageProps']['pageSpecificData']
M='4887cc85-9c1f-4bd9-af8a-241434f6bd09';ids={};R={}
for v in o['variants']:
    vv=[x['name'] for x in v.get('variantValues') or []]
    c=vv[0] if len(vv)>1 or not vv else (vv[0] if not re.fullmatch(r'(X{0,3}[SL]|M|\d+|STD|Standart)',vv[0],re.I) else 'Tek renk')
    r=R.setdefault(c or 'Tek renk',{'stok':{},'kareler':[]});r['stok'][vv[-1] if vv else '-']=v['stock']
    for im in v['images']:
        if im.get('isVideo'): continue
        i=im['imageId'];ids.setdefault(i,f'{len(ids):02d}')
        if ids[i] not in r['kareler']: r['kareler'].append(ids[i])
def dl(a):
    i,n=a
    for s in('3840','2560','1920','1080'):
        f=f'{out}/src/{n}.webp'
        if subprocess.run(['curl','-s','-m','40','-o',f,'-w','%{http_code}',f'https://cdn.myikas.com/images/{M}/{i}/{s}/x.webp'],capture_output=True,text=True).stdout=='200': return
    print('inmedi',n)
with ThreadPoolExecutor(6) as e: list(e.map(dl,ids.items()))
def th(n):
    i=Image.open(f'{out}/src/{n}.webp').convert('RGB').resize((400,560));ImageDraw.Draw(i).text((8,8),n,fill='red',font_size=40);return i
for c,r in R.items():
    k=[n for n in r['kareler'] if os.path.exists(f'{out}/src/{n}.webp') and os.path.getsize(f'{out}/src/{n}.webp')];s=Image.new('RGB',(1600,560*((len(k)+3)//4)),'white')
    for q,n in enumerate(k): s.paste(th(n),(q%4*400,q//4*560))
    s.save(f"{out}/sheet-{c.replace(' ','-').replace('/','-')}.jpg")
json.dump({'ad':o['name'],'aciklama':re.sub('<[^>]+>',' ',o.get('description') or ''),'renkler':R},open(out+'/urun.json','w'),ensure_ascii=False,indent=1)
print(o['name']);[print(c,r) for c,r in R.items()]
