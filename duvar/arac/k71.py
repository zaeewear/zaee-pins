import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
S=[k for k in J if k.startswith('high-flyer')][0];W,H=3000,3350;z=Kagit(W,H,seed=711)
def koy(i,w_,x,y,b1,b2,sd,k):
    a,m,L,R=hazir(S,i,w_,k,seed=sd);m=np.uint8(nd.binary_fill_holes(m));L,R=bolge(a,m,k,seed=sd);t=np.uint8(255*(np.clip(a/255.,0,1)**.5*.66+.30));h_,ww=m.shape;print(h_,ww,R)
    z.gecis(t,m,L,R,x,y,b1=b1,b2=b2,eg_=.10,seed=sd);z.F[y:y+h_,x:x+ww,:3]=a/255.;return h_
koy(5,2350,300,500,.19,.335,4,3)
koy(0,760,330,2500,.0,.02,9,3);koy(5,760,1230,2500,.0,.02,12,3)
z.yazi('high flyer polo',150,95,250,rot=2,kal=700,koyu=1);z.cizgi([(160,400),(700,385),(1420,356)],6,.95,tek=2);z.logo(lg,2440,180,410)
z.yazi('alev desenli\nkollar',2290,760,112,rot=2);z.cizgi([(2560,1010),(2600,1140),(2440,1270)],5,.8,ok=True)
z.yazi('polo yaka,\nüç düğme',330,640,112,rot=-2);z.cizgi([(820,740),(1000,700),(1200,740)],5,.8,ok=True)
for i,(c,t) in enumerate((((236,151,175),'pembe'),((52,51,54),'füme'),((17,16,18),'siyah'))):z.boya(2190,2560+i*205,330,110,c,60+i);z.yazi(t,2590,2555+i*205,110)
z.leke();A,F_=z.bas();Image.fromarray(A).save('tex/k71.png');Image.fromarray(F_).save('tex/k71f.png');Image.fromarray(A).resize((1164,1300)).save('t5.jpg')
