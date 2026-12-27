import re,json,urllib.request,concurrent.futures as c,sys
u=re.findall(r'<loc>(https://zaeegiyim.com.tr/[^<]+)</loc>',open('products.xml').read())
u=[x for x in dict.fromkeys(u) if 'cdn' not in x]
def g(x):
  for _ in range(3):
    try:
      s=urllib.request.urlopen(urllib.request.Request(x,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read().decode()
      d=json.loads(re.search(r'__NEXT_DATA__[^>]*>(.*?)</script>',s,re.S)[1])['props']['pageProps']['pageSpecificData']
      r=[]
      for v in d['variants']:
        if v.get('deleted') or not v.get('isActive',True): continue
        p=v['prices'][0]
        r.append(dict(o=[(z.get('name') or z.get('value','')) if isinstance(z,dict) else str(z) for z in (v.get('variantValues') or v.get('variantValueIds') or [])],st=v['stock'],p=p['sellPrice'],dp=p.get('discountPrice'),im=[i['image']['id'] if i.get('image') else i['imageId'] for i in v['images'] if not i['isVideo']]))
      return dict(url=x,ad=d['name'],created=d.get('createdAt'),v=r)
    except Exception as e: er=e
  return dict(url=x,err=str(er))
with c.ThreadPoolExecutor(6) as p: R=list(p.map(g,u))
json.dump(R,open('kat.json','w'),ensure_ascii=False)
print(len(R),sum('err' in r for r in R))
