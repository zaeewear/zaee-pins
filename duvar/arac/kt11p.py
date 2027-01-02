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
from ps8 import P
W,H=2480,3508
def sayfa(n):
    im=np.full((H,W,3),255,'f4');E=[]
    for j,(s,i,ad,ac) in enumerate(P[n]):
        c=kes(bul(s),i);cx=470+(j%3)*770;y0=560+(j//3)*930;bw,bh=590,(700 if n==3 else 620);k=min(bw/c.shape[1],bh/c.shape[0]);c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);h,w=c.shape[:2];x=int(cx-w/2);y=int(y0+(bh-h));im[y:y+h,x:x+w]=np.minimum(im[y:y+h,x:x+w],c);E.append((cx-265,y0+bh+34,ad,ac))
    q=Image.fromarray(np.uint8(im));d=ImageDraw.Draw(q)
    for x,y,a,b in E:d.text((x,y),a,font=fo('Jost.ttf',50,650),fill=(16,16,18));d.text((x,y+58),b,font=fo('Jost.ttf',42,400),fill=(28,28,30))
    d.text((205,170),'ZAEE',font=fo('Jost.ttf',46,650),fill=(16,16,18));d.text((205,226),'www.zaeegiyim.com.tr',font=fo('Jost.ttf',42,400),fill=(28,28,30));l=lg.resize((430,int(lg.height*430/lg.width)),Image.LANCZOS);q.paste(l.convert('RGB'),(W-205-430,175));d.text((W-205,H-150),f'{n+1}/5',font=fo('Jost.ttf',46,400),fill=(28,28,30),anchor='rm')
    q.save(f'tex/e3{n}.png');return n
def dergi():
    pw,ph=2700,3700;Y,X=np.mgrid[:ph,:2*pw].astype('f4');u=(X%pw)/pw;sol=X<pw;v=np.where(sol,u,1-u);B=lambda c,k:np.exp(-((u-c)/k)**2);g=.66-.05*np.clip(Y/ph-.3,0,1);g=g+np.where(sol,.17*B(.05,.06)+.24*B(.71,.10)+.10*B(.45,.25)-.16*B(1.0,.07),.24*B(.24,.055)+.10*B(.62,.25)-.12*B(0,.05)+.05*B(1,.1));g=np.minimum(g,.97);im=np.repeat(g[...,None],3,2)*np.array([.985,.99,1.],'f4')
    for i,cx,cy,w,r in((3,1500,2330,2150,-9),(2,pw+1350,2180,2060,0)):
        s=bul('tiger-nakisli-limited');a=al(s,i)[...,:3];m=urunmaske(a);ys,xs=np.where(m);a=a[ys.min()-20:ys.max()+20,xs.min()-20:xs.max()+20];m=m[ys.min()-20:ys.max()+20,xs.min()-20:xs.max()+20];k=w/a.shape[1];M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),r,k);M[0,2]+=cx-a.shape[1]/2;M[1,2]+=cy-a.shape[0]/2
        A=cv2.warpAffine(a.astype('f4')/255,M,(2*pw,ph),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);al_=cv2.GaussianBlur(cv2.warpAffine(cv2.erode(m,np.ones((5,5),np.uint8)).astype('f4'),M,(2*pw,ph)),(0,0),1.3);sh=cv2.GaussianBlur(np.roll(al_,(40,26),(0,1)),(0,0),60);im*=(1-.20*sh)[...,None];im=im*(1-al_[...,None])+A*al_[...,None]
    q=Image.fromarray(np.uint8(im.clip(0,1)*255));d=ImageDraw.Draw(q);T=[('ZAEE ÜRÜN DOSYASI',0),('ÜRÜN:',2),('Tiger Zip Hoodie',3),('Sırtı kaplan ve çiçek nakışlı',4),('KATEGORİ:',6),('Çift fermuarlı hoodie',7),('Sınırlı üretim',8)]
    for t,i in T:d.text((270,250+i*66),t,font=fo('SpaceMono_400Regular.ttf',48),fill=(22,22,26))
    l=lg.resize((380,int(lg.height*380/lg.width)),Image.LANCZOS);k=Image.new('RGB',l.size,(18,18,22));q.paste(k,(2*pw-270-380,ph-300),l.point(lambda v:255-v));d.text((270,ph-270),'24',font=fo('SpaceMono_400Regular.ttf',48),fill=(22,22,26));q.save('tex/n9.png')
if __name__=='__main__':
    with PX(2) as p:list(p.map(sayfa,range(5)))
    O=Image.new('RGB',(2000,570),(90,90,90))
    for n in range(5):q=Image.open(f'tex/e3{n}.png');q.thumbnail((395,560));O.paste(q,(n*400,0))
    O.save('kt11p.jpg')
