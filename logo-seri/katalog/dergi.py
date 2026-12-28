"""100 logoluk dergiyi HTML olarak dizer, Chromium ile PDF basar.  python3 dergi.py <görsel klasörü> <çıktı.pdf>"""
import sys,os,html,json,subprocess
import numpy as np
from PIL import Image
import b1,b2,b3,b4
from m import D,L
G,OUT=sys.argv[1],sys.argv[2];W_=os.path.dirname(OUT)+'/dergi_is';os.makedirs(W_,exist_ok=True);FD=os.path.dirname(os.path.abspath(__file__))+'/../fontlar/dergi'
hx=lambda c:'#%02x%02x%02x'%tuple(int(v) for v in c);lum=lambda c:(np.array([.2126,.7152,.0722])*(np.array(c)/255.)**2.2).sum()
def cr(a,b):a,b=sorted((lum(a),lum(b)),reverse=True);return (a+.05)/(b+.05)
S={}
for n in range(1,101):
    im=Image.open(f'{G}/{n:03d}.jpg').convert('RGB');im.resize((1080,1350),Image.LANCZOS).save(f'{W_}/{n:03d}.jpg',quality=73,subsampling=2,optimize=True);im.resize((200,250),Image.LANCZOS).save(f'{W_}/k{n:03d}.jpg',quality=80)
    s=im.resize((160,200),Image.LANCZOS);q=s.quantize(9,method=Image.MEDIANCUT,kmeans=3);p=np.array(q.getpalette()[:27]).reshape(-1,3);c=np.bincount(np.array(q).ravel(),minlength=9);o=np.argsort(-c);bg=p[o[0]].astype(float)
    sel=[bg]
    for _ in range(3):
        d=[(min(np.linalg.norm(p[i]-t) for t in sel)*(c[i]+60)**.18,i) for i in o if c[i]>40 or 1];sel.append(p[max(d)[1]].astype(float))
    e=np.concatenate([np.array(s)[-8:].reshape(-1,3),np.array(s)[:, :4].reshape(-1,3)]).mean(0);S[n]=(e,sel)
    # yakın plan: en hareketli kare
    g=np.array(im.convert('L').resize((400,500)),float);gy,gx=np.gradient(g);a=np.hypot(gx,gy);I=np.pad(a.cumsum(0).cumsum(1),((1,0),(1,0)));w,h=150,150;T=I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w];y,x=np.unravel_index(T.argmax(),T.shape);im.crop((x*4,y*4,x*4+600,y*4+600)).save(f'{W_}/d{n:03d}.jpg',quality=82,subsampling=2,optimize=True)
B=[(1,20,'İplik','Nakış, aplike, dokuma, örgü. Bu bölümde harfler iğneyle düşünüldü.',7),(21,40,'Mürekkep','Serigrafi, damga, gazete, çini. Baskının lekesi ve aşınması tasarıma dahil.',21),(41,70,'Sokak','Kaldırım, kahve, durak, garaj. Ankara\'da her gün önünden geçtiğimiz şeyler.',56),(71,100,'Malzeme','Ahşap, mum, asfalt, emaye, kâğıt. Kumaşta denenmeyecek ne varsa denedik.',96)]
E=html.escape;P=[]
def pg(c,cls='',st=''):P.append(f'<section class="{cls}" style="{st}">{c}</section>')
def col(n):
    e,sel=S[n];ink=(20,20,22) if cr(e,(20,20,22))>cr(e,(250,247,240)) else (250,247,240)
    if cr(e,ink)<7:
        if lum(e)<.30:ink=(250,247,240)
        for _ in range(30):
            if cr(e,ink)>=7:break
            e=e*.96 if ink[0]>100 else e+(255-e)*.05
    return e,ink,sel
def sw(sel):return '<div class="sw">'+''.join(f'<i style="background:{hx(c)}"></i>' for c in sel)+'</div>'
def dl(d,k=('teknik','zemin','kullanim')):t={'teknik':'Teknik','zemin':'Zemin','kullanim':'Nereye'};return '<dl>'+''.join(f'<div><dt>{t[i]}</dt><dd>{E(d[i])}</dd></div>' for i in k)+'</dl>'
no=lambda n:f'<b class="no">{n}</b>'
def sayfa(n):
    d=D[n];e,ink,sel=col(n);st=f'background:{hx(e)};color:{hx(ink)}';ad=E(d['ad']);im=f'<img class="g" src="{n:03d}.jpg">';y=f'<img class="y" src="d{n:03d}.jpg">'
    if YP[n]:pg(f'{im}<div class="alt">{y}<div class="t"><h2>{no(n)}{ad}</h2><p>{E(d["hikaye"])}</p>{dl(d)}</div></div>','A',st)
    else:pg(f'<div class="ust"><h2>{no(n)}{ad}</h2><p>{E(d["hikaye"])}</p></div>{im}<div class="tab">{dl(d)}{sw(sel)}</div>','B',st)
YAKIN={1,2,3,5,7,8,10,11,13,17,18,19,20,49,52,54,57,58,59,76,84,85,86,87,88,89,90,91,97,6,9,12,15,16,4,21,35,48,60,71,74,83,96,40,95,77}
YP={n:n in YAKIN for n in range(1,101)}
pg('<img src="100.jpg"><h1>Yüz kere<br>ZAEE</h1><p>100 logo, 100 hikâye<br>Ankara, Aralık 2026</p>','K')
pg('''<h2>Dört harf,<br>yüz deneme</h2><p>Elimizde tek bir kelime vardı. Her sayfada baştan başladık: başka harf yapısı, başka malzeme, başka renk, başka fikir.</p><p>Kimi sayfada bir motif var, kimi sayfada yalnızca harf. Bazıları bağırıyor, bazıları paltonun iç cebinde duracak kadar sessiz.</p><p>Hepsi dijital çizim. Nakış gibi görünenler henüz dikilmedi, baskı gibi görünenler henüz basılmadı. Beğendiğinin numarasını not al, üretime oradan başlarız.</p>
<ol>'''+''.join(f'<li><b>{a}–{b}</b><span>{t}</span></li>' for a,b,t,_,_ in B)+'</ol>','O')
for a,b,t,s,k in B:
    e,ink,_=col(k);pg(f'<img src="{k:03d}.jpg"><div><h2>{t}</h2><p>{E(s)}</p><b>{a}–{b}</b></div>','C',f'background:{hx(e)};color:{hx(ink)}')
    for n in range(a,b+1):sayfa(n)
for i in range(4):pg(f'<h2>{["Hepsi bir arada","&nbsp;","&nbsp;","&nbsp;"][i]}</h2><div class="gr">'+''.join(f'<figure><img src="k{n:03d}.jpg"><figcaption><b>{n}</b> {E(D[n]["ad"].replace("ZAEE ","").replace("ZAEE","") .strip() or "ZAEE")}</figcaption></figure>' for n in range(i*25+1,i*25+26))+'</div>','X')
pg('<h2>Hangisi<br>üretilsin?</h2><p>Beş numara seç, yaz. Önce o beşi büyük boy hazırlarız, sonra nakışçı ve baskıcıyla numuneyi konuşuruz.</p><b>zaeegiyim.com.tr</b>','Z')
css=f'''@font-face{{font-family:A;src:url(file://{FD}/Archivo.ttf);font-weight:100 900;font-stretch:62% 125%}}@font-face{{font-family:T;src:url(file://{FD}/Literata.ttf);font-weight:200 900}}
@page{{size:1080px 1920px;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}html{{-webkit-print-color-adjust:exact}}body{{font-family:T;font-size:33px;line-height:1.42}}section{{width:1080px;height:1920px;position:relative;overflow:hidden;break-after:page}}
h1,h2,.no,dt,ol b,figcaption,.C b,.Z b{{font-family:A}}h2{{font-weight:800;font-stretch:88%;font-size:66px;line-height:1.02;letter-spacing:-.01em}}.no{{display:block;font-size:38px;line-height:1;font-weight:600;font-stretch:100%;letter-spacing:0;margin-bottom:12px}}
.g{{display:block;width:1080px;height:1350px}}dl{{font-size:26px;line-height:1.32}}dt{{font-weight:700;font-size:24px}}
  .A .alt{{display:flex;gap:40px;padding:44px 48px 0}}.A .y{{width:270px;height:474px;object-fit:cover;flex:none}}.A h2{{font-size:52px;margin-bottom:14px}}.A p{{font-size:30px;line-height:1.34;margin-bottom:16px}}.A dl{{font-size:26px;line-height:1.26}}.A dl div{{display:flex;gap:14px;margin-top:5px}}.A dt{{width:104px;flex:none;font-size:24px;line-height:1.36}}.A .no{{margin-bottom:6px}}
.B .ust{{height:382px;padding:52px 56px 0}}.B p{{margin-top:22px;max-width:960px;font-size:35px;line-height:1.36}}.B .tab{{padding:30px 56px 0;display:flex;gap:40px;justify-content:space-between}}.B dl{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:26px;flex:1;font-size:25px;line-height:1.24}}.B dt{{font-size:22px;margin-bottom:2px}}.sw{{display:flex;flex:none}}.sw i{{width:42px;height:112px}}
.K{{background:#F4EFE4;color:#17171A}}.K img{{position:absolute;left:0;top:0;width:1080px;height:1350px}}.K h1{{position:absolute;left:56px;top:1392px;font-weight:900;font-stretch:80%;font-size:190px;line-height:.88;letter-spacing:-.02em}}.K p{{position:absolute;left:60px;top:1776px;font-size:34px;line-height:1.35}}
.O{{background:#1E3A34;color:#F4EFE4;padding:150px 80px}}.O h2,.Z h2{{font-size:136px;font-stretch:80%;line-height:.94;margin-bottom:64px}}.O p{{font-size:40px;line-height:1.45;margin-bottom:34px;max-width:900px}}ol{{list-style:none;margin-top:70px}}li{{display:flex;gap:40px;font-size:44px;padding:20px 0;border-top:2px solid #F4EFE455}}li b{{width:200px;font-weight:700}}
.C img{{width:1080px;height:1350px;display:block}}.C div{{padding:44px 56px;position:relative}}.C h2{{font-size:170px;font-stretch:80%;font-weight:900;line-height:.9}}.C p{{font-size:36px;margin-top:34px;max-width:860px}}.C b{{position:absolute;right:56px;top:64px;font-size:36px}}
.X{{background:#F4EFE4;color:#17171A;padding:44px 40px}}.X h2{{font-size:58px;height:78px}}.gr{{display:grid;grid-template-columns:repeat(5,1fr);gap:22px 20px}}.gr img{{width:184px;height:230px;display:block}}figcaption{{font-size:20px;line-height:1.15;margin-top:10px;height:70px;overflow:hidden;font-stretch:80%}}
.Z{{background:#D9442F;color:#FFF7EA;padding:560px 80px 0}}.Z p{{font-size:44px;max-width:860px;margin-bottom:70px}}.Z b{{font-size:44px}}'''
open(W_+'/i.html','w').write(f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>Yüz Kere ZAEE</title><style>{css}</style>'+''.join(P))
open(W_+'/p.js','w').write(f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch(),p=await b.newPage({{viewport:{{width:1080,height:1920}}}});await p.goto('file://{W_}/i.html');await p.evaluate(()=>document.fonts.ready);const o=await p.evaluate(()=>[...document.querySelectorAll('section')].map((s,i)=>{{const r=s.getBoundingClientRect();let m=0;s.querySelectorAll('h1,h2,p,dl,dd,.gr,ol,figcaption').forEach(e=>{{const q=e.getBoundingClientRect();m=Math.max(m,q.bottom-r.top)}});const u=s.querySelector('.ust p');return [i+1,Math.round(m),u?Math.round(u.getBoundingClientRect().bottom-r.top):0]}}).filter(a=>a[1]>1894||a[2]>372));console.log('taşan',JSON.stringify(o));await p.pdf({{path:'{OUT}',width:'1080px',height:'1920px',printBackground:true}});await b.close()}})()''')
print(subprocess.run(['node',W_+'/p.js'],capture_output=True,text=True));print(len(P),'sayfa',os.path.getsize(OUT)/1e6,'MB')
