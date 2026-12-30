import re,json,sys,urllib.request
from PIL import Image
S='/tmp/claude-0/s/897023815289/scratchpad/bere/'; g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})).read()
o=Image.new('RGB',(1800,560),'white'); x=0
for a in sys.argv[1:]:
  slug,c,n=a.split('|'); d=json.loads(re.search(r'__NEXT_DATA__"[^>]*>([\s\S]*?)</script>',g('https://zaeegiyim.com.tr/'+slug).decode())[1])['props']['pageProps']['pageSpecificData']
  if isinstance(d,str): d=json.loads(d)
  for v in d['variants']:
    if v['variantValues'][0]['name']==c:
      for i,m in enumerate(v['images'][:3]):
        open(f'{S}{n}{i}_3840.webp','wb').write(g('https://cdn.myikas.com/images/4887cc85-9c1f-4bd9-af8a-241434f6bd09/'+m['imageId']+'/image_3840.webp')); im=Image.open(f'{S}{n}{i}_3840.webp').convert('RGB'); print(n,i,im.size,m['imageId']); im.thumbnail((440,550)); o.paste(im,(x,0)); x+=450
o.save(S+'v.png')
