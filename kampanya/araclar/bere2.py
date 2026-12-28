"""1020 Bordo, ikinci tasarim: orgu semasi. Berenin kendi deseni ilmek ilmek karelere cevrilir. python3 bere2.py"""
import sys
from seri31 import *
from PIL import Image as Im
def yap(src='00',out='bere-bordo-orgu',C2=(104,14,28),KG=(240,232,218),t=('STITCH','BY STITCH'),s='BURGUNDY'):
    I=np.asarray(Im.open(f'u1020/src/{src}.webp').convert('RGB'));m=(I.min(2)<236).astype('u1');_,lb,st,_=cv2.connectedComponentsWithStats(m);j=1+np.argmax(st[1:,4]);x,y,w,h=st[j][:4]
    z=(lb==j).astype('u1');cn,_=cv2.findContours(z,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);z[:]=0;cv2.drawContours(z,cn,-1,1,-1)
    P=I[y:y+h,x:x+w].astype('f4')/255;Z=z[y:y+h,x:x+w].astype('f4')
    e=18*S;n=52;r=int(n*h/w)                       # sema: n ilmek genislik
    sh=cv2.resize(Z,(n,r),interpolation=cv2.INTER_AREA)>.5
    st_=cv2.resize(((P.min(2)>.42)&(Z>.5)).astype('f4'),(n,r),interpolation=cv2.INTER_AREA)>.46
    kg=np.array(KG,'f4')/255;c2=np.array(C2,'f4')/255
    C=np.ones((H,W,3),'f4')*kg
    X0,Y0=3*e,6*e
    for i in range(r):
        for k in range(n):
            if sh[i,k]:
                a,b=X0+k*e,Y0+i*e;C[b:b+e,a:a+e]=c2 if st_[i,k] else kg*.90+c2*.10
    for q in range(0,W,e): C[:,q:q+(3 if (q//e)%10==0 else 2)]*=(.80 if (q//e)%10==0 else .90)
    for q in range(0,H,e): C[q:q+(3 if (q//e)%10==0 else 2)]*=(.80 if (q//e)%10==0 else .90)
    # gercek bere
    ww=670*S;hh=int(h*ww/w);zz=cv2.GaussianBlur(cv2.erode(Z,np.ones((5,5)),borderValue=0),(0,0),.8)
    pad=lambda a:cv2.copyMakeBorder(a,8,8,8,8,cv2.BORDER_REPLICATE if a.ndim==3 else cv2.BORDER_CONSTANT)
    P2,Z2=pad(P),pad(zz);sc=ww/w;M=cv2.getRotationMatrix2D((P2.shape[1]/2,P2.shape[0]/2),7,sc);M[:,2]+=np.array([694*S-P2.shape[1]/2,808*S-P2.shape[0]/2])
    i=cv2.warpAffine(P2,M,(W,H),flags=cv2.INTER_CUBIC);A=np.clip(cv2.warpAffine(Z2,M,(W,H),flags=cv2.INTER_LINEAR),0,1)
    for d,b,o in((8,8,.35),(34,38,.34)): C*=(1-o*cv2.GaussianBlur(np.roll(np.roll(A,d*S,0),-d*S//3,1),(0,0),b*S))[...,None]
    C=C*(1-A[...,None])+np.clip(i,0,1)*A[...,None]
    f=fit('Anton-Regular.ttf',t[1],560*S)
    # yazi seridi
    y0=1190*S;C[y0:]=c2
    C=ink(C,mask(lambda d:d.text((38*S,1300*S),'STITCH BY STITCH',font=fit('Anton-Regular.ttf','STITCH BY STITCH',600*S),fill=255,anchor='ls')),kg*255).astype('f4')
    def yaz(im):
        d=ImageDraw.Draw(im);dk=tuple(int(v*255) for v in c2);k=tuple(KG);F_=txt.F
        def l(x,y,tx,a,c,sz=17,tr=2.4):
            m=Image.new('L',im.size,0);txt.line(ImageDraw.Draw(m),x*S,y*S,tx,F_('SemiBold',sz*S),tr*S,a);im.paste(c,(0,0),m)
        l(40,60,'STAR PREMIUM BEANIE','l',dk);l(1040,60,s,'r',dk)
        l(1040,1262,'ZAEE','r',k,17,6);l(1040,1298,'zaeegiyim.com.tr','r',k,17,1.6)
    finish(C,out,yaz)
if __name__=='__main__': yap()
