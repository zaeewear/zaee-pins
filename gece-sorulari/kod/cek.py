import re,json,subprocess
from concurrent.futures import ThreadPoolExecutor as T
def f(u):
    slug=u.rsplit('/',1)[-1]
    try:
        h=subprocess.run(['curl','-s','-m','25',u],capture_output=True,text=True).stdout
        d=json.loads(re.search(r'__NEXT_DATA__"[^>]*>(.*?)</script>',h,re.S).group(1)); b=[None,[]]
        def w(o):
            if isinstance(o,dict):
                if (o.get('metaData') or {}).get('slug')==slug and isinstance(o.get('variants'),list) and len(o['variants'])>len(b[1]): b[0],b[1]=o['name'],o['variants']
                for v in o.values(): w(v)
            elif isinstance(o,list):
                for v in o: w(v)
        w(d); R={}
        for v in b[1]:
            for x in v.get('variantValues',[]):
                n=x['name']
                if re.fullmatch(r'(XS|S|M|L|XL|XXL|2XL|3XL|STD|Standart.*|S/M|L/XL|M/L|\d+)',n,re.I): continue
                r=R.setdefault(n,[0,[]]); r[0]+=sum(s['stockCount'] for s in v.get('stocks',[]))
                if not r[1]: r[1]=[i.get('imageId') or i['id'] for i in v.get('images',[]) if not i.get('isVideo')]
        return slug,dict(ad=b[0],renk=R)
    except Exception as e: return slug,dict(hata=str(e)[:80])
U=open('s.txt').read().split()
with T(12) as p: D=dict(p.map(f,U))
json.dump(D,open('u.json','w'),ensure_ascii=False)
print(len(D),sum('hata' in v for v in D.values()))
for s,v in D.items():
    if 'renk' in v and len(v['renk'])>1: print(s[:70],'|',v['ad'],'|',' '.join(f'{k}:{a[0]}/{len(a[1])}' for k,a in v['renk'].items()))
