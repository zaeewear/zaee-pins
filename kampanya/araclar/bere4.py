"""1020 Pembe, ikinci tasarim: cikartma sayfasi. Bere ve uzerindeki yildizin parcalari beyaz kenarli cikartma olur. python3 bere4.py"""
from seri31 import *
from PIL import Image as Im
def yap(src='03',out='bere-pembe-sticker',BG=(24,23,27),PK=(236,74,130),t='STICK WITH IT',s='PINK'):
    I=np.asarray(Im.open(f'u1020/src/{src}.webp').convert('RGB'));m=(I.min(2)<236).astype('u1');_,lb,st,_=cv2.connectedComponentsWithStats(m);j=1+np.argmax(st[1:,4]);x,y,w,h=st[j][:4]
    z=(lb==j).astype('u1');cn,_=cv2.findContours(z,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);z[:]=0;cv2.drawContours(z,cn,-1,1,-1)
    p=60;P=cv2.copyMakeBorder(I[y:y+h,x:x+w],p,p,p,p,cv2.BORDER_REPLICATE).astype('f4')/255;Z=cv2.copyMakeBorder(z[y:y+h,x:x+w],p,p,p,p,cv2.BORDER_CONSTANT).astype('f4')
    Z=cv2.erode(Z,np.ones((5,5)))
    C=flat(BG)
    # kaygan arka kagit: ince capraz kesik cizgi
    g=22*S;C*=(1+.55*((((xx+yy)%g)<1.6*S)))[...,None].astype('f4')
    def koy(C,P_,Z_,ww,cx,cy,ang,b,parlak=True):
        hh,w0=Z_.shape;sc=ww*S/w0;M=cv2.getRotationMatrix2D((w0/2,hh/2),ang,sc);M[:,2]+=np.array([cx*S-w0/2,cy*S-hh/2])
        src_=cv2.GaussianBlur(P_,(0,0),.42/sc) if sc<.8 else P_
        i=cv2.warpAffine(src_,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);a=np.clip(cv2.warpAffine(cv2.GaussianBlur(Z_,(0,0),max(.8,.42/sc)),M,(W,H)),0,1)
        dt=cv2.distanceTransform((a<.5).astype('u1'),cv2.DIST_L2,5);B=np.clip(b*S-dt+.5,0,1)      # beyaz kesim payi
        for d,bl,o in((3,3,.5),(12,14,.45)): C=C*(1-o*cv2.GaussianBlur(np.roll(np.roll(B,d*S,0),d*S//3,1),(0,0),bl*S))[...,None]
        C=C*(1-B[...,None])+B[...,None]*np.array((.975,.97,.965),'f4');C=C*(1-a[...,None])+np.clip(i,0,1)*a[...,None]
        if parlak:                                              # folyo parlamasi
            k=np.exp(-(((xx-cx*S)*.86+(yy-cy*S)*.5+ww*.20*S)/(ww*.055*S))**2)*.13;C=C+(1-C)*(k*B)[...,None]
        return C.astype('f4')
    # yildiz parcalari: urun fotografindaki beyaz orgu
    wh=((P.min(2)>.62)&(Z>.5)).astype('u1');wh=cv2.morphologyEx(wh,cv2.MORPH_CLOSE,np.ones((9,9)));n,lb,st,_=cv2.connectedComponentsWithStats(wh)
    top=int(st[1:,4].max()*0+Z.shape[0]*.86);par=[k for k in range(1,n) if st[k,4]>4000 and st[k,1]<top]
    yz=np.isin(lb,par).astype('f4');ys,xs=np.where(yz>.5);sl=(slice(max(0,ys.min()-40),ys.max()+40),slice(max(0,xs.min()-40),xs.max()+40))
    def yildiz(renk,cx,cy,ww,ang):
        nonlocal C;Q=np.empty(P[sl].shape,'f4');lum=P[sl].mean(2);lum=lum/np.percentile(lum[yz[sl]>.5],70);Q[:]=np.array(renk,'f4')/255;Q*=np.clip(lum,.6,1.05)[...,None];C=koy(C,Q,yz[sl],ww,cx,cy,ang,9)
    yildiz(PK,190,246,290,14);yildiz((214,214,220),912,982,280,-16)
    C=koy(C,P,Z,250,888,214,-13,9);C=koy(C,P,Z,240,186,1006,12,9)
    C=koy(C,P,Z,760,540,612,5,17)
    # baslik cikartmasi
    f=fit('Unbounded.ttf',t,860*S,[900]);A=mask(lambda d:d.text((W/2,1232*S),t,font=f,fill=255,anchor='ms')).astype('f4')/255
    dt=cv2.distanceTransform((A<.5).astype('u1'),cv2.DIST_L2,5);B=np.clip(13*S-dt+.5,0,1)
    C=C*(1-.5*cv2.GaussianBlur(np.roll(B,8*S,0),(0,0),9*S))[...,None];C=C*(1-B[...,None])+B[...,None]*.97;C=ink(C,(A*255).astype('u1'),PK).astype('f4')
    def yaz(im):
        def l(x,y,tx,al,sz=17,tr=2.4):
            m=Im.new('L',im.size,0);txt.line(ImageDraw.Draw(m),x*S,y*S,tx,txt.F('SemiBold',sz*S),tr*S,al);im.paste((248,244,242),(0,0),m)
        l(40,60,'STAR PREMIUM BEANIE','l');l(1040,60,s,'r');l(40,1316,'ZAEE','l',18,7);l(1040,1316,'zaeegiyim.com.tr','r',17,1.6)
    finish(C,out,yaz)
if __name__=='__main__': yap()
