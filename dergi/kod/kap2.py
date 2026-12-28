import cv2,numpy as np,sys,os
from PIL import Image,ImageDraw,ImageFont
K=[l.split('|') for l in '''170|Dragon Phoenix|İki paçaya yayılan nakış
61|Camo|Kamuflaj baggy
128|NMT|Zaee Named Collective
76|ZAEE Detail|Mürdüm hoodie
180|Anatolia Rug|Kilim motifi nakış
96|Angel|Beyaz ve pembe
146|Shadow|Nakışlı takım
56|Japanese|Taşlı kışlık eşofman
178|Koi Fish|İki paçada tek havuz
124|Pano Desen|Pembe triko kazak
30|Star|Taşlı zip hoodie
82|Special Edition|Kürklü kapüşon
190|Dragon|Pagoda ve ejderha
74|ZAEE Detail|Siyah hoodie
22|Track Star|Şeritli baggy eşofman
114|Dantel|Dantel kanatlı hoodie
176|Alpine Eagle|Kartal ve dağlar
89|2M Motive|Taşlı yıldız
40|ZAEE|Nakışlı baggy eşofman
130|NMT|Kapüşonda nakış
194|Western Kovboy|Kovboy, kaktüs ve tilki
126|Pano Desen|Örgü triko kazak
71|Camo|Kamuflaj balon paça
98|Angel|Saks mavi
172|Silent Ocean|Yelkenli ve dalgalar
48|Script|El yazısı nakış
141|Revenge|Taşlı takım
210|Desert Soul|Sırtta deve nakışı
108|London|Taşlı bayrak
182|Desert Nomad|İki paçada bir kamp
53|Be Different|Oversize tişört
85|Special Edition|Kürklü zip hoodie
119|Dantel|Siyah hoodie
196|Sakura|Savrulan yapraklar
23|Track Star|Şeritli baggy eşofman
134|NMT|Nakışlı takım
184|Falling Angel|Işığın altında melekler
64|Camo|Zip ceket takım
148|Shadow|Altlı üstlü takım
99|Angel|Beş renk
198|Sakura Flow|Nakışlı eşofman
46|Script|Altın iplik nakış
192|Western Kovboy|Nakışlı eşofman
267|Zaeestudio|Bordo hoodie
188|Dragon 1994–2024|Nakışlı eşofman'''.split('\n')]
FR={170,172,176,178,180,182,184,188,190,194,196,198,56}
if __name__=='__main__':
    import onnxruntime as ort
    o=ort.SessionOptions();o.intra_op_num_threads=3;o.enable_cpu_mem_arena=False;o.enable_mem_pattern=False
    s=ort.InferenceSession('m/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx',o);nm=s.get_inputs()[0].name
    logo=Image.open('w/logo_w.png').convert('RGBA').split()[3];logo=logo.crop(logo.getbbox())
    def F(sz,w):
        f=ImageFont.truetype('f/is.ttf',sz)
        try:
            ax=f.get_variation_axes();f.set_variation_by_axes([w if 'eight' in str(a.get('name')) else a['default'] for a in ax])
        except Exception: pass
        return f
    for p,t,sub in K:
        if os.path.exists(f'kap/{int(p):03d}.jpg') and p!='223': continue
        im=cv2.imread(f'q/{int(p):03d}.png');h,w=im.shape[:2];z=1.045;W=int(w*z);im=cv2.resize(im,(W,int(h*z)),interpolation=cv2.INTER_LANCZOS4)[:h,(W-w)//2:(W-w)//2+w]
        mf=f'kap/m{p}.png' if int(p) not in FR else 'kap/bos.png'
        if not os.path.exists(mf):
            x=cv2.cvtColor(cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)/255.
            m=s.run(None,{nm:((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f')})[-1][0,0]
            m=1/(1+np.exp(-m)) if m.min()<-.01 or m.max()>1.01 else m
            m=cv2.resize(m.astype('f'),(w,h),interpolation=cv2.INTER_CUBIC);m=cv2.ximgproc.guidedFilter(im.astype('f')/255,m,6,1e-5);cv2.imwrite(mf,np.clip((m-.08)/.86,0,1)*255)
        m=cv2.imread(mf,0).astype('f')/255
        lw=1380;lh=round(lw*logo.height/logo.width);L=np.zeros((h,w),'f');y0=64;x0=(w-lw)//2;L[y0:y0+lh,x0:x0+lw]=np.asarray(logo.resize((lw,lh),3))/255.
        g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype('f');bgm=(m[y0:y0+lh]<.2);lum=g[y0:y0+lh][bgm].mean() if bgm.sum()>500 else 0
        c=np.array([18,18,18.]) if lum>140 else np.array([255,255,255.])
        M=0 if int(p) in FR else m
        a=(L*(1-M))[...,None];o2=im*(1-a)+c*a
        vis=(L*(1-M)).sum()/L.sum()
        pi=Image.fromarray(o2.clip(0,255).astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(pi)
        # alt yazi: zemini olc, gerekirse yumusak karartma
        b=np.asarray(pi.convert('L'))[h-330:h-50,60:w-60].astype('f');lb=b.mean()
        dark=lb<150 or b.std()>38 or p=='223'
        if dark:
            q=np.asarray(pi).astype('f');gr=np.zeros((h,1,1),'f');r=520;gr[h-r:,0,0]=(np.linspace(0,1,r)**1.6)*(.62 if lb>60 else .3);pi=Image.fromarray((q*(1-gr)).astype(np.uint8));d=ImageDraw.Draw(pi)
        col='white' if dark else (18,18,18)
        d.text((62,h-235),t,font=F(118,500),fill=col,anchor='ls') if False else None
        d.text((62,h-128),t,font=F(124,500),fill=col,anchor='ls');d.text((64,h-66),sub,font=F(38,400),fill=col,anchor='ls')
        d.text((w-62,h-66),'Sayı 01, Kış 2026/27',font=F(38,400),fill=col,anchor='rs')
        pi.save(f'kap/{int(p):03d}.jpg',quality=93);print(p,t,'logo gorunen %.2f'%vis,flush=True)
    o=Image.new('RGB',(12*165,4*224))
    for k,(p,_,_) in enumerate(K): o.paste(Image.open(f'kap/{int(p):03d}.jpg').resize((162,216)),(k%12*165,k//12*224))
    o.save('zk2.jpg')
