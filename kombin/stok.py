"""python3 stok.py [no]  Kombindeki her parcanin sitedeki guncel stogu (renk toplami). Tukenen varsa TUKENDI yazar."""
import json,re,subprocess,sys,os
J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sira.json')))
for o in J:
    if (sys.argv[1:] and o['no']!=int(sys.argv[1])) or (not sys.argv[1:] and o['durum']!='bekliyor'):continue
    for x in [o['ust'],o['alt']]+o['aks']:
        h=subprocess.run(['curl','-s','-m','40','-A','Mozilla/5.0','https://zaeegiyim.com.tr/'+x['slug']],capture_output=True,text=True).stdout
        m=re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>',h,re.S)
        if not m:print(o['no'],x['ad'],x['renk'],'SAYFA OKUNAMADI');continue
        V=json.loads(m.group(1))['props']['pageProps']['pageSpecificData']['variants']
        s=sum(max(v['stock'] or 0,0) for v in V if ([a['name'] for a in v.get('variantValues') or []] or [''])[0]==x['renk'])
        print(o['no'],x['ad'].strip(),'|',x['renk'],'|',s,'' if s else 'TUKENDI')
