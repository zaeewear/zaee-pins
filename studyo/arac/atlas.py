import sys,json
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
S=sys.argv[1]; A=json.load(open(S+'/page/urunler.json'))
def r(g):
    I=[Image.open(f"{S}/page/r/{o['i']}.jpg") for o in A[g*6:g*6+6]]
    W=Image.new('RGB',(max(x.width for x in I),1000*len(I)),'white')
    for k,x in enumerate(I): W.paste(x,(0,k*1000))
    W.save(f'{S}/pub/r/{g:02d}.jpg',quality=82,optimize=True); return [x.width for x in I]
def k(g):
    W=Image.new('RGB',(8*320,6*420),'#f3f3f1')
    for n,o in enumerate(A[g*48:g*48+48]):
        x=Image.open(f"{S}/page/k/{o['i']}.jpg"); x.thumbnail((320,420)); W.paste(x,(n%8*320+(320-x.width)//2,n//8*420+(420-x.height)//2))
    W.save(f'{S}/pub/k/{g}.jpg',quality=80,optimize=True)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e:
        w=sum(e.map(r,range((len(A)+5)//6)),[]); list(e.map(k,range((len(A)+47)//48)))
    for o,x in zip(A,w): o['w']=x
    open(S+'/pub/urunler.json','w').write('[\n'+',\n'.join(json.dumps(o,ensure_ascii=False) for o in A)+'\n]')
    h=open(S+'/page/index.html').read()
    def sub(a,b):
        global h; assert h.count(a)>=1,a; h=h.replace(a,b)
    sub(".pic img{width:100%;height:100%;object-fit:contain;display:block}",".pic i{display:block;height:100%;max-width:100%;aspect-ratio:320/420;margin:auto;background-size:800% 600%}")
    sub("const im=new Image;im.loading='lazy';im.alt='';im.src=`k/${o.i}.jpg`;","const im=document.createElement('i'),n=o.x%48;im.style.backgroundImage=`url(k/${o.x/48|0}.jpg)`;im.style.backgroundPosition=`${n%8/7*100}% ${(n/8|0)/5*100}%`;")
    sub("const open=o=>{cur=o;","""const cut=async o=>{const r=await fetch(`r/${String(o.x/6|0).padStart(2,'0')}.jpg`);if(!r.ok)throw Error('foto');const u=URL.createObjectURL(await r.blob()),im=new Image;im.src=u;await im.decode();const v=document.createElement('canvas');v.width=o.w;v.height=1000;v.getContext('2d').drawImage(im,0,o.x%6*1000,o.w,1000,0,0,o.w,1000);URL.revokeObjectURL(u);return new Promise((y,n)=>v.toBlob(b=>b?y(b):n(Error('foto')),'image/jpeg',.93))};
let shown='';
const open=o=>{cur=o;""")
    sub("$('di').src=`r/${o.i}.jpg`;","$('di').removeAttribute('src');cut(o).then(b=>{if(cur!==o)return;URL.revokeObjectURL(shown);$('di').src=shown=URL.createObjectURL(b)}).catch(()=>{});")
    sub("const r=await fetch(`r/${o.i}.jpg`);if(!r.ok)throw 0;await dl.save({filename:`zaee-${o.i}.jpg`,data:await r.blob()})","await dl.save({filename:`zaee-${o.i}.jpg`,data:await cut(o)})")
    sub("{A=j;","{A=j;A.forEach((o,x)=>o.x=x);")
    sub("ol li{max-width:36ch}","ol li{max-width:44ch}")
    open(S+'/pub/index.html','w').write(h)
