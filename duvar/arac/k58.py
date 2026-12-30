import sys;sys.path.insert(0,'.')
from kagit import *
S='starfang-premium-oversize-hoodie'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1650;z=Kagit(W,H,seed=581);w,h=840,1050
for j,(i,cx,cy,g) in enumerate(((0,.50,.50,.92),(2,.50,.45,.95),(0,.50,.44,.56),(3,.50,.42,.90))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_LANCZOS4);px,py=130+j*900,460
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('aplike',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(420,334),(680,324)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k58.png');Image.fromarray(F_).save('tex/k58f.png')
Image.fromarray(A).resize((1100,478)).save('t6.jpg')

# --- aplike dış hatları
import pickle
a=al(S,0);H0,W0=a.shape[:2];ko=990/(.9*W0)
def cik(x0,y0,x1,y1,mn,kes=None):
    b=a[int(.25*H0+y0/ko):int(.25*H0+y1/ko),int(.05*W0+x0/ko):int(.05*W0+x1/ko)];g=cv2.cvtColor(b,cv2.COLOR_RGB2GRAY);g=cv2.resize(g,None,fx=6,fy=6,interpolation=cv2.INTER_CUBIC);g=cv2.GaussianBlur(g,(0,0),3.2);m=np.uint8(g>128);
    if kes is not None:cv2.fillPoly(m,[np.int32(kes)],0)
    n,l,st,_=cv2.connectedComponentsWithStats(m);O=[]
    h,w=m.shape
    for i in range(1,n):
        x,y,ww,hh,ar=st[i]
        if ar<mn or x<=0 or y<=0 or x+ww>=w or y+hh>=h:print('at',st[i]);continue
        c=max(cv2.findContours(np.uint8(l==i),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0].astype('f8');O.append(c)
    return O,m
G,m1=cik(255,200,745,425,1500);A_,m2=cik(735,425,925,825,4000,[((x-1088)/.4318,y/.4318) for x,y in[(1471,-5),(1478,40),(1510,330),(1480,428),(1503,455),(1524,497),(1529,610),(1527,675),(1480,1005),(1700,1005),(1700,-5)]])
print(len(G),len(A_));pickle.dump((G,A_,m1.shape,m2.shape),open('tex/k58.pkl','wb'))
O=Image.new('RGB',(1800,1100));O.paste(Image.fromarray(A).resize((1100,478)),(0,0));Q=Image.fromarray(m1*255);Q.thumbnail((1100,600));O.paste(Q,(0,490));Q=Image.fromarray(m2*255);Q.thumbnail((600,1000));O.paste(Q,(1120,0));O.save('t6.jpg')
