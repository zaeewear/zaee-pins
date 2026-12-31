# ürün foto taraması: her ürünün ilk N fotoğrafı, küçük boy
import json,sys,subprocess,io,os
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
J=json.load(open('web/J2.json'));os.makedirs('kucuk',exist_ok=True);N=int(sys.argv[2]);S=sys.argv[3:]
def g(a):
    s,i=a;f=f'kucuk/{s[:80]}-{i}.jpg'
    if not os.path.exists(f):
        r=subprocess.run(['curl','-sL','--max-time','40',f'https://cdn.myikas.com/images/{J[s][i]}/image_540.webp'],capture_output=True).stdout
        try:Image.open(io.BytesIO(r)).convert('RGB').save(f)
        except Exception:return None
    return f
A=[(s,i) for s in S for i in range(min(N,len(J[s])))]
R=dict(zip(A,T(12).map(g,A)));c=190;h=240;O=Image.new('RGB',(N*c,len(S)*h),'white');d=ImageDraw.Draw(O)
for y,s in enumerate(S):
    for i in range(N):
        f=R.get((s,i))
        if f:q=Image.open(f);q.thumbnail((c,h-14));O.paste(q,(i*c,y*h+14))
    d.text((2,y*h+1),s[:70]+f' ({len(J[s])})',fill=(200,0,0))
O.save(sys.argv[1])
