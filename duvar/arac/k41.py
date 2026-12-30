import sys;sys.path.insert(0,'.')
from kagit import *
S='tasli-kanat-oversize-premium-tisort';rng=np.random.default_rng(41)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3000,2080;z=Kagit(W,H,seed=411)
def kes(i):
    a=al(S,i);n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(cv2.GaussianBlur(a,(0,0),.6).min(2)>200),connectivity=4);k=np.ones(a.shape[:2],'u1')
    for q in range(1,n):
        x,y,w,h,ar=st[q]
        if x==0 or y==0 or x+w==a.shape[1]:k[l==q]=0
    n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());ys,xs=np.where(k);e=14;return a[ys.min()-e:ys.max()+e,xs.min()-e:xs.max()+e],k[ys.min()-e:ys.max()+e,xs.min()-e:xs.max()+e]
for i,cx in((7,775),(8,2225)):
    a,k=kes(i);f=1400/a.shape[0];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),1.5)>.5);px,py=int(cx-w/2),500;print(h,w)
    z.F[py:py+h,px:px+w]=np.dstack([a/255.,cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')).astype('f4'),(0,0),1.1)])
    Y,X=np.mgrid[:h,:w].astype('f4');kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((4,4),'u1')).astype('f4'),(0,0),1.);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();K=np.maximum(cv2.remap(kn,X+j*4+6,Y+j*2,1),cv2.remap(kn,X-j*3-5,Y-3,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('röntgen',150,80,235,rot=2,kal=700,koyu=1);z.cizgi([(160,365),(420,354),(780,336)],6,.95,tek=2);z.logo(lg,2420,165,420)
A,F_=z.bas();Image.fromarray(A).save('tex/k41.png');Image.fromarray(F_).save('tex/k41f.png')
# --- film
a,k=kes(8);h0,w0=a.shape[:2];g=a.max(2).astype('f4');q=3.2;ic=cv2.erode(k,np.ones((25,25),'u1'));y0=int(.085*h0);g*=ic;g[:y0]=0
d0=cv2.resize(g,None,fx=q,fy=q,interpolation=cv2.INTER_CUBIC);K_=cv2.resize(k,None,fx=q,fy=q,interpolation=cv2.INTER_LINEAR);dot=np.clip((d0-105)/90,0,1)
r_=int(5.2*q);bn=cv2.morphologyEx(np.uint8(dot>.5),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(2*r_+1,)*2));bn=cv2.dilate(bn,cv2.getStructuringElement(2,(7,7)));bn=np.uint8(cv2.GaussianBlur(bn.astype('f4'),(0,0),7)>.45);n,l,st,_=cv2.connectedComponentsWithStats(bn)
for i in range(1,n):
    if st[i,4]<700:bn[l==i]=0
ys,xs=np.where(bn);cx=(xs.min()+xs.max())//2;cy=(ys.min()+ys.max())//2;hh=int((ys.max()-ys.min())*1.20);ww=int(hh*.80);print('film',ww,hh,cx,cy)
M=np.float32([[1,0,ww/2-cx],[0,1,hh/2-cy]]);wa=lambda x:cv2.warpAffine(x,M,(ww,hh));dot=wa(dot);bn=wa(bn);T=wa(K_)
def gz(s):
    k_=max(1,int(s/3));g=cv2.GaussianBlur(cv2.resize(rng.normal(0,1,(hh//k_+2,ww//k_+2)).astype('f4'),(ww,hh),interpolation=cv2.INTER_CUBIC),(0,0),max(s,.6));return g/g.std()
Y,X=np.mgrid[:hh,:ww].astype('f4');D=cv2.distanceTransform(bn,cv2.DIST_L2,5);kab=np.exp(-((D-5)/5)**2);dolu=1-np.exp(-D/9)
kemik=bn*(.30*kab+.36*dolu+.045*gz(2.2)+.05*gz(7)).clip(0,1);kemik=cv2.GaussianBlur(kemik.astype('f4'),(0,0),1.8);hale=cv2.GaussianBlur(kemik,(0,0),26)*.45
kum=np.uint8(T>0);dk=cv2.distanceTransform(kum,cv2.DIST_L2,5);kat=.055+.05*np.exp(-dk/90)+.10*np.exp(-((dk-26)/4)**2)*0+.018*gz(120)+.012*gz(30)
L=.035+kum*kat+hale+kemik*.92+cv2.GaussianBlur(dot,(0,0),1.1)*.36
L=1-np.exp(-L*1.55);L+=.010*gz(.8)+.006*gz(2);L*=1-.18*(((X-ww/2)/ww)**2+((Y-hh/2)/hh)**2)
L=L.clip(0,1);R=np.dstack([np.interp(L,[0,.15,.5,1],c) for c in([.008,.045,.42,.97],[.016,.085,.55,.985],[.040,.165,.68,1.0])]).astype('f4')
im=Image.fromarray(np.uint8((R**(1/1.15)*255).clip(0,255)));d=ImageDraw.Draw(im);ff=lambda s:ImageFont.truetype('fonts/Jost.ttf',s);u=ww/1000
q_=lg.resize((int(150*u),int(150*u*lg.height/lg.width)));im.paste((226,238,246),(int(48*u),int(46*u)),q_.point(lambda v:255-v))
for t,y in(('SIRT / OMURGA + KANAT',92),('TAŞLI BASKI',120)):d.text((48*u,y*u),t,font=ff(int(20*u)),fill=(190,208,220))
d.text((ww-90*u,46*u),'R',font=ff(int(58*u)),fill=(240,248,252));d.rounded_rectangle((ww-104*u,44*u,ww-46*u,112*u),8*u,outline=(240,248,252),width=int(3*u))
for i in range(11):d.line((ww-40*u,(300+i*60)*u,ww-(62 if i%5==0 else 52)*u,(300+i*60)*u),fill=(190,208,220),width=int(2.4*u))
al_=Image.new('L',im.size,0);ImageDraw.Draw(al_).rounded_rectangle((0,0,ww-1,hh-1),30*u,fill=255);im.putalpha(al_);im.save('tex/k41r.png');print(im.size)
O=Image.new('RGB',(2100,1250));O.paste(Image.fromarray(A).resize((1100,763)),(0,0));p=im.convert('RGB');p.thumbnail((1000,1250));O.paste(p,(1100,0));O.save('t6.jpg')
