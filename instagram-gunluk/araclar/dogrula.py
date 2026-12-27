import json,re,sys,urllib.request
R=json.load(open('kat.json'))
for a in sys.argv[1:]:
  i,c=a.split(':');i=int(i)
  s=urllib.request.urlopen(urllib.request.Request(R[i]['url'],headers={'User-Agent':'Mozilla/5.0'})).read().decode()
  d=json.loads(re.search(r'__NEXT_DATA__[^>]*>(.*?)</script>',s,re.S)[1])['props']['pageProps']['pageSpecificData']
  r=[]
  for v in d['variants']:
    n=[(z.get('name') or '') for z in v.get('variantValues') or []]
    if c in n and not v.get('deleted') and v.get('isActive',True): p=v['prices'][0];r.append((n[-1] if n[0]==c else n[0],v['stock'],p['sellPrice'],p.get('discountPrice')))
  print(R[i]['url'],d['name'],r)
