import json,subprocess,os,sys,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
from gece import *
c=json.load(open(B+'ust/c.json')); UU=json.load(open(B+'ust/u.json')); S=lambda i:c[i][0]
R.update({'gece':('#d9dee8','#8794b0'),'acik':('#f7f7f5','#d6d8da'),'baby':('#e6f2fc','#abcdea'),'haki':('#e6e9df','#a3ae98')})
TO={**TON,'Gece Mavi':'gece','Baby Blue':'baby','Haki Yeşil':'haki','Light Grey':'acik','Gri':'acik','Gümüş Gri':'acik','Mor':'mor'}
# (idx, renkA, kareA, renkB, kareB, baslik ya da None, urun adi, metin, etiket, tur)
Z,H,K,D_,TS='zip','hoodie','kazak','ceket','tisort'
P=[
(2,'Siyah',2,'Gri',2,'Kanatlar siyahta mı,|gride mi?','Angel Pullu Oversize Zip Hoodie','Sırtta pullarla işlenmiş iki kanat, önü sade ve fermuarlı.','pulluhoodie','taş'),
(3,'Siyah',1,'Gümüş Gri',1,None,'Basic Oversize Hoodie','Baskısız, nakışsız oversize hoodie. Kanguru cep, geniş kapüşon.','hoodie',H),
(3,'Gece Mavi',1,'Baby Blue',1,None,'Basic Oversize Hoodie','Aynı bol kalıp, mavinin iki ucu.','hoodie',H),
(3,'Bordo',1,'Füme',1,None,'Basic Oversize Hoodie','Düz yüzey, dolgun kollar, kısa ve bol duran gövde.','hoodie',H),
(5,'Siyah',1,'Füme',2,None,'Desert Soul Double Zip Hoodie','Sırtta çölde ilerleyen bir deve ve binicisi, renkli nakışla.','ziphoodie',Z),
(6,'Siyah',0,'Beyaz',0,None,'Diş Desenli Oversize Triko Kazak','Göğsü boydan boya kaplayan diş deseni, triko örgü.','trikokazak',K),
(6,'Bordo',0,'Koyu Kırmızı',0,'Bordo zemin mi,|kırmızı diş mi?','Diş Desenli Oversize Triko Kazak','Birinde zemin bordo, diğerinde desenin kendisi. Kalıp ikisinde de oversize.','trikokazak',K),
(8,'Siyah',3,'Baby Blue',1,None,'Kışlık Basic Oversize Zip Hoodie','Kışlık kumaştan düz fermuarlı hoodie. Üzerinde grafik yok.','ziphoodie',Z),
(8,'Gümüş Gri',2,'Bordo',1,None,'Kışlık Basic Oversize Zip Hoodie','Kalın kumaş, bol kol, boydan metal fermuar.','ziphoodie',Z),
(9,'Siyah',0,'Bordo',0,None,'NMT CLTIVE Nakışlı Zip Hoodie','İki kol boyunca inen beyaz el yazısı nakış. Gövde tamamen boş.','ziphoodie',Z),
(9,'Füme',1,'Siyah',1,None,'NMT CLTIVE Nakışlı Zip Hoodie','Yazı arkada kapüşona kadar çıkıyor, kollardan aşağı iniyor.','ziphoodie',Z),
(12,'Siyah',4,'Gri',3,None,'Kontrast Dikişli Oversize Zip Hoodie','Panelleri kontrast biyeler çiziyor, göğüste küçük bir arma var.','ziphoodie',Z),
(12,'Lacivert',1,'Siyah',4,None,'Kontrast Dikişli Oversize Zip Hoodie','Koyu zeminde açık renk dikiş hatları, omuzdan kola kadar.','ziphoodie',Z),
(14,'Siyah',0,'Kahverengi',0,None,'Oversize Deri Bomber Ceket','Klasik yaka, önde iki cep, lastikli bel. Kısa ve bol bomber kesim.','bomberceket',D_),
(14,'Haki Yeşil',0,'Siyah',0,None,'Oversize Deri Bomber Ceket','Işıkta belli olan deri dokusu, bol kol, kısa boy.','bomberceket',D_),
(16,'Gri',3,'Mürdüm',4,None,'Scuba Oversize Double Zip Hoodie','Tok scuba kumaş, arkadan görünüm. Dikişler gizli, yüzey düz.','scuba',Z),
(19,'Siyah',0,'Gri',0,None,'Star Nakışlı Cropped Zip Hoodie','Göğüste küçük yıldız nakışı, belde biten cropped boy.','croppedhoodie',Z),
(21,'Mavi',0,'Kahverengi',0,None,'Starline Oversize Triko Kazak','Forma gibi panelli kollar, ortada iri bir yazı deseni.','trikokazak',K),
(21,'Füme',0,'Gri',0,'Pembe detay mı,|sarı detay mı?','Starline Oversize Triko Kazak','Füme zeminde pembe, gri zeminde sarı. Etek ve kol uçları stoperli.','trikokazak',K),
(22,'Siyah',0,'Bordo',0,None,'VNM Nakışlı Cropped Zip Hoodie','Göğüste kanat formunda küçük VNM nakışı, kısa boy, uzun kol.','croppedhoodie',Z),
(22,'Lacivert',0,'Gri',0,None,'VNM Nakışlı Cropped Zip Hoodie','Cropped gövdeye karşı bol kollar. Tek detay göğüsteki nakış.','croppedhoodie',Z),
(23,'Siyah',0,'Acı Kahve',0,None,'Yarım Fermuarlı Triko Kazak','Dik yaka, göğse kadar inen fermuar, belirgin örgü doku.','trikokazak',K),
(23,'Gri',0,'Bordo',0,None,'Yarım Fermuarlı Triko Kazak','Yakayı kapalı da açık da kullanabilirsin. Bol kollu triko.','trikokazak',K),
(24,'Füme',2,'Lacivert',2,None,'Yıkamalı Script Baskılı Zip Hoodie','ZAEE Studios yazısı bir koldan diğerine uzanıyor, kumaş yıkamalı.','ziphoodie',Z),
(24,'Light Grey',2,'Füme',2,None,'Yıkamalı Script Baskılı Zip Hoodie','Açık gride siyah yazı net, fümede kumaşa karışıyor.','ziphoodie',Z),
(25,'Mor',0,'Pembe',0,None,'Yıldız Desenli Oversize Triko Kazak','Siyah örgüyü ortadan geçen desenli bir bant, kollarda da devam ediyor.','trikokazak',K),
(25,'Kırmızı',0,'Pembe',0,None,'Yıldız Desenli Oversize Triko Kazak','Zemin aynı siyah, değişen bandın rengi.','trikokazak',K),
(26,'Lacivert',0,'Bordo',0,None,'ZAEE Basic Cropped Zip Hoodie','Çift yönlü fermuar, belde biten boy, üzerinde baskı yok.','croppedhoodie',Z),
(26,'Siyah',0,'Gri',0,None,'ZAEE Basic Cropped Zip Hoodie','Sade cropped zip. Kısa gövde, geniş kol, iki ön cep.','croppedhoodie',Z),
(28,'Siyah',0,'Lacivert',0,None,'ZAEE Edition Cropped Zip Hoodie','Göğüste el yazısı ZAEE nakışı, küçük ve beyaz.','croppedhoodie',Z),
(28,'Bordo',0,'Gri',0,None,'ZAEE Edition Cropped Zip Hoodie','İmza gibi duran küçük nakış, cropped kesim.','croppedhoodie',Z),
(29,'Siyah',1,'Gri',1,None,'ZAEE Kışlık Double Zip Hoodie','Kışlık kumaş, çift yönlü fermuar, göğüste küçük ZAEE nakışı.','ziphoodie',Z),
(31,'Siyah',0,'Bordo',0,None,'ZAEE Nakışlı Cropped Zip Hoodie','Dört mevsim giyilen kumaş, göğüste ZAEE nakışı, cropped boy.','croppedhoodie',Z),
(31,'Lacivert',0,'Gri',0,None,'ZAEE Nakışlı Cropped Zip Hoodie','Kısa gövde, bol kol, göğüste tek satır ZAEE.','croppedhoodie',Z),
]
def kes(j):
    i,k,n=j; im=UU[S(i)]['renk'][k][1][n]; o=f'{B}ust/cut/{im}.png'
    if os.path.exists(o): return
    f=f'{B}ust/b/{im}.webp'
    if not os.path.exists(f): subprocess.run(['curl','-s','-m','40','-o',f,f'https://cdn.myikas.com/images/4887cc85-9c1f-4bd9-af8a-241434f6bd09/{im}/image_2560.webp'])
    I=cv2.imread(f); q=1500/I.shape[1]; I=cv2.resize(I,None,fx=q,fy=q,interpolation=cv2.INTER_AREA if q<1 else cv2.INTER_CUBIC); h,w=I.shape[:2]
    bg=np.median(np.concatenate([I[:30].reshape(-1,3),I[:,:15].reshape(-1,3)]),0); G=cv2.GaussianBlur(I,(0,0),1.2).astype(int); d=np.abs(G-bg).max(2)
    v=d[int(h*.35):int(h*.75),int(w*.35):int(w*.65)]; fark=float(np.median(v))
    t=40 if ((i,k)==(25,'Pembe') or (i,k)==(21,'Mavi')) else min(95,fark*.68) if i in(2,8,12,29) and k in('Gri','Gümüş Gri') else 12 if (i==21 or fark<45) else 34 if i in(6,9,24) else min(95,max(20,fark*.45))
    m=(d>t).astype('u1'); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9))); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),'u1'))
    nn,lb,st,_=cv2.connectedComponentsWithStats(m); j=1+st[1:,4].argmax()
    cs,hi=cv2.findContours((lb==j).astype('u1'),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); a=np.zeros((h,w),'u1'); big=max(cs,key=cv2.contourArea); cv2.drawContours(a,[big],-1,255,-1)
    a=cv2.erode(a,cv2.getStructuringElement(2,(5,5))); a=cv2.GaussianBlur(a,(0,0),1.2); x,y,W,H_=cv2.boundingRect((a>8).astype('u1')); cv2.imwrite(o,np.dstack([I,a])[y:y+H_,x:x+W])
def yer(i,k,n,cx,cy,mw=690,mh=500):
    f=f"{B}ust/cut/{UU[S(i)]['renk'][k][1][n]}.png"; h,w=cv2.imread(f,-1).shape[:2]; s=min(mw/w,mh/h); w*=s;h*=s
    return f'<img src="file://{f}" style="position:absolute;left:{cx-w/2:.0f}px;top:{cy-h/2:.0f}px;width:{w:.0f}px;filter:drop-shadow(0 5px 6px rgba(20,14,10,.2)) drop-shadow(0 26px 30px rgba(20,14,10,.26))">'
ku=lambda a:a[0]+kucuk(a[1:])
e2=lambda k:'mu' if k=='Baby Blue' else ek(k)
def soru(p): return p[5] or f'{ku(p[1])} {e2(p[1])},|{kucuk(p[3])} {e2(p[3])}?'
def kart2(p):
    i,a,na,b,nb,_,ad,met,tag,tur=p; ink='#17130f'
    ca,cb=R[TO[a]],R[TO[b]]
    if i in(16,19,22,26,28,31):
        if a=='Gri': ca=R['duman']
        if b=='Gri': cb=R['duman']
    if ca==cb: cb=R['duman' if TO[b]!='duman' else 'krem']
    o=''
    for (c1,c2),cl in((ca,'0 0,100% 0,100% 850px,0 1010px'),(cb,'0 1010px,100% 850px,100% 100%,0 100%')):
        s=''
        if tur==K: s='<svg style="position:absolute;inset:0;opacity:.035" width="1080" height="1620">'+''.join(f'<path d="M{x*54} {y*46}l27 24l27 -24" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>' for x in range(21) for y in range(-1,37))+'</svg>'
        o+=f'<div style="position:absolute;inset:0;clip-path:polygon({cl});background:linear-gradient(165deg,{c1},{c2})">{s}</div>'
    o+='<svg style="position:absolute;inset:0" width="1080" height="1620"><path d="M0 1010L1080 850" stroke="#fff" stroke-width="7"/></svg>'
    o+=yer(i,a,na,395,662)+yer(i,b,nb,685,1210)
    lb=lambda t,x,y,al:f'<div style="position:absolute;left:{x}px;width:250px;top:{y}px;text-align:{al};font:600 {34 if len(t)<11 else 30}px/1.15 Inter;letter-spacing:-.4px;color:{ink}">{t}</div>'
    o+=lb(a,775,640,'right')+lb(b,55,1200,'left')
    o+=f'<div style="position:absolute;left:488px;top:878px;width:104px;height:104px;border-radius:50%;background:#fff;color:{ink};font:700 30px/100px Inter;text-align:center;box-shadow:0 10px 26px rgba(0,0,0,.22)">ya da</div>'
    return sayfa(o,'gri',logo(ink,70)+baslik(soru(p),ad,ink,134,88)+alt(ink,'Hangisi? Yorumlara yaz'),1620)
ad_=lambda p:f'{p[0]:02d}-{sl(p[6])}-{sl(p[1])}-{sl(p[3])}.jpg'
if __name__=='__main__':
    for x in('cut','b','out'): os.makedirs(B+'ust/'+x,exist_ok=True)
    if sys.argv[1]=='kes':
        J=sorted({(p[0],p[1],p[2]) for p in P}|{(p[0],p[3],p[4]) for p in P}); 
        with T(4) as t: list(t.map(kes,J)); print(len(J))
    else:
        i,m=map(int,sys.argv[1].split('/')); ciz([(B+'ust/out/'+ad_(p),kart2(p),1620) for p in P[i::m]])
