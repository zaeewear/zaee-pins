import re,sys,json,concurrent.futures as cf,subprocess,time
S=sys.argv[1]; P=[p for p in json.load(open(S+'/site/p.json')) if p[2]]
out=S+'/site/all.jsonl'
try: done={json.loads(l)['u'] for l in open(out)}
except Exception: done=set()
def f(p):
    u=p[0]
    t=subprocess.run(['curl','-s','--compressed','-m','40',u],capture_output=True).stdout.decode('utf8','ignore')
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):
        try: j=json.loads(m)
        except Exception: continue
        if j.get('@type') in('Product','ProductGroup'):
            im=j.get('image') or [p[2]]; im=im if isinstance(im,list) else [im]
            return dict(u=u,n=j['name'],im=im,cat=j.get('category'),d=(j.get('description') or '')[:400],stock='InStock' in json.dumps(j.get('offers','')),mod=p[1])
    return dict(u=u,n=None,im=[p[2]],mod=p[1],len=len(t))
o=open(out,'a'); t0=time.time(); n=0
with cf.ThreadPoolExecutor(6) as e:
    for r in e.map(f,[p for p in P if p[0] not in done]):
        o.write(json.dumps(r,ensure_ascii=False)+'\n'); o.flush(); n+=1
print('bitti',n,time.time()-t0)
