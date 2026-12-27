import cv2,numpy as np
from hik import *
from pin import alt
from metin import PAL
def kes_b(f):
    I=cv2.imread(B+'bere/'+f+'.webp',cv2.IMREAD_COLOR); 
    k=1484/I.shape[0]; I=cv2.resize(I,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    h,w=I.shape[:2]; bg=np.median(I[:40].reshape(-1,3),0)
    d=np.abs(I.astype(int)-bg).max(2); m=(d>26).astype('u1')
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),'u1'))
    n,lb,st,_=cv2.connectedComponentsWithStats(m); j=1+st[1:,4].argmax()
    c,_=cv2.findContours((lb==j).astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=cv2.contourArea)
    a=np.zeros((h,w),'u1'); cv2.drawContours(a,[c],-1,255,-1); a=cv2.erode(a,cv2.getStructuringElement(2,(5,5))); a=cv2.GaussianBlur(a,(0,0),1.1)
    x,y,W_,H_=cv2.boundingRect((a>8).astype('u1')); o=f'{B}bere/cut/{f}.png'
    cv2.imwrite(o,np.dstack([I,a])[y:y+H_,x:x+W_]); return o,W_,H_
def yan(c1,c2,ink,clip):
    s=''.join(f'<path d="M{i*54} {j*46}l27 24l27 -24" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>' for i in range(21) for j in range(-1,37))
    return f'<div style="position:absolute;inset:0;clip-path:polygon({clip});background:linear-gradient(165deg,{c1},{c2})"><svg style="position:absolute;inset:0;opacity:.03" width="1080" height="1620">{s}</svg></div>'
R={'gri':('#eeeeec','#b9babb'),'kirmizi':('#f8dcd6','#cf8b83'),'mavi':('#dfe6f2','#93a5c6'),'pembe':('#fde3ec','#f0a3bf'),'bebek':('#fff1f4','#f3c6d2'),'krem':('#f5efe4','#d3c2a4')}
def kart(a,b,t,sub,ra,rb,na,nb):
    ink='#17130f'; o=yan(*R[ra],ink,'0 0,620px 0,460px 1620px,0 1620px')+yan(*R[rb],ink,'620px 0,100% 0,100% 100%,460px 100%')+'<svg style="position:absolute;inset:0" width="1080" height="1620"><path d="M620 0L460 1620" stroke="#fff" stroke-width="7"/></svg>'
    for f,x,ad in((a,272,na),(b,808,nb)):
        p,w0,h0=kes_b(f); w=452; h=w*h0/w0; y=1130-h
        o+=f'<img src="file://{p}" style="position:absolute;left:{x-w/2}px;top:{y:.0f}px;width:{w}px;filter:drop-shadow(0 5px 6px rgba(20,14,10,.22)) drop-shadow(0 26px 30px rgba(20,14,10,.26))"><div style="position:absolute;left:{x-200}px;width:400px;top:1172px;text-align:center;font:600 30px Inter;letter-spacing:-.3px;color:{ink}">{ad}</div>'
    o+=f'<div style="position:absolute;left:488px;top:560px;width:104px;height:104px;border-radius:50%;background:#fff;color:{ink};font:700 30px/100px Inter;text-align:center;box-shadow:0 10px 26px rgba(0,0,0,.22)">ya da</div>'
    return sayfa(o,'krem' if 'krem' in PAL else list(PAL)[0],logo(ink,152)+baslik(t,sub,ink,242,92)+alt(ink,'Hangisi? Yorumlara yaz'),1620)
K=[
('2026-12-28','zstudio-beyaz-kirmizi','zstudio_Siyah','zstudio_KoyuKırmızı','Beyaz mı,|kırmızı mı?','Zstudio Premium Beanie','gri','kirmizi','Siyah','Koyu Kırmızı'),
('2026-12-29','star-bordo-lacivert','star_Bordo','star_Lacivert','Bordo mu,|lacivert mi?','Star Premium Beanie','kirmizi','mavi','Bordo','Lacivert'),
('2026-12-30','signature-beyaz-lacivert','zaeestudio_Beyaz','zaeestudio_Lacivert','Açık mı,|koyu mu?','ZAEE Signature Premium Beanie','krem','mavi','Beyaz','Lacivert'),
('2026-12-31','zstudio-seker-bebek','zstudio_ŞekerPembesi','zstudio_BebekPembesi','Hangi pembe|daha sen?','Zstudio Premium Beanie','pembe','bebek','Şeker Pembesi','Bebek Pembesi'),
('2027-01-01','star-duz-tasli','star_Pembe','star_Pembe02','Düz mü,|taşlı mı?','Star Premium Beanie','pembe','bebek','Pembe','Pembe 02'),
('2027-01-02','zstudio-lacivert-bordo','zstudio_Lacivert','zstudio_Bordo','Lacivert mi,|kırmızı yazı mı?','Zstudio Premium Beanie','mavi','kirmizi','Lacivert','Bordo'),
('2027-01-03','signature-sade-tasli','zaeestudio_Bordo','zaeestudio_Taşlı','Sade mi,|ışıltılı mı?','ZAEE Signature Premium Beanie','kirmizi','krem','Bordo','Taşlı'),
('2027-01-04','zstudio-siyah-tas','zstudio_Siyah','zstudio_Siyah-Beyaz','Siyaha taş|yakışır mı?','Zstudio Premium Beanie','gri','krem','Siyah','Siyah / Beyaz'),
('2027-01-05','signature-pembeler','zaeestudio_Pembe','zaeestudio_Pembe02','Sade pembe mi,|taşlı pembe mi?','ZAEE Signature Premium Beanie','bebek','pembe','Pembe','Pembe 02'),
('2027-01-06','star-signature-lacivert','star_Lacivert','zaeestudio_Lacivert','Yıldız mı,|imza mı?','İkisi de lacivert','mavi','gri','Star Beanie','Signature Beanie'),
]
if __name__=='__main__':
    ciz([(f'{B}bere/out/bere-{i+1:02d}-{k[1]}.jpg',kart(*k[2:]),1620) for i,k in enumerate(K)])
    from PIL import Image
    S=Image.new('RGB',(5*400,1210))
    import glob
    for i,f in enumerate(sorted(glob.glob(B+'bere/out/*.jpg'))): S.paste(Image.open(f).resize((400,600)),(i%5*400,i//5*605))
    S.save(B+'bere/s2.jpg')
