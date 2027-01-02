import json,re,sys,os
sys.path.insert(0,'b1');import kurgu as K
d=json.load(open('igv.json'));B=K.B;yer={}
for x in K.C:
  for m in 'WV':
    for p in x[m]:
      f=p['src']['f'];g='/kw/'+f[1]+'.mp4' if isinstance(f,tuple) else f
      yer.setdefault(g,round(x['a']*B,1))
yer.setdefault('/rl/426.mp4',200*B)
up=[os.path.basename(g)[:-4] for g in yer if re.search(r'/(up\d?|kw)/',g)];ar=[os.path.basename(g) for g in yer if '/src/' in g]
sn=lambda t:f'{int(t//60)}:{int(t%60):02d}'
T=lambda P:'\n'.join(f'| {sn(t)} | {ad} |' for t,ad in P)
u=sorted((t,os.path.basename(g)[:-4]) for g,t in yer.items() if re.search(r'/(up\d?|kw)/',g))
a=sorted((t,os.path.basename(g)) for g,t in yer.items() if '/src/' in g)
r=sorted((t,d[int(re.search(r'rl/(\d+)',g)[1])]['permalink']) for g,t in yer.items() if '/rl/' in g)
f='/home/user/zaee-pins/marka-hikayesi/belgesel/KAYNAKLAR.md';s=open(f).read();i=s.index('## 1.');j=s.index('"Duvar" sahnesi')
bas=s[:i].split('\n\nHer çekim')[0].rstrip()+'\n\nHer çekim filmde bir kez kullanıldı; kanatlı ürün yalnız "Bir tasarım. Dört kişi." sahnesinde (1:39).\n\n'
s=bas+f'''## 1. Telefonundan gönderdiğin videolar ({len(u)} video; toplam 57 gönderdin)
| Saniye | Dosya |
|---|---|
{T(u)}

## 2. Arşivdeki kendi çekimlerimiz ({len(a)})
| Saniye | Dosya |
|---|---|
{T(a)}

## 3. @zaeewear Instagram Reels ({len(r)})
| Saniye | Reels |
|---|---|
{T(r)}

Kargo açan müşteriler: reel/DcyTmpMMKOD ve reel/DZ-2RZKuonw.
'''+s[j:]
open(f,'w').write(s);print(len(u),len(a),len(r),[x for x in yer if not re.search('/(up\d?|kw|src|rl)/',x)])
