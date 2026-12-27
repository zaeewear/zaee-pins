"""python3 stok2.py URL... : ürün sayfasındaki asıl ürünün bedenleri, stoğu, fiyatı"""
import sys,re,json,urllib.request
def walk(o,p=''):
    if isinstance(o,dict):
        if isinstance(o.get('variants'),list) and 'name' in o: yield p,o
        for k,v in o.items(): yield from walk(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,p+'/%d'%i)
for u in sys.argv[1:]:
    h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode()
    d=json.loads(re.search(r'__NEXT_DATA__"[^>]*>(.*?)</script>',h,re.S).group(1)); slug=u.rstrip('/').split('/')[-1]
    for p,o in walk(d):
        if slug in json.dumps(o.get('metaData')or{})+json.dumps(o.get('href')or''):
            print(o['name'],p)
            for v in o['variants']:
                pr=v.get('price') or (v.get('prices')or[{}])[0]
                print('  ',[x.get('name') for x in v.get('variantValues',[])],'stok',v.get('stock') if v.get('stock') is not None else [s.get('stockCount') for s in v.get('stocks',[])],pr.get('sellPrice'),pr.get('discountPrice'))
            break
