import sys,os
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
I=sys.argv[2:]
def g(i):os.path.exists(f'px/{i}.jpg') or os.system(f'curl -sf -m 25 -o px/{i}.jpg "https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w=500"')
list(T(8).map(g,I));O=Image.new('RGB',(2000,340*((len(I)-1)//8+1)),'white');d=ImageDraw.Draw(O)
for j,i in enumerate(I):
    try:q=Image.open(f'px/{i}.jpg').convert('RGB');q.thumbnail((245,320));O.paste(q,(j%8*250,j//8*340))
    except Exception:pass
    d.text((j%8*250,j//8*340+322),i,fill='red')
O.save(sys.argv[1])
