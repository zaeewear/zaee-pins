import re,json,urllib.request,concurrent.futures as cf
s=open('products.xml').read()
L=[(m[0],m[1]) for m in re.findall(r'<loc>(https://zaeegiyim[^<]+)</loc><lastmod>([^<]+)<',s)]
BAD=('on-siparis',)
L=[u for u,_ in sorted(L,key=lambda x:x[1],reverse=True) if not any(b in u for b in BAD) and re.search('hoodie|sweat|tisort|kazak|zip|uzun-kollu',u)]
print(len(L))
def g(u):
    try:
        h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode()
        d=json.loads(re.search(r'__NEXT_DATA__"[^>]*>(.*?)</script>',h,re.S).group(1))['props']['pageProps']['pageSpecificData']
        if isinstance(d,str): d=json.loads(d)
        r={}
        for v in d['variants']:
            c=v['variantValues'][0]['name'] if v['variantValues'] else '-'
            st=v.get('stock') if v.get('stock') is not None else sum(x.get('stockCount') or 0 for x in v.get('stocks',[]))
            q=r.setdefault(c,{'n':0,'im':[]}); q['n']+=st>0
            for i in v.get('images',[]):
                k=i.get('imageId') or i.get('id')
                if k and not i.get('isVideo') and k not in q['im']: q['im'].append(k)
        return u,d['name'],r
    except Exception as e: return u,'HATA '+repr(e)[:80],{}
with cf.ThreadPoolExecutor(8) as p: R=list(p.map(g,L[:60]))
json.dump(R,open('k/tara.json','w'),ensure_ascii=False)
for i,(u,n,r) in enumerate(R): print(i,n,{c:(q['n'],len(q['im'])) for c,q in r.items() if q['n']>=3})
