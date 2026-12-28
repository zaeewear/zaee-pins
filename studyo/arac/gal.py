import re,sys,json,concurrent.futures as cf,subprocess,io
from PIL import Image,ImageDraw
S=sys.argv[1]; P=[p for p in json.load(open(S+'/site/p.json')) if p[2]]
ids=[1,22,33,44,46,48,73,78,88,101,102,120,126,148,161,171]
def get(u): return subprocess.run(['curl','-s','-m','40',u],capture_output=True).stdout
def page(i):
    t=get(P[i][0]).decode('utf8','ignore')
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):
        try:
            j=json.loads(m)
            if j.get('@type')=='Product': return i,j['name'],P[i][0],j['image'] if isinstance(j['image'],list) else [j['image']]
        except Exception: pass
    return i,'?',P[i][0],[]
with cf.ThreadPoolExecutor(5) as e: G=list(e.map(page,ids))
json.dump(G,open(S+'/site/g.json','w'),ensure_ascii=False)
def th(u):
    try: im=Image.open(io.BytesIO(get(u.replace('/1080/','/360/')))).convert('RGB'); im.thumbnail((190,250)); return im
    except Exception: return None
for part in range(2):
    g=G[part*8:part*8+8]; W=Image.new('RGB',(12*195,8*265),'white'); d=ImageDraw.Draw(W)
    with cf.ThreadPoolExecutor(12) as e:
        for r,x in enumerate(g):
            for c,im in enumerate(e.map(th,x[3][:12])):
                if im: W.paste(im,(c*195,r*265))
                d.text((c*195,r*265+252),f'{x[0]}-{c} {x[1][:22]}',fill='black')
    W.save(f'{S}/img/gal{part}.jpg')
for x in G: print(x[0],x[1],len(x[3]))
