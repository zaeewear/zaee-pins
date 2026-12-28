"""python3 kombin.py <kombin.json> <gorsel klasoru> <cikti klasoru> [no ...]  Beyaz zemin, mankensiz katalog kombini, 2000x3000."""
import json,sys,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
S=2;W,H=1000*S,1500*S
def tur(x):
    s=x['slug']
    for k,t in(('beanie','bere'),('crossbody','canta'),('okul-cantasi','sirt'),('gozluk','gozluk'),('parfume','parfum'),('kolye','kolye'),('bileklik','bileklik'),('mug','kupa')):
        if k in s:return t
GEN=dict(bere=225,canta=235,sirt=250,gozluk=205,parfum=150,kolye=190,bileklik=140,kupa=190)
def al(kl,i):
    a=np.asarray(Image.open(f'{kl}/{i}.webp').convert('RGB')).astype('f4')
    h,w=a.shape[:2];b=max(4,w//60)
    bg=np.median(np.concatenate([a[:b,:].reshape(-1,3),a[:,:b].reshape(-1,3),a[:,-b:].reshape(-1,3)]),0)
    a=np.clip(a/(bg-1.0),0,1)
    m=(a.min(2)<.965).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),'u1'))
    n,l,st,_=cv2.connectedComponentsWithStats(m);k=[j for j in range(1,n) if st[j][4]>w*h*2e-5]
    x0=min(st[j][0] for j in k);y0=min(st[j][1] for j in k);x1=max(st[j][0]+st[j][2] for j in k);y1=max(st[j][1]+st[j][3] for j in k)
    p=4;return a[max(0,y0-p):y1+p,max(0,x0-p):x1+p]
def koy(C,a,x,y,w,h=None):
    """w genislige sigdir (h verilirse ust sinir), x merkez, y ust; carpma karisimi"""
    r=w*S/a.shape[1]
    if h:r=min(r,h*S/a.shape[0])
    nw,nh=round(a.shape[1]*r),round(a.shape[0]*r)
    b=np.asarray(cv2.resize(a,(nw,nh),interpolation=cv2.INTER_AREA if r<1 else cv2.INTER_LANCZOS4)).clip(0,1)
    if r>1.15:b=np.clip(b+.35*(b-cv2.GaussianBlur(b,(0,0),1.6)),0,1)
    X,Y=round(x*S-nw/2),round(y*S);C[Y:Y+nh,X:X+nw]*=b;return nw/S,nh/S
IN='/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'
F=lambda k,p:ImageFont.truetype(IN%k,round(p*S))
KOYU,GRI,CIZ=(24,24,24),(118,118,118),(150,150,150)
def notyaz(d,x,y,n,L,anc='l',cizgi=None):
    """kucuk urun notu: numara, ad, sonra gri satirlar"""
    ax=lambda t,f:x*S-(d.textlength(t,font=f)/2 if anc=='m' else 0)
    if n: d.text((x*S,y*S),n,font=F('Regular',11.5),fill=GRI,anchor='ls');y+=19
    f=F('Medium',15);d.text((ax(L[0],f),y*S),L[0],font=f,fill=KOYU,anchor='ls')
    f=F('Regular',13)
    for t in L[1:]:y+=18.5;d.text((ax(t,f),y*S),t,font=f,fill=GRI,anchor='ls')
    return y
def kenar(C,y,x0,x1):
    """y satirinda parcanin sag kenari (1000'lik olcek)"""
    r=np.where(C[round(y*S),round(x0*S):round(x1*S)].min(1)<.975)[0];return x0+r.max()/S
def yap(o,kl,cik):
    C=np.ones((H,W,3),'f4')
    u=al(kl,o['ust']['img']);a=al(kl,o['alt']['img'])
    # ORAN: alt parca hep ayni boyda ve kompozisyonun agirligi; ust ona gore olculur (~0.60, kapusonlu ~0.64)
    TABAN,AB,ARA=1398,850,8
    kap='hoodie' in o['ust']['slug'];oran=o['ust'].get('oran',.64 if kap else .595)
    r=min(530/a.shape[1],AB/a.shape[0]);ah=a.shape[0]*r;aw=a.shape[1]*r
    r=min(aw*1.06/u.shape[1],AB*oran/u.shape[0],(TABAN-ah-ARA-46)/u.shape[0]);uw,uh=u.shape[1]*r,u.shape[0]*r
    CX=318;ay=TABAN-ah;uy=ay-ARA-uh
    koy(C,u,CX,uy,uw);koy(C,a,CX,ay,aw)
    A=[(al(kl,x['img']),GEN[tur(x)],x) for x in o['aks']]
    y0,y1=570,1398;boy=lambda:[w*i.shape[0]/i.shape[1]+48 for i,w,_ in A]
    while (y1-y0-sum(boy()))/(len(A)-1)<34: A=[(i,w*.97,x) for i,w,x in A]
    hs=boy();bos=(y1-y0-sum(hs))/(len(A)-1);y=y0;yer=[]
    for (i,w,x),h in zip(A,hs):
        koy(C,i,812,y,w);yer.append((y+h-48,x));y+=h+bos
    im=Image.fromarray((C*255+.5).astype('u1'));d=ImageDraw.Draw(im)
    def cizgi(x0,y,x1):
        d.line([(x0*S,y*S),(x1*S,y*S)],fill=CIZ,width=S);d.ellipse([(x0-4.5)*S,(y-4.5)*S,(x0+4.5)*S,(y+4.5)*S],fill=(255,255,255));d.ellipse([(x0-2.8)*S,(y-2.8)*S,(x0+2.8)*S,(y+2.8)*S],fill=KOYU)
    # ust notu: sag ustteki bosluk
    TX=705;ty=uy+uh*.40;k=kenar(C,ty,CX,CX+330);cizgi(k-14,ty,TX-14)
    notyaz(d,TX,ty+4,'',o['ust']['not'])
    # alt notu: bel hizasi, parcanin sagi
    by=ay+62;k=kenar(C,by,CX,CX+330);n=max(kenar(C,by+q,CX,CX+330) for q in range(0,66,6))+26;cizgi(k-14,by,n-10);notyaz(d,n,by+4,'',o['alt']['not'])
    for y,x in yer: notyaz(d,812,y+26,'',x['not'],'m')
    # kunye
    d.text((952*S,60*S),f"KOMBİN {o['no']:02d}",font=F('Medium',13),fill=KOYU,anchor='rs')
    d.text((952*S,78*S),'ZAEE Outfit Ideas',font=F('Regular',12),fill=GRI,anchor='rs')
    d.text((W/2,1456*S),'WWW.ZAEEGIYIM.COM.TR',font=F('Regular',27),fill=(17,17,17),anchor='mm')
    im.save(f"{cik}/{o['no']:03d}-{o['ad']}.jpg",quality=93,subsampling=0)
if __name__=='__main__':
    J=json.load(open(sys.argv[1]));os.makedirs(sys.argv[3],exist_ok=True);n=set(map(int,sys.argv[4:]))
    from multiprocessing import Pool
    with Pool(4) as p:p.starmap(yap,[(o,sys.argv[2],sys.argv[3]) for o in J if not n or o['no'] in n])
