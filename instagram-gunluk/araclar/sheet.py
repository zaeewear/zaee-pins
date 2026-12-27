import json,sys,io,urllib.request,concurrent.futures as c
from PIL import Image,ImageDraw
R=json.load(open('kat.json'));B='https://cdn.myikas.com/images/4887cc85-9c1f-4bd9-af8a-241434f6bd09/%s/%d/image.webp'
S={'XS','S','M','L','XL','XXL','2XL','3XL'}
def get(i,w):
  q=urllib.request.Request(B%(i,w),headers={'User-Agent':'Mozilla/5.0'});return Image.open(io.BytesIO(urllib.request.urlopen(q,timeout=30).read())).convert('RGB')
if __name__=='__main__':
  rows=[]
  for i in map(int,sys.argv[2:]):
    seen={}
    for v in R[i]['v']:
      k=' '.join(o for o in v['o'] if o.upper() not in S and not o.isdigit())
      if v['st']>0:
        seen.setdefault(k,[v['im'],0]);seen[k][1]+=1
    ks=[k for k in seen if seen[k][1]>=3]
    items=[(k,n,im) for k in ks[:3] for n,im in enumerate(seen[k][0][:9 if len(ks)==1 else 6 if len(ks)==2 else 4])][:12]
    rows.append((i,items))
  ids=[(im) for _,it in rows for _,_,im in it]
  def f(i):
    try:return get(i,360)
    except Exception as e:return Image.new('RGB',(200,280),'red')
  with c.ThreadPoolExecutor(12) as p: P=dict(zip(ids,p.map(f,ids)))
  W=Image.new('RGB',(12*165,len(rows)*245),'white');d=ImageDraw.Draw(W)
  for y,(i,it) in enumerate(rows):
    for x,(k,n,im) in enumerate(it):
      a=P[im].copy();a.thumbnail((160,222));W.paste(a,(x*165,y*245+20));d.text((x*165,y*245+4),f'{i} {k[:12]} {n}',fill='black')
  W.save(sys.argv[1])
