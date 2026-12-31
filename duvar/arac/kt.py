# konsept 5 (katalog sayfaları) ve 9 (dergi) dokuları
import sys;sys.path.insert(0,'.')
from kagit import *
from concurrent.futures import ProcessPoolExecutor as PX
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
def fo(n,s,w=None):
    f=ImageFont.truetype('fonts/'+n,s)
    if w:f.set_variation_by_axes([w])
    return f
def bul(p):return [k for k in J if k.startswith(p)][0]
def kes(s,i):
    a=al(s,i)[...,:3].astype('f4');bg=np.median(np.concatenate([a[:12].reshape(-1,3),a[:,:12].reshape(-1,3)]),0);a=a/bg*255;d=(255-a).max(2);m=cv2.morphologyEx(np.uint8(d>14),cv2.MORPH_OPEN,np.ones((7,7),np.uint8));ys,xs=np.where(m);e=6
    return np.uint8(a[max(0,ys.min()-e):ys.max()+e,max(0,xs.min()-e):xs.max()+e].clip(0,255))
S='star-nakisli-premium-oversize-cropped-zipper'
P=[[('tiger-nakisli-limited',2,'Tiger Zip Hoodie','Sırtı kaplan nakışlı'),('angel-pullu-oversize-zip',3,'Angel Zip Hoodie','Sırtı pullu kanat'),('samuray-nakisli-oversize-d',3,'Samuray Zip Hoodie','Sırtı samuray nakışlı'),
 ('2m-motive',3,'2M Motive Zip Hoodie','Mavi taşlı yıldız'),('zs-tasli-oversize-double',0,'ZS Zip Hoodie','Göğsü taş işlemeli'),('zs-sirt-baskili',0,'ZAEESTUDIO Hoodie','Sırtı baskılı'),
 ('nmt-cltive-nakisli-oversize',3,'NMT Zip Hoodie','Kolları nakışlı'),('yikamali-script',3,'Script Zip Hoodie','Yıkamalı kumaş'),('zaee-camo-nakisli-oversize-double',2,'Camo Zip Hoodie','ZAEE STUDIO nakışlı')],
[('vintage-grafik-desenli',4,'Vintage Grafik Kazak','Bordo triko'),('high-flyer',0,'High Flyer Polo','Polo yaka triko'),('yildiz-desenli',4,'Yıldız Kazak','Bordo desenli triko'),
 ('desenli-oversize-triko-kazak',0,'Desenli Kazak','Siyah beyaz triko'),('dis-desenli-oversize-triko-kazak',3,'Diş Desenli Kazak','Bordo triko'),('vintage-grafik-desenli',3,'Vintage Grafik Kazak','Lacivert triko'),
 ('yildiz-desenli',0,'Yıldız Kazak','Yeşil desenli triko'),('graffiti-desenli',0,'Graffiti Kazak','Siyah beyaz triko'),('dis-desenli-oversize-triko-kazak',4,'Diş Desenli Kazak','Kırık beyaz triko')],
[('blade-star',4,'Blade Star Eşofman','Siyah, nakışlı'),('dragon-nakisli-ayarlanabilir-paca-baggy',4,'Dragon Eşofman','Gri, nakışlı'),('blade-star',0,'Blade Star Eşofman','Pembe, nakışlı'),
 ('dino-nakisli',4,'Dino Eşofman','Siyah, nakışlı'),('dumbbell',0,'Dumbbell Eşofman','Siyah, nakışlı'),('dino-nakisli',0,'Dino Eşofman','Gri, nakışlı'),
 ('flame-nakisli',4,'Flame Eşofman','Gri, nakışlı'),('ghost-nakisli',0,'Ghost Eşofman','Siyah, nakışlı'),('777-premium',4,'777 Eşofman','Gri, nakışlı')],
[('cherry-tasli',0,'Cherry Tişört','Taş işlemeli'),('cherry-kiss',3,'Cherry Kiss Tişört','Taş işlemeli'),('tribal-heart',0,'Tribal Heart Tişört','Taş işlemeli'),
 ('star-arc',3,'Star Arc Tişört','Siyah, baskılı'),('tribal-heart',3,'Tribal Heart Tişört','Taş işlemeli'),('vnm-premium-tasli',2,'VNM Tişört','Sırtı taş işlemeli'),
 ('star-arc',0,'Star Arc Tişört','Beyaz, baskılı'),('hrdstudios',2,'HrdStudios Tişört','Sırtı baskılı'),('cherry-kiss',0,'Cherry Kiss Tişört','Taş işlemeli')],
[(S,0,'STAR Cropped Zip','Siyah, nakışlı'),('washed-grey-boxy',0,'Boxy Denim Ceket','Yıkamalı gri'),(S,6,'STAR Cropped Zip','Bordo, nakışlı'),
 ('ekose-oversize',4,'Ekose Gömlek','İç tişört detaylı'),(S,4,'STAR Cropped Zip','Gri, nakışlı'),('ekose-oversize',0,'Ekose Gömlek','Gri, iç tişörtlü'),
 (S,5,'STAR Cropped Zip','Lacivert, nakışlı'),('vnm-nakisli-premium-oversize-c',0,'VNM Cropped Zip','Siyah, nakışlı'),(S,7,'STAR Cropped Zip','Pembe, nakışlı')]]
W,H=2480,3508
def sayfa(n):
    im=np.full((H,W,3),255,'f4');E=[]
    for j,(s,i,ad,ac) in enumerate(P[n]):
        c=kes(bul(s),i);cx=470+(j%3)*770;y0=560+(j//3)*930;bw,bh=590,(700 if n==2 else 620);k=min(bw/c.shape[1],bh/c.shape[0]);c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);h,w=c.shape[:2];x=int(cx-w/2);y=int(y0+(bh-h));im[y:y+h,x:x+w]=np.minimum(im[y:y+h,x:x+w],c);E.append((cx-265,y0+bh+34,ad,ac))
    q=Image.fromarray(np.uint8(im));d=ImageDraw.Draw(q)
    for x,y,a,b in E:d.text((x,y),a,font=fo('Jost.ttf',50,650),fill=(16,16,18));d.text((x,y+58),b,font=fo('Jost.ttf',42,400),fill=(28,28,30))
    d.text((205,170),'ZAEE',font=fo('Jost.ttf',46,650),fill=(16,16,18));d.text((205,226),'www.zaeegiyim.com.tr',font=fo('Jost.ttf',42,400),fill=(28,28,30));l=lg.resize((430,int(lg.height*430/lg.width)),Image.LANCZOS);q.paste(l.convert('RGB'),(W-205-430,175));d.text((W-205,H-150),f'{n+1}/5',font=fo('Jost.ttf',46,400),fill=(28,28,30),anchor='rm')
    q.save(f'tex/n5{n}.png');return n
def dergi():
    pw,ph=2700,3700;Y,X=np.mgrid[:ph,:2*pw].astype('f4');u=(X%pw)/pw;sol=X<pw;v=np.where(sol,u,1-u);B=lambda c,k:np.exp(-((u-c)/k)**2);g=.66-.05*np.clip(Y/ph-.3,0,1);g=g+np.where(sol,.17*B(.05,.06)+.24*B(.71,.10)+.10*B(.45,.25)-.16*B(1.0,.07),.24*B(.24,.055)+.10*B(.62,.25)-.12*B(0,.05)+.05*B(1,.1));g=np.minimum(g,.97);im=np.repeat(g[...,None],3,2)*np.array([.985,.99,1.],'f4')
    for i,cx,cy,w,r in((3,1500,2330,2150,-9),(2,pw+1350,2180,2060,0)):
        s=bul('tiger-nakisli-limited');a=al(s,i)[...,:3];m=urunmaske(a);ys,xs=np.where(m);a=a[ys.min()-20:ys.max()+20,xs.min()-20:xs.max()+20];m=m[ys.min()-20:ys.max()+20,xs.min()-20:xs.max()+20];k=w/a.shape[1];M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),r,k);M[0,2]+=cx-a.shape[1]/2;M[1,2]+=cy-a.shape[0]/2
        A=cv2.warpAffine(a.astype('f4')/255,M,(2*pw,ph),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);al_=cv2.GaussianBlur(cv2.warpAffine(cv2.erode(m,np.ones((5,5),np.uint8)).astype('f4'),M,(2*pw,ph)),(0,0),1.3);sh=cv2.GaussianBlur(np.roll(al_,(40,26),(0,1)),(0,0),60);im*=(1-.20*sh)[...,None];im=im*(1-al_[...,None])+A*al_[...,None]
    q=Image.fromarray(np.uint8(im.clip(0,1)*255));d=ImageDraw.Draw(q);T=[('ZAEE ÜRÜN DOSYASI',0),('ÜRÜN:',2),('Tiger Zip Hoodie',3),('Sırtı kaplan ve çiçek nakışlı',4),('KATEGORİ:',6),('Çift fermuarlı hoodie',7),('Sınırlı üretim',8)]
    for t,i in T:d.text((270,250+i*66),t,font=fo('SpaceMono_400Regular.ttf',48),fill=(22,22,26))
    l=lg.resize((380,int(lg.height*380/lg.width)),Image.LANCZOS);k=Image.new('RGB',l.size,(18,18,22));q.paste(k,(2*pw-270-380,ph-300),l.point(lambda v:255-v));d.text((270,ph-270),'24',font=fo('SpaceMono_400Regular.ttf',48),fill=(22,22,26));q.save('tex/n9.png')
if __name__=='__main__':
    with PX(3) as p:
        d=p.submit(dergi);print(list(p.map(sayfa,range(5))));d.result()
    O=Image.new('RGB',(2000,1180),(90,90,90))
    for n in range(5):q=Image.open(f'tex/n5{n}.png');q.thumbnail((395,560));O.paste(q,(n*400,0))
    q=Image.open('tex/n9.png');q.thumbnail((880,600));O.paste(q,(0,570));O.save('t8.jpg')
