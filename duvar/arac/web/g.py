import re,subprocess,sys,json,io
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
P="on-siparis-london-tasli-oversize-hoodie on-siparis-ful-tasli-oversize-premium-hoodie 2m-motive-tasli-oversize-zip-hoodie angel-pullu-oversize-zip-hoodie tasli-kanat-oversize-premium-tisort cherry-tasli-oversize-tisort cherry-kiss-tasli-oversize-tisort star-premium-beanie union-jack-desenli-premium-beanie premium-tasli-cuban-kolye kislik-nmt-tasli-baggy-esofman-alti kelebek-pullu-oversize-zip-hoodie star-oversize-premium-zipp-hoodie zs-tasli-oversize-double-zip-hoodie tribal-heart-tasli-oversize-tisort tasli-esofman-alti".split()
def c(u):return subprocess.run(['curl','-sL','--max-time','25',u],capture_output=True).stdout
h=c('https://zaeegiyim.com.tr/'+P[0]).decode();open('p0.html','w').write(h)
def go(p):
    h=c('https://zaeegiyim.com.tr/'+p).decode('utf8','ignore')
    u=[]
    for m in re.findall(r'cdn\.myikas\.com/images/([0-9a-f-]+/[0-9a-f-]+)/',h):
        if m not in u:u.append(m)
    r=[]
    for m in u[:9]:
        b=c(f'https://cdn.myikas.com/images/{m}/image_540.webp')
        try:r.append((m,Image.open(io.BytesIO(b)).convert('RGB')))
        except Exception as e:pass
    return p,r
R=list(T(8).map(go,P))
W=Image.new('RGB',(9*170,len(P)*215),'#777');d=ImageDraw.Draw(W);J={}
for j,(p,r) in enumerate(R):
    J[p]=[m for m,_ in r];d.text((4,j*215),p,fill='yellow')
    for i,(m,im) in enumerate(r):
        im.thumbnail((166,200));W.paste(im,(i*170,j*215+12))
json.dump(J,open('J.json','w'));W.save('../s3.png');print({k:len(v) for k,v in J.items()})
