import json,subprocess,io,os,random
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import cv2
J=json.load(open('web/J.json'));os.makedirs('tex',exist_ok=True);os.makedirs('prod',exist_ok=True)
def get(p,i):
    f=f'prod/{p[:22]}-{i}.png'
    if not os.path.exists(f):
        b=subprocess.run(['curl','-sL',f'https://cdn.myikas.com/images/{J[p][i]}/image_1080.webp'],capture_output=True).stdout
        Image.open(io.BytesIO(b)).convert('RGB').save(f)
    return Image.open(f)
def cut(p,i):
    a=np.array(get(p,i));h,w=a.shape[:2]
    m=np.zeros((h+2,w+2),np.uint8);b=a.copy()
    for s in [(2,2),(w-3,2),(2,h-3),(w-3,h-3),(w//2,2),(2,h//2),(w-3,h//2)]:
        cv2.floodFill(b,m,s,(255,)*3,(2,)*3,(2,)*3,4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    m=m[1:-1,1:-1]; fg=255-m
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(fg);k=1+st[1:,4].argmax()
    fg=np.uint8(l==k)*255;fg=cv2.erode(fg,np.ones((3,3)));fg=cv2.GaussianBlur(fg,(0,0),.8)
    im=Image.fromarray(np.dstack([a,fg]));return im.crop(Image.fromarray(fg).point(lambda v:255*(v>40)).getbbox())
def mul(p,i):
    a=np.array(get(p,i)).astype('f4');bg=np.median(np.concatenate([a[:8].reshape(-1,3),a[-8:].reshape(-1,3)]),0)
    a=(a/np.maximum(bg-3,1)*255).clip(0,255);m=np.uint8(a.min(2)<247)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));ys,xs=np.where(m>0)
    q=a[ys.min():ys.max()+1,xs.min():xs.max()+1]/255*np.array([250,249,246])
    return Image.fromarray(q.astype(np.uint8)).convert('RGBA')
def pick(p,i):return cut(p,i) if p.startswith('kislik') else mul(p,i)
def F(n,s,w=None):
    f=ImageFont.truetype(f'fonts/{n}',s)
    if w:f.set_variation_by_axes([w])
    return f
lg=get('on-siparis-london-tasli-oversize-hoodie',1).convert('L');lb=lg.point(lambda v:255*(v<128)).getbbox();LOGO=lg.crop(lb)
def logo(im,x,y,w):
    l=LOGO.resize((w,int(w*LOGO.height/LOGO.width)),Image.LANCZOS);im.paste((18,18,18),(x,y),l.point(lambda v:255-v))
W,H=1782,1260;K=(28,28,30)
def fit(im,p,box):
    x0,y0,x1,y1=box;s=min((x1-x0)/p.width,(y1-y0)/p.height);q=p.resize((int(p.width*s),int(p.height*s)),Image.LANCZOS)
    im.paste(q,((x0+x1-q.width)//2,(y0+y1-q.height)//2),q)
def sheet(fn,name,bul,prods,hand=None,full=False):
    im=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(im)
    logo(im,70,78,230)
    d.text((410,66),name,font=F('Jost.ttf',50,600),fill=K);d.text((1560,72),'FW 26',font=F('Jost.ttf',38,500),fill=K)
    d.line((60,160,W-60,160),fill=K,width=3);d.line((365,50,365,160),fill=K,width=3);d.line((1510,50,1510,160),fill=K,width=3)
    x0=70
    if not full:
        x0=560;d.line((540,160,540,H-60),fill=K,width=3)
        for i,t in enumerate(bul):d.text((74,205+i*52),'-  '+t,font=F('Jost.ttf',38,450),fill=K)
        if hand:
            for i,t in enumerate(hand.split('\n')):
                l=Image.new('L',(460,110),0);ImageDraw.Draw(l).text((8,4),t,font=F('Caveat.ttf',66,600),fill=235)
                l=l.rotate(3.5,Image.BICUBIC);im.paste((25,40,110),(62,240+len(bul)*52+i*74),l)
    n=len(prods);cw=(W-60-x0)/n
    for i,(p,k) in enumerate(prods):fit(im,pick(p,k),(int(x0+i*cw+22),205,int(x0+(i+1)*cw-22),H-85))
    im.save(f'tex/{fn}.png')
L='on-siparis-london-tasli-oversize-hoodie';FT='on-siparis-ful-tasli-oversize-premium-hoodie';M='2m-motive-tasli-oversize-zip-hoodie';A='angel-pullu-oversize-zip-hoodie';KN='tasli-kanat-oversize-premium-tisort';C='cherry-tasli-oversize-tisort';CK='cherry-kiss-tasli-oversize-tisort';B='star-premium-beanie';U='union-jack-desenli-premium-beanie';CU='premium-tasli-cuban-kolye';N='kislik-nmt-tasli-baggy-esofman-alti';Z='zs-tasli-oversize-double-zip-hoodie'
sheet('s0','London Taşlı Hoodie',['oversize kalıp','taşlı bayrak','ön panel'],[(L,2)],'bayrak ortada')
sheet('s1','2M Motive Zip Hoodie',[],[(M,7),(M,0)],full=True)
sheet('s2','ZS Taşlı Double Zip',['oversize kalıp','çift fermuar','kavisli taş yazı'],[(Z,0)])
sheet('s3','Cherry Taşlı Tişört',['oversize kalıp','renkli taş'],[(C,3)],'kırmızı + yeşil')
sheet('s4','Angel Pullu Zip Hoodie',[],[(A,4),(A,3)],full=True)
sheet('s5','NMT Taşlı Baggy',['baggy kalıp','ayarlanabilir paça','yan bacak taş yazı'],[(N,3)],'bordo tamam')
sheet('s6','Full Taşlı Hoodie',['oversize kalıp','dağınık taş','kol + gövde'],[(FT,2)])
sheet('s7','Taşlı Kanat Tişört',[],[(KN,7),(KN,8)],full=True)
sheet('s8','Cherry Kiss Tişört',['oversize kalıp','renkli taş'],[(CK,0)])
def small(fn,prods,wh,grid):
    im=Image.new('RGB',wh,(250,249,246));c,r=grid
    logo(im,60,60,190);d=ImageDraw.Draw(im);d.text((wh[0]-190,50),'FW 26',font=F('Jost.ttf',38,500),fill=K);d.line((50,130,wh[0]-50,130),fill=K,width=3)
    for i,(p,k) in enumerate(prods):
        x=i%c;y=i//c;cw=(wh[0]-80)/c;ch=(wh[1]-200)/r
        fit(im,pick(p,k),(int(40+x*cw+25),int(160+y*ch+20),int(40+(x+1)*cw-25),int(160+(y+1)*ch-20)))
    im.save(f'tex/{fn}.png')
small('b0',[(B,5),(B,6),(B,8),(B,7)],(1260,1080),(2,2))
small('b1',[(CU,4)],(960,1080),(1,1))
small('b2',[(U,4),(U,5)],(1260,1080),(2,1))
# photo print
g=get(L,3);g.save('tex/photo.png');get(L,5).save('tex/close.png')
def tape(fn,t,w,h=150):
    rng=np.random.default_rng(len(t)+w);a=np.zeros((h,w,4),np.uint8)
    base=np.array([222,205,142])+cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),7)[...,None]*60+cv2.resize(rng.normal(0,5,(h,w//14)).astype('f4'),(w,h))[...,None]
    a[...,:3]=base.clip(0,255);a[...,3]=255
    for s in (0,1):
        e=cv2.GaussianBlur(np.cumsum(rng.normal(0,2.2,h)).astype('f4')[None],(0,0),1.2)[0];e=e-e.min()+4
        for y in range(h):
            if s:a[y,w-int(e[y]):,3]=0
            else:a[y,:int(e[y]),3]=0
    im=Image.fromarray(a)
    if t:
        l=Image.new('L',(w,h),0);dd=ImageDraw.Draw(l);f=F('CaveatBrush.ttf',112);b=dd.textbbox((0,0),t,font=f)
        dd.text(((w-b[2]+b[0])//2-b[0],(h-b[3]+b[1])//2-b[1]),t,font=f,fill=240);l=l.rotate(.8,Image.BICUBIC);al=im.getchannel('A');im.paste((22,20,24),(0,0),l);im.putalpha(al)
    im.save(f'tex/{fn}.png')
tape('t0','TAŞLAR',620);tape('t1','TAŞ TESTİ',760);tape('t2','KUMAŞ',560);tape('t3','',330,130);tape('t4','',300,130);tape('t5','RENKLER',760)
# swatch cloth w/ frayed edge
def cloth(fn,col,seed,w=420,h=520,mel=0):
    r=np.random.default_rng(seed);yy,xx=np.mgrid[:h,:w]
    k=np.sin(xx*2*np.pi/6)*np.cos((yy+np.abs((xx%6)-3)*1.4)*2*np.pi/6)
    n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),1.1)*3
    big=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),30)*30
    v=1+.10*k+.10*n+.08*big;a=np.array(col)[None,None]*v[...,None]
    if mel:a+=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),1.5,sigmaY=.6)[...,None]*mel
    al=np.full((h,w),255,np.uint8)
    def ed(n):
        e=cv2.GaussianBlur(np.cumsum(r.normal(0,1,n)).astype('f4')[None],(0,0),8)[0];return (e-e.min()+3+r.random(n)**6*9).astype(int)
    for y,(p,q) in enumerate(zip(ed(h),ed(h))):al[y,:p]=0;al[y,w-q:]=0
    for x,(p,q) in enumerate(zip(ed(w),ed(w))):al[:p,x]=0;al[h-q:,x]=0
    Image.fromarray(np.dstack([a.clip(0,255).astype(np.uint8),al])).save(f'tex/{fn}.png')
for i,(c,m) in enumerate([((30,30,32),0),((150,150,152),45),((92,20,34),0),((32,42,72),0),((222,218,208),0),((74,72,76),25)]):cloth(f'c{i}',c,i,mel=m)
cloth('big',(27,27,29),9,900,900)
# kraft grid card
im=Image.new('RGB',(900,1240),(233,228,212));d=ImageDraw.Draw(im)
for x in range(60,900,24):d.line((x,150,x,1190),fill=(196,194,184))
for y in range(150,1200,24):d.line((60,y,890,y),fill=(196,194,184))
logo(im,70,60,190);d.text((640,40),'Kumaş',font=F('Caveat.ttf',78,600),fill=(25,40,110));im.save('tex/card.png')
fs=['s%d'%i for i in range(9)]+['b0','b1','b2'];T=Image.new('RGB',(4*450,3*330),'#777')
fs[:]=['s1','s3','b1','s0','b2','t0','t1','t2','t5','card','big','c1']
for i,f in enumerate(fs):
    m=Image.open(f'tex/{f}.png');m.thumbnail((440,320));T.paste(m,(i%4*450,i//4*330))
T.save('s4.png')
