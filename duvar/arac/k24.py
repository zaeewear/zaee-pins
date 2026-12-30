import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='star-nakisli-premium-oversize-cropped-zipper'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3000,3350;z=Kagit(W,H,seed=241)
def koy(i,w_,x,y,b1,b2,sd):
    a,m,L,R=hazir(S,i,w_,3,seed=sd,**(dict(golge=8) if i==4 else {}));m=np.uint8(nd.binary_fill_holes(m));L,R=bolge(a,m,3);
    k=1 if i in(7,4) else 3;L,R=bolge(a,m,k);R=[tuple(np.median(a[cv2.erode(m,np.ones((25,25)))>0],0))] if k==1 else R
    if k==1:
        g=a.astype('f4').mean(2);mm=m.astype('f4');bl=lambda q,s_:cv2.GaussianBlur(q*mm,(0,0),s_)/(cv2.GaussianBlur(mm,(0,0),s_)+1e-3);sg=w_/90;hp=bl(g,w_/900)-bl(g,sg);e=np.clip(205+hp*9,20,255)*mm+255*(1-mm);e=np.uint8(np.dstack([e]*3))
    else:e=a
    z.gecis(e,m,L,R,x,y,b1=b1,b2=b2,eg_=.08,seed=sd);h_,ww=m.shape;z.F[y:y+h_,x:x+ww,:3]=a/255.;print(i,R,m.shape);return m.shape
koy(7,1850,575,470,.24,.42,4)
for q,i in enumerate((0,4,5,6)):koy(i,640,110+q*713,2530,.10,.22,11+q)
z.yazi('yıldız, beş renk',150,95,250,rot=2,kal=700,koyu=1);z.cizgi([(160,400),(700,385),(1330,360)],6,.95,tek=2);z.logo(lg,2440,180,410)
A,F_=z.bas();Image.fromarray(A).save('tex/k24.png');Image.fromarray(F_).save('tex/k24f.png');Image.fromarray(A).resize((1164,1300)).save('t5.jpg')
