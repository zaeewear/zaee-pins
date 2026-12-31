# Sayi 02 kapaklari. python3 kap02.py studyo | model
import sys,numpy as np,cv2,os
from PIL import Image,ImageDraw,ImageFont
logo=Image.open('w/logo_w.png').convert('RGBA').split()[3];logo=logo.crop(logo.getbbox());lw=1376;lh=round(lw*logo.height/logo.width);logo=logo.resize((lw,lh),3)
def F(sz,w):
    f=ImageFont.truetype('f/is.ttf',sz)
    try: ax=f.get_variation_axes();f.set_variation_by_axes([w if 'eight' in str(a.get('name')) else a['default'] for a in ax])
    except Exception: pass
    return f
def yazi(c,t,sub,col):
    d=ImageDraw.Draw(c);d.text((62,1872),t,font=F(112,500),fill=col,anchor='ls');d.text((64,1934),sub,font=F(38,400),fill=col,anchor='ls');d.text((1438,1934),'Kış 2026/27',font=F(38,400),fill=col,anchor='rs')
ST={'u5_0':('Alone','Şövalye nakışlı baggy eşofman','r'),'u61_0':('Geisha','Nakışlı baggy eşofman','r'),'u157_0':('Sakura Flow','Çiçek nakışlı baggy eşofman','r'),'u47_0':('Baskılı','Kaplan baskılı baggy eşofman','r'),'u217_0':('Dark Ronin','Deri aplikeli baggy eşofman','r'),'u78_0':('Japanese Script','Baskılı baggy eşofman','r')}
MD={'i324':('VNM','Nakışlı baggy eşofman',.5,.5),
'i27':('Sakura','Sırtta nakışlı ağaç',.5,.5),'i47':('Script','Yıkamalı oversize zip hoodie',.5,.5),'i58':('ZAEE Basics','Zip hoodie ve eşofman, dört renk',.5,.5),
'i72':('Motive 2M','Taşlı hoodie, siyah',.5,.5),'i80':('Kapüşon','Nakışlı hoodie, mürdüm ve gri',.5,.5),'i98':('Script','Yıkamalı zip hoodie',.5,.5),
'i118':('Godbless','Taş işlemeli hoodie, siyah',.5,.5),'i125':('Star','Be different yazılı triko kazak',.5,.5),'i129':('Beanie','Diş desenli premium bere',.5,.5),
'i134':('2M Motive','Taşlı oversize zip hoodie',.5,.5),'i141':('Dragon Phoenix','Nakışlı baggy eşofman',.5,.5),'i143':('Kürk','Bordo kürklü zip hoodie',.5,.5),
'i170':('Kürk','Pembe kürklü zip hoodie',.5,.5),'i185':('Kürk','Beyaz kürklü zip hoodie',.5,.5),'i193':('London','Taşlı oversize hoodie',.5,.5),
'i226':('Angel','Pullu hoodie, bordo',.5,.5),'i234':('Dantel','Dantel kanatlı hoodie',.5,.5),'i240':('Zaeestudio','Renge renk baskılı hoodie',.5,.5),
'i250':('Motive 2M','Taşlı hoodie, iki renk',.5,.5),'i251':('Motive 2M','Taşlı hoodie, mavi yıldız',.5,.5),'i437':('2M Motive','Taşlı oversize tişört',.5,.5),
'i428':('Phantom','Taşlı oversize tişört',.5,.5),'i454':('ZAEE','Nakışlı zip hoodie, pembe ve gri',.5,.5),'i463':('Dark Warrior','Nakışlı premium eşofman',.5,.5),
'i517':('ZAEE','Nakışlı baggy eşofman',.5,.5),'i527':('ZAEE','Nakışlı eşofman, pembe ve gri',.5,.5),'i426':('Motive','Taşlı oversize tişört',.5,.5),'i153':('Be Different','Uzun kollu tişört, siyah',.5,.5),'i498':('Denim','Yazılı kısa kollu gömlek',.5,.5)}
import json
MD={k:(*v,.5,1. if k=='u111_0' else 0.) for k,v in json.load(open('w/md8.json')).items()};AD=json.load(open('w/aday8.json'))
def SRC(k):
    im=Image.open(AD[k][0]).convert('RGB')
    if k in('u92_2','u222_0','u219_1','u160_2','u214_1','u148_2','u109_1','u63_1','u198_1','u124_1'):
        a=np.asarray(im);n=round(a.shape[0]*.75)-a.shape[1];l=max(n,0)//2;im=Image.fromarray(np.pad(a,((0,0),(l,max(n,0)-l),(0,0)),'reflect'))
    return im
if len(sys.argv)>2: MD={k:MD[k] for k in sys.argv[2:]}
if sys.argv[1]=='studyo':
    for k,(t,sub,al) in ST.items():
        im=(Image.open(f'n/m/{k}.jpg') if os.path.exists(f'n/m/{k}.jpg') and k not in('i193','i58') else SRC(k)).convert('RGB');top=62+lh-3;h=1790-top;w=round(im.width*h/im.height);a=np.asarray(im.resize((w,h),3)).astype('f')
        if k in('u5_0','u61_0','u157_0'):
            m=cv2.resize(np.load(f'd8/{k}_m.npy'),(w,h),interpolation=2)[...,None].clip(0,1);y=np.linspace(0,1,h)[:,None,None];T=np.float32([214,213,211])/255*(1.0+.05*y);a=a*(m+(1-m)*T)
        x0=1500-w if al=='r' else (1500-w)//2
        def kenar(col):  # kenar sutununun zemin rengi, dikeyde yumusak
            c=np.median(col,1);y=np.linspace(-1,1,h);ok=np.ones(h,bool)
            for _ in range(6):
                f=np.stack([np.polyval(np.polyfit(y[ok],c[ok,i],2),y) for i in range(3)],1);e=np.abs(c-f).max(1);ok=e<max(5,np.percentile(e[ok],85))
            if k not in('SK35','SK26'):
                bad=np.abs(c-np.median(c,0)).max(1)>26;ys=np.arange(h);g=np.stack([np.interp(ys,ys[~bad],c[~bad,i]) for i in range(3)],1);f=cv2.GaussianBlur(np.repeat(g[:,None],3,1).astype('f'),(0,0),50)[:,1]
            return f
        L,R=kenar(a[:,:14]),kenar(a[:,-14:]);C=np.zeros((2000,1500,3),'f');u=np.clip((np.arange(1500)-x0)/w,0,1)[None,:,None]
        yy=np.clip(np.arange(2000)-top,0,h-1);C[:]=L[yy][:,None]*(1-u)+R[yy][:,None]*u
        C+=np.random.default_rng(1).normal(0,1.1,C.shape)
        m=np.ones((h,w),'f');q=70;r=np.linspace(0,1,q)
        if x0>0: m[:,:q]*=r
        if x0+w<1500: m[:,-q:]*=r[::-1]
        m[-50:]*=np.linspace(1,0,50)[:,None];m[:]=m;s=C[top:top+h,x0:x0+w];C[top:top+h,x0:x0+w]=s*(1-m[...,None])+a*m[...,None]
        c=Image.fromarray(C.clip(0,255).astype('uint8'));c.paste((18,18,18),(62,62),logo);yazi(c,t,sub,(18,18,18));c.save(f'kap8/{k}.jpg',quality=93)
else:
    import onnxruntime as ort
    o=ort.SessionOptions();o.intra_op_num_threads=4;o.enable_cpu_mem_arena=False;o.enable_mem_pattern=False
    S=ort.InferenceSession('m/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx',o);nm=S.get_inputs()[0].name
    for k,(t,sub,px,py) in MD.items():
        if os.path.exists(f'kap8/{k}.jpg') and len(sys.argv)<3: continue
        i=(Image.open(f'n/m/{k}.jpg') if os.path.exists(f'n/m/{k}.jpg') and k not in('i193','i58') else SRC(k)).convert('RGB');s=max(1500/i.width,2000/i.height);i=i.resize((round(i.width*s),round(i.height*s)),3);x,y=int((i.width-1500)*px),int((i.height-2000)*py);i=i.crop((x,y,x+1500,y+2000));im=np.asarray(i)[...,::-1].copy();h,w=2000,1500
        z=cv2.cvtColor(cv2.resize(im,(1024,1024),interpolation=3),cv2.COLOR_BGR2RGB)/255.
        m=S.run(None,{nm:((z-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f')})[-1][0,0];m=1/(1+np.exp(-m)) if m.min()<-.01 or m.max()>1.01 else m
        cv2.imwrite(f'd8/{k}_o.png',im);np.save(f'd8/{k}.npy',m.astype('f'));m=cv2.ximgproc.guidedFilter(im.astype('f')/255,cv2.resize(m.astype('f'),(w,h),interpolation=2),6,1e-5);m=np.clip((m-.08)/.86,0,1)
        G=np.zeros((h,w),'f');G[62:62+lh,62:62+lw]=np.asarray(logo)/255.;g=cv2.cvtColor(im,6)[62:62+lh].astype('f');b=m[62:62+lh]<.2;c=18. if g[b].mean()>140 else 255.
        a=(G*(1-m))[...,None];o2=im*(1-a)+c*a;q=np.zeros((h,1,1),'f');q[-560:,0,0]=np.linspace(0,1,560)**1.25*.78;o2=o2*(1-q)
        p=Image.fromarray(o2.clip(0,255).astype('uint8')[...,::-1]);yazi(p,t,sub,'white');p.save(f'kap8/{k}.jpg',quality=93);print(k,'gorunen %.2f'%((G*(1-m)).sum()/G.sum()),flush=True)
