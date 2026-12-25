import json,re,sys,subprocess
def get(u):
    h=subprocess.run(['curl','-sL',u],capture_output=True,text=True).stdout
    m=re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>',h,re.S)
    return json.loads(m.group(1)) if m else None
def lists(d):
    for c in d['props']['pageProps'].get('propValues',[]):
        for k,v in c.get('propValues',{}).items():
            if isinstance(v,dict) and isinstance(v.get('data'),list) and 'sort' in v: yield v
if __name__=='__main__':
  for u in sys.argv[1:]:
    d=get(u)
    print('==',u)
    if not d: print('no data');continue
    for v in lists(d):
        print({k:v.get(k) for k in('count','page','limit','sort','type')})
        for p in v['data']: print('  ',p['name'],'|',p['metaData'].get('slug') if p.get('metaData') else '', '|',p['id'])
