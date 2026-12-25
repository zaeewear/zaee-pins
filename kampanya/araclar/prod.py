import json,re,subprocess
from pg import get,lists
d=get('https://zaeegiyim.com.tr/zaeegiyim-baggy-kumas-pantolon')
pp=d['props']['pageProps']; json.dump(pp,open('p0.json','w'))
found=[]
def w(o,p=''):
    if isinstance(o,dict):
        if 'variants' in o and 'name' in o and 'zaeegiyim-baggy-kumas-pantolon'==((o.get('metaData') or {}).get('slug')): found.append((p,o))
        for k,v in o.items(): w(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+f'[{i}]')
w(pp); print([f[0] for f in found]); o=found[0][1]
print(o['name'], re.sub('<[^>]+>',' ',o.get('description') or '')[:2500])
seen=[]
for v in o['variants']:
    print([x.get('name') if isinstance(x,dict) else x for x in (v.get('variantValues') or [])], {k:v[k] for k in v if k in('stocks','stock','isActive','sellIfOutOfStock','prices')}, len(v.get('images') or []))
    for im in v.get('images') or []:
        if im.get('id') not in [s['id'] for s in seen]: seen.append(im)
print(json.dumps(seen[:2])); print(len(seen)); json.dump(seen,open('imgs.json','w'))
