"""Hikaye uretici: metin.py + tema.py + urun kesimleri -> 1080x1920"""
import json,sys,os,random,html,cv2,numpy as np
from kes import sl
import tema,metin
from metin import PAL,M,D
B='/tmp/claude-0/s/470583492637/scratchpad/'; L=list(json.load(open(B+'kat/es.json')).items())
YON={97:96,110:109,33:23,22:21}; RM={(33,'Mavi'):'Saks Mavi'}
OZEL={97:['Siyah','Kırmızı','Pembe','Beyaz','Saks Mavi','Baby Blue'],22:['Gümüş Gri','Siyah','Lacivert'],99:['Pembe','Baby Blue','Mavi']}
def renkler(n): return OZEL.get(n) or list(L[n][1]['renk'])
BX={'Siyah / Beyaz':'#121214','Siyah':'#1c1c1e','Füme':'#7e8a92','Gri':'#2a2e3e','Lacivert':'#223256','Vıntage Lacivert':'#121e4a','Bebek Pembesi':'#f78cba','Pembe':'#f696b8','Koyu Kırmızı':'#a01420','Bordo':'#ac2636'}
def dosya(n,k):
    n2=YON.get(n,n); k2=RM.get((n,k),k)
    for f in (f'cut/{n2}_{sl(k2)}.png',f'gy/{n2}_{sl(k2)}.png'):
        if os.path.exists(B+f): return B+f
_c={}
def bilgi(f):
    if f not in _c:
        I=cv2.imread(f,-1); h,w=I.shape[:2]; a=I[...,3]>240; r=I[int(h*.3):int(h*.55)][a[int(h*.3):int(h*.55)]][:,:3]; q=(r//10).astype(int); u,ix,cn=np.unique(q[:,0]*900+q[:,1]*30+q[:,2],return_inverse=True,return_counts=True); m=np.median(r[ix.ravel()==cn.argmax()],0); _c[f]=(w,h,'#%02x%02x%02x'%tuple(int(v) for v in m[::-1]))
    return _c[f]
def logo(c,y,w=186): return f'<img src="{tema.tint(B+"st/logo-m.png",c,560)}" style="position:absolute;left:{540-w/2}px;top:{y}px;width:{w}px">'
def urun(f,x,y,w,ad,ink,ink2=None,num=None,dot=True):
    pw,ph,c=bilgi(f); h=w*ph/pw; c=BX.get(ad,c) if '/13_' in f else '#f2f1ee' if '61_beyaz' in f else c; t=html.escape(ad)
    s=f'<img src="file://{f}" style="position:absolute;left:{x-w/2:.0f}px;top:{y:.0f}px;width:{w:.0f}px;filter:drop-shadow(0 5px 6px rgba(20,14,10,.22)) drop-shadow(0 26px 30px rgba(20,14,10,.24))">'
    lb=f'<div style="position:absolute;left:{x-200:.0f}px;width:400px;top:{y+h+22:.0f}px;text-align:center;color:{ink};text-shadow:0 0 12px rgba(255,255,255,.7)">'+(f'<i style="display:inline-block;width:26px;height:26px;border-radius:50%;background:{c};box-shadow:0 0 0 3px #fff,0 2px 8px rgba(0,0,0,.25)"></i>' if dot else '')
    return s,lb+f'<div style="font:600 {28 if len(ad)<13 else 25}px Inter;letter-spacing:-.3px;margin-top:{10 if dot else 0}px">{(str(num)+". ") if num else ""}{t}</div></div>',h
def sayfa(bg,pal,govde,H=1920):
    c1,c2,ink=PAL[pal]; g=f"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .9 0'/%3E%3C/filter%3E%3Crect width='240' height='240' filter='url(%23n)'/%3E%3C/svg%3E"
    return f'<!doctype html><meta charset=utf8><style>@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf)}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{H}px;position:relative;overflow:hidden;--b2:{c2};background:radial-gradient(120% 75% at 50% 38%,{c1} 0%,{c1} 30%,{c2} 100%);font-family:Inter}}</style><body>{bg}<div style="position:absolute;inset:0;background:url(&quot;{g}&quot;);mix-blend-mode:overlay;opacity:.28"></div>{govde}'
def baslik(t,sub,ink,y,sz=96):
    a=t.split('|'); mx=max(map(len,a)); sz=min(sz,int(940/(mx*.535)))
    return f'<div style="position:absolute;left:0;width:1080px;top:{y}px;text-align:center;color:{ink}"><div style="font:700 {sz}px/{sz*1.03:.0f}px \'Inter Display\',Inter;letter-spacing:{-sz*.042:.1f}px">{"<br>".join(map(html.escape,a))}</div><div style="font:500 31px Inter;letter-spacing:-.3px;margin-top:20px;opacity:.78">{html.escape(sub)}</div></div>'
def dizi(it,ink,y0=660,y1=1310,num=None):
    n=len(it); w={1:470,2:455,3:356,4:292}[n]; gap={1:0,2:490,3:346,4:256}[n]; o1=o2=''; hs=[]
    for i,(f,ad) in enumerate(it): hs.append(w*bilgi(f)[1]/bilgi(f)[0])
    mh=max(hs); k=min(1,(y1-y0)/mh); w*=k; y=y0+((y1-y0)-mh*k)/2
    st=26 if n>=3 else 0
    for i,(f,ad) in reversed(list(enumerate(it))):
        s,l,h=urun(f,540+(i-(n-1)/2)*gap,y+(st if i%2 else -st),w*(mh/ (hs[i]) if abs(hs[i]/mh-1)<.12 else 1),ad,ink,num=(num+i if num else None)); o1+=s; o2+=l
    return o1+o2
def coklu(n,ks,tur,topl,H=1920):
    t,sub,son,tm,pal,mo=M[n]; ink=PAL[pal][2]; R=random.Random(n*7+3); bg=getattr(tema,tm)(ink,mo,R); it=[(dosya(n,k),k) for k in ks]
    if any(f is None for f,_ in it): raise Exception(f'eksik {n} {[k for f,k in it if f is None]}')
    g=logo(ink,262)+baslik(t,sub,ink,352)+dizi(it,ink)
    if topl>1: g+=f'<div style="position:absolute;left:0;width:1080px;top:200px;text-align:center;font:600 24px Inter;letter-spacing:4px;color:{ink};opacity:.7">{tur}. TUR / {topl}</div>'
    g+=f'<div style="position:absolute;left:0;width:1080px;top:1628px;text-align:center;font:600 31px Inter;color:{ink};text-shadow:0 0 14px rgba(255,255,255,.75),0 0 30px rgba(255,255,255,.5)">{html.escape(son)}</div>'
    return sayfa(bg,pal,g)
def bol(ks):
    n=len(ks)
    if n<=4: return [ks]
    p=-(-n//4); q,r=divmod(n,p); o=[]; i=0
    for j in range(p): s=q+(j<r); o.append(ks[i:i+s]); i+=s
    return o
def duello(d):
    a,b,t,sub,son,ta,pa,tb,pb,na,nb=d; R=random.Random(a*31+b); ia,ib=PAL[pa][2],PAL[pb][2]
    def yan(n,tm,pal,clip):
        c1,c2,ink=PAL[pal]; return f'<div style="position:absolute;inset:0;clip-path:polygon({clip});--b2:{c2};background:linear-gradient(165deg,{c1},{c2})">{getattr(tema,tm)(ink,None if n not in tema_m else tema_m[n],R)}</div>'
    tema_m={}
    fa=dosya(a,renkler(a)[0]); fb=dosya(b,renkler(b)[1 if a==101 and False else 0])
    bg=yan(a,ta,pa,'0 0,620px 0,460px 1920px,0 1920px')+yan(b,tb,pb,'620px 0,100% 0,100% 100%,460px 100%')+'<svg style="position:absolute;inset:0" width="1080" height="1920"><path d="M620 0L460 1920" stroke="#fff" stroke-width="7"/></svg>'
    ink='#17130f'; o1=o2=''
    for f,x,ad in((fb,802,nb),(fa,278,na)):
        pw,ph,_=bilgi(f); w=min(500,665*pw/ph); s,l,h=urun(f,x,1300-w*ph/pw,w,ad,ink,dot=False); o1+=s; o2+=l
    g=logo(ink,262)+baslik(t,sub,ink,352,92)+o1+o2+f'<div style="position:absolute;left:488px;top:880px;width:104px;height:104px;border-radius:50%;background:#fff;color:{ink};font:700 30px/100px Inter;text-align:center;box-shadow:0 10px 26px rgba(0,0,0,.22)">ya da</div>'
    g+=f'<div style="position:absolute;left:0;width:1080px;top:1628px;text-align:center;font:600 31px Inter;color:{ink};text-shadow:0 0 14px rgba(255,255,255,.75),0 0 30px rgba(255,255,255,.5)">{html.escape(son)}</div>'
    return sayfa(bg,pa,g)
def ciz(isler,sira='0/1'):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport=dict(width=1080,height=1920))
        for out,h,H in isler:
            t=f'{B}_t{os.getpid()}.html'; open(t,'w').write(h); pg.set_viewport_size(dict(width=1080,height=H)); pg.goto('file://'+t); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(60); pg.screenshot(path=out,type='jpeg',quality=94)
        b.close()

def slug(n): return L[n][0].rstrip('/').split('/')[-1]
def kutu():
    t,sub=("Kutudan|ne çıksın?","Mystery Box: hoodie, zip, eşofman."); ink='#2b2208'; I='file://'+B+'im/'+list(L[73][1]['renk'].values())[0]['img'][0]+'.webp'
    g=logo(ink,262)+baslik(t,sub,ink,352)+f'<img src="{I}" style="position:absolute;left:290px;top:640px;width:500px;border-radius:26px;box-shadow:0 24px 50px rgba(40,28,0,.28)">'
    g+=f'<div style="position:absolute;left:0;width:1080px;top:1628px;text-align:center;font:600 31px Inter;color:{ink};text-shadow:0 0 14px rgba(255,255,255,.75),0 0 30px rgba(255,255,255,.5)">Sürpriz bizden, tahmin senden.</div>'
    bg=''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;font:800 {z}px Inter;color:{ink};opacity:.08;transform:rotate({r}deg)">?</div>' for x,y,z,r in((40,520,420,-14),(800,980,520,12),(90,1380,360,8),(760,60,300,-10),(420,1420,300,-6)))
    return sayfa(bg,'sari',g)
def hepsi():
    J=[]
    for n in sorted(M):
        r=bol(renkler(n)); 
        for i,k in enumerate(r): J.append((n,i+1,len(r),k))
    return J
if __name__=='__main__':
    a,b=map(int,sys.argv[1].split('/')); sec=set(eval(sys.argv[2])) if len(sys.argv)>2 else None; os.makedirs(B+'hk',exist_ok=True); J=[]
    for n,i,t,k in hepsi():
        if sec is None or n in sec: J.append((f'{B}hk/{n:03d}-{slug(n)}'+(f'-tur{i}' if t>1 else '')+'.jpg',lambda n=n,k=k,i=i,t=t:coklu(n,k,i,t)))
    for d in D:
        if sec is None or d[0] in sec or d[1] in sec: J.append((f'{B}hk/duello-{d[0]:03d}-{d[1]:03d}-{sl(d[9])}-{sl(d[10])}.jpg',lambda d=d:duello(d)))
    if sec is None or 73 in sec: J.append((f'{B}hk/073-{slug(73)}.jpg',kutu))
    I=[]
    for o,f in J[a::b]:
        try: I.append((o,f(),1920))
        except Exception as e: print('HATA',o,repr(e)[:120],flush=True)
    ciz(I); print('tamam',len(I))
