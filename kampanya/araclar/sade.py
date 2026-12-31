"""Sade urun karesi: tek gercek fotograf, urun tam, fotograf duzeltme, iki minik yazi. 2000x3000
python3 sade.py anahtar kaynak tip(st=studyo, gn=gunes isigi) [xmerkez]"""
import cv2,numpy as np,sys
from PIL import Image,ImageDraw
import txt
def isle(src,out,tip,cx=.5,dy=.35,alt=False,zoom=1):
    I=np.asarray(Image.open(src).convert('RGB')).astype('f4')/255
    h,w=I.shape[:2];r=2/3
    if zoom>1: a,b=int(h/zoom),int(w/zoom);y=int((h-a)*dy);x=int((w-b)*cx);I=I[y:y+a,x:x+b];h,w=I.shape[:2]
    if w/h>r: nw=int(h*r);x=int(np.clip(w*cx-nw/2,0,w-nw));I=I[:,x:x+nw]
    else: nh=int(w/r);y=int((h-nh)*dy);I=I[y:y+nh]
    I=cv2.resize(I,(2000,3000),interpolation=cv2.INTER_AREA if I.shape[1]>2000 else cv2.INTER_LANCZOS4)
    L=np.clip(I,0,1)**2.2
    s=cv2.resize(I,(200,300),interpolation=cv2.INTER_AREA);mx,mn=s.max(2),s.min(2)
    if tip=='st':   # fonu esitle: duvarin isik dagilimini olc, butun kareyi ona gore duzelt (urun, ten ve fon ayni dogru isiga gelir)
        g=np.hypot(cv2.Sobel(s.mean(2),5,1,0),cv2.Sobel(s.mean(2),5,0,1));m=((mx-mn)<.07)&(s.mean(2)>.62)&(g<.09)
        m=cv2.erode(m.astype('u1'),np.ones((5,5)));_,lb=cv2.connectedComponents(m);ks={lb[2:,2].max(),lb[2:,-3].max()}|set(np.unique(lb[:200,2:12]))|set(np.unique(lb[:200,-12:-2]))
        m=np.isin(lb,list(ks-{0}));yy,xx=np.mgrid[-1:1:300j,-1:1:200j];B=np.stack([np.ones_like(xx),xx,yy,xx*yy,xx*xx,yy*yy],-1).astype('f4')
        S=cv2.resize(L,(200,300),interpolation=cv2.INTER_AREA);F=np.stack([(B@np.linalg.lstsq(B[m],S[m][:,c],rcond=None)[0]) for c in range(3)],-1)
        T=(np.array([238,236,232])/255)**2.2;G=np.clip(T/np.maximum(F,.05),.75,1.75);L=L*cv2.resize(G.astype('f4'),(2000,3000),interpolation=cv2.INTER_CUBIC)
    elif tip=='gn': # gunes alan duvari notr sicak beyaza getir, golgeyi hafif ac
        m=((mx-mn)<.16)&(mx>np.percentile(mx,70));S=cv2.resize(L,(200,300),interpolation=cv2.INTER_AREA);w_=np.median(S[m],0);T=(np.array([240,236,228])/255)**2.2
        L=L*(1+(T/w_-1)*.8);y=L.mean(2);L=L*(1+.28*np.exp(-y/.10)*np.clip(y/.03,0,1))[...,None]
    X=np.where(L>.8,.8+.2*(1-np.exp(-(L-.8)/.2)),L);I=np.clip(X,0,1)**(1/2.2)
    lab=cv2.cvtColor(I.astype('f4'),cv2.COLOR_RGB2LAB);l=lab[...,0]
    base=cv2.bilateralFilter(cv2.resize(l,(500,750)),9,12,12);base=cv2.resize(cv2.GaussianBlur(base,(0,0),6),(2000,3000))
    l=l+.16*(l-base); l=l+.55*(l-cv2.GaussianBlur(l,(0,0),1.3)); l=l+2.2*np.sin((l-50)/50*np.pi)*.8     # kumas dokusu, netlik, hafif kontrast
    lab[...,0]=np.clip(l,0,100);lab[...,1:]*=1.05
    I=np.clip(cv2.cvtColor(lab,cv2.COLOR_LAB2RGB),0,1);im=Image.fromarray((I*255+.5).astype('u1'))
    f=txt.F('SemiBold',30);Y=2930 if alt else 116
    for x,t,a,tr in((80,'ZAEE','l',15),(1920,'zaeegiyim.com.tr','r',3)):
        m=Image.new('L',im.size,0);txt.line(ImageDraw.Draw(m),x,Y,t,f,tr,a);bg=np.asarray(im.crop((x if a=='l' else 1600,Y-36,x+320 if a=='l' else 1920,Y+14))).mean()
        im.paste((38,36,34) if bg>150 else (246,243,238),(0,0),m)
    im.save(out,quality=94,subsampling=0)
D='sade2' if __import__('os').environ.get('L2') else 'sade'
import os;LST=open('l2.txt').read().strip() if os.environ.get('L2') else '''029-sunset-valley/bugday 29/09 gn .5
031-hrs-sarmasik/beyaz 31/00 gn .5
031-hrs-sarmasik/siyah 31/04 gn .5
032-keten-gomlek/beyaz 32/02 st .5
032-keten-gomlek/siyah 32/08 st .5
032-keten-gomlek/kobalt-mavi 32/18 st .5
032-keten-gomlek/bugday 32/28 st .5
032-keten-gomlek/baby-blue 32/36 gn .5
032-keten-gomlek/koyu-kahverengi 32/37 st .5
032-keten-gomlek/pembe 32/48 dis .5
032-keten-gomlek/bordo 32/52 st .5
033-keten-pantolon/bugday 33/02 st .5
033-keten-pantolon/siyah 33/10 st_ .5
033-keten-pantolon/beyaz 33/15 st .5
033-keten-pantolon/kobalt-mavi 33/23 st .5
033-keten-pantolon/haki-yesil 33/36 st .5
033-keten-pantolon/koyu-kahverengi 33/42 gn .5
034-sandstorm/beyaz 34/01 gn .5
034-sandstorm/siyah 34/05 gn .5
035-cherry/siyah 35/01 gn .5
024-sarmasik/siyah 24/00 gn .5
029-sunset-valley/beyaz 29/00 gn .5
017-fitilli-atlet/gri 17/17 st .5
026-hrs-tasli/siyah 26/01 gn .5
027-from-the-future/siyah 27/05 gn .5
019-kapusonlu-puffer/cam-yesili 19/06 gn .5
021-hrdstnwyrk/beyaz 21/04 gn .5
027-from-the-future/beyaz 27/12 gn .5'''
def bir(l):
    k,s,t,c,*q=l.split();dy,z=map(float,q or (.35,1));u,n=s.split('/');isle(f'u{u}/src/{n}.webp',f'{D}/{k.replace("/","_")}.jpg',t.rstrip('_'),float(c),dy=dy,zoom=z,alt=t.endswith('_'))
if __name__=='__main__':
    from multiprocessing import Pool;cv2.setNumThreads(1);q=sys.argv[1:]
    J=[l for l in LST.split('\n') if not q or any(x in l for x in q)]
    with Pool(4) as p: p.map(bir,J)
    W=Image.new('RGB',(7*280,((len(J)+6)//7)*420))
    for i,l in enumerate(J): W.paste(Image.open(f'{D}/{l.split()[0].replace("/","_")}.jpg').resize((276,414)),(i%7*280,i//7*420))
    W.save(D+'.jpg')
