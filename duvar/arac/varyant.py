import sys,re,subprocess,json
J=json.load(open('web/J2.json'))
for p in sys.argv[1:]:
    s=[k for k in J if k.startswith(p)][0];r=subprocess.run(['curl','-sL','https://zaeegiyim.com.tr/'+s],capture_output=True,text=True).stdout
    m=re.search(r'__NEXT_DATA__"[^>]*>(.*?)</script>',r,re.S);d=json.loads(m[1]);out=[]
    def g(x):
        if isinstance(x,dict):
            if 'variants' in x and isinstance(x['variants'],list) and x['variants'] and 'stocks' in str(x['variants'][0])[:5000]:out.append(x)
            [g(v) for v in x.values()]
        elif isinstance(x,list):[g(v) for v in x]
    g(d);x=next((o for o in out if s in json.dumps(o.get('metaData') or o)[:20000000]),out[0]);R={}
    for v in x['variants']:
        n=[q.get('name') for q in v.get('variantValues',[])];c=sum(q['stockCount'] for q in v.get('stocks') or [] );im=[q.get('imageId') for q in v.get('images',[])][:1];R.setdefault(n[0] if n else '-',[0,set()]);R[n[0] if n else '-'][0]+=c
        R[n[0] if n else '-'][1]|={J[s].index(k) for k in range(0)} if 0 else {i for i,k in enumerate(J[s]) if im and im[0] and k.endswith(im[0])}
    print(s[:50],x.get('name','')[:40],{k:(a,sorted(b)) for k,(a,b) in R.items()})
