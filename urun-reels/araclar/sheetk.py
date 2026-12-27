import json,io,urllib.request,sys,concurrent.futures as cf
from PIL import Image,ImageDraw
R=json.load(open('k/tara.json')); B='https://cdn.myikas.com/images/4887cc85-9c1f-4bd9-af8a-241434f6bd09/'
rows=[(i,c,q['im'][:7]) for i in map(int,sys.argv[2:]) for c,q in R[i][2].items() if q['n']>=3 and len(q['im'])>=2]
def d(k):
    try: return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(B+k+'/image_540.webp',headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read())).convert('RGB')
    except Exception as e: return Image.new('RGB',(200,260),(200,60,60))
with cf.ThreadPoolExecutor(12) as p: I=dict(zip([k for r in rows for k in r[2]],p.map(d,[k for r in rows for k in r[2]])))
n=len(rows); half=(n+1)//2; S=Image.new('RGB',(2*7*140+20,half*190),'white'); D=ImageDraw.Draw(S)
for j,(i,c,ks) in enumerate(rows):
    X=(j//half)*1000; Y=(j%half)*190; D.text((X+4,Y),f'{i} {c}',fill='red')
    for m,k in enumerate(ks): t=I[k].copy(); t.thumbnail((138,172)); S.paste(t,(X+m*140,Y+14))
S.save(sys.argv[1])
