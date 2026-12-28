import numpy as np,re
from PIL import Image,ImageDraw,ImageFont
K={l.split('|')[0]:l.split('|') for l in re.search(r"for l in '''(.*?)'''",open('kap2.py').read(),re.S).group(1).split('\n')}
logo=Image.open('w/logo_w.png').convert('RGBA').split()[3];logo=logo.crop(logo.getbbox());lw=1376;lh=round(lw*logo.height/logo.width);logo=logo.resize((lw,lh),3)
def F(sz,w):
    f=ImageFont.truetype('f/is.ttf',sz)
    try: ax=f.get_variation_axes();f.set_variation_by_axes([w if 'eight' in str(a.get('name')) else a['default'] for a in ax])
    except Exception: pass
    return f
import re as _r
S=dict((int(p),b) for _,p,b in _r.findall(r'<section class="pg (\w+)" id="p(\d+)">(.*?)</section>',open('w/index3.html').read(),_r.S))
P=[170,180,178,190,194,172,176,182,184,188,196];T=[]
for p in P:
    im=Image.open(_r.findall(r'\.\./(hx/[^")]+)',S[p])[0]).convert('RGB');print(im.size,end=' ');a=np.asarray(im).astype('f')
    bg=np.median(np.r_[a[a.shape[0]//5:a.shape[0]*3//4,5:40].reshape(-1,3),a[a.shape[0]//5:a.shape[0]*3//4,-40:-5].reshape(-1,3)],0)
    top=62+lh+46;h=1735-top;s=h/a.shape[0];w=round(a.shape[1]*s);im=Image.fromarray(a.astype('uint8')).resize((w,h),3)
    c=Image.new('RGB',(1500,2000),tuple(int(x) for x in bg));x0=(1500-w)//2
    # kenar gecisi
    m=np.ones((h,w),'f');k=60;r=np.linspace(0,1,k);m[:,:k]*=r;m[:,-k:]*=r[::-1];m[-6:]*=np.linspace(1,0,6)[:,None]
    c.paste(im,(x0,top),Image.fromarray((m*255).astype('uint8')))
    d=ImageDraw.Draw(c);c.paste((18,18,18),(62,62),logo);t,sub=K[str(p)][1:]
    d.text((62,1872),t,font=F(112,500),fill=(18,18,18),anchor='ls');d.text((64,1934),sub,font=F(38,400),fill=(18,18,18),anchor='ls');d.text((1438,1934),'Sayı 01, Kış 2026/27',font=F(38,400),fill=(18,18,18),anchor='rs')
    c.save(f'kap/{p:03d}.jpg',quality=93);T.append(c.resize((375,500)));print(p,bg)
o=Image.new('RGB',(6*380,2*505))
for i,c in enumerate(T): o.paste(c,(i%6*380,i//6*505))
o.save('za.jpg',quality=90)
