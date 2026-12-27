"""python3 stok.py URL... : sayfanın KENDİ ürününün renk ve beden stoğu (tara.py ile aynı kaynak)"""
import sys,re,json,urllib.request
for u in sys.argv[1:]:
    h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode()
    d=json.loads(re.search(r'__NEXT_DATA__"[^>]*>(.*?)</script>',h,re.S).group(1))['props']['pageProps']['pageSpecificData']
    if isinstance(d,str): d=json.loads(d)
    slug=(d.get('metaData') or {}).get('slug'); print(d['name'],'| slug',slug,'' if slug in (None,u.rstrip('/').split('/')[-1]) else '!!! SLUG FARKLI'); r={}
    for v in d['variants']:
        n=[x.get('name') for x in v.get('variantValues',[])] or ['-']; st=v.get('stock') if v.get('stock') is not None else sum(x.get('stockCount') or 0 for x in v.get('stocks',[]))
        r.setdefault(n[0],[]).append(f"{'/'.join(n[1:]) or 'tek'}:{st}")
    for c,l in r.items(): print('  ',c,' '.join(l))
