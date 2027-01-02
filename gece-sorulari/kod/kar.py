# her kesim icin: solda kesim, sagda sitedeki orijinal fotograflar
from hik import *
import urllib.request,concurrent.futures as cf
from PIL import Image,ImageOps,ImageDraw
U='https://cdn.myikas.com/images/4887cc85-9c1f-4bd9-af8a-241434f6bd09/'
def g(i):
    p=f'or/{i}.webp'
    if not os.path.exists(p):
        try: open(p,'wb').write(urllib.request.urlopen(urllib.request.Request(U+i+'/image_540.webp',headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read())
        except Exception as e: print(i,e); return None
    return p
def satir(n,k,H=300):
    f=dosya(n,k); ims=L[n][1]['renk'][k]['img'] if k in L[n][1]['renk'] else []
    S=Image.new('RGB',(240*7,H+22),'white'); d=ImageDraw.Draw(S); d.text((4,4),f'{n} {sl(k)} {"GIYDIR" if f and "/gy/" in f else "kesim"} {sl(L[n][1]["ad"])[:60]}',fill='red')
    if f:
        a=Image.open(f).convert('RGBA'); bg=Image.new('RGBA',a.size,(215,215,215,255)); bg.alpha_composite(a); S.paste(ImageOps.contain(bg.convert('RGB'),(236,H)),(0,22))
    for j,i in enumerate(ims[:6]):
        p=g(i)
        if p: S.paste(ImageOps.contain(Image.open(p).convert('RGB'),(236,H)),(240*(j+1),22))
    return S
def sayfala(P,ad,s=4):
    with cf.ThreadPoolExecutor(12) as t: list(t.map(g,{i for n,k in P if k in L[n][1]['renk'] for i in L[n][1]['renk'][k]['img'][:6]}))
    for q in range(0,len(P),s):
        R=[satir(*x) for x in P[q:q+s]]; I=Image.new('RGB',(R[0].width,sum(r.height for r in R)),'white'); y=0
        for r in R: I.paste(r,(0,y)); y+=r.height
        I.save(f'kar/{ad}{q//s:02d}.jpg',quality=85)
if __name__=='__main__':
    ns=[15,27,28,46,51,52,77,81,104,106,112,113,125,131,135,136,137,138,140]
    sayfala([(n,renkler(n)[0]) for n in ns],'g')
