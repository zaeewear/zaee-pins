# python3 ara.py cikti.png slug slug ... : ürün görsellerini numaralı listeler, J.json'a ekler
import re,subprocess,sys,json,io,os
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def c(u):return subprocess.run(['curl','-sL','--max-time','25',u],capture_output=True).stdout
def go(p):
    h=c('https://zaeegiyim.com.tr/'+p).decode('utf8','ignore');u=[]
    t=re.search(r'<title>([^<]*)',h);t=t.group(1) if t else ''
    for m in re.findall(r'cdn\.myikas\.com/images/([0-9a-f-]+/[0-9a-f-]+)/',h):
        if m not in u:u.append(m)
    r=[]
    for m in u[:9]:
        try:r.append(Image.open(io.BytesIO(c(f'https://cdn.myikas.com/images/{m}/image_360.webp'))).convert('RGB'))
        except Exception:r.append(Image.new('RGB',(9,9)))
    return p,t,u[:9],r
P=sys.argv[2:];J=json.load(open('J.json'));R=list(T(10).map(go,P));n=len(P);cols=2
W=Image.new('RGB',(cols*9*112,(n+1)//2*150),'#777');d=ImageDraw.Draw(W)
for j,(p,t,u,r) in enumerate(R):
    J[p]=u;X=j%2*1008;Y=j//2*150;d.text((X+2,Y),p[:60],fill='yellow');print(p,'|',t)
    for i,im in enumerate(r):im.thumbnail((110,136));W.paste(im,(X+i*112,Y+12));d.text((X+i*112+2,Y+13),str(i),fill='red')
json.dump(J,open('J.json','w'));W.save(sys.argv[1])
