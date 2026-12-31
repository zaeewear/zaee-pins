import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
S=[k for k in J if k=='dis-desenli-oversize-triko-kazak' or k.endswith('dis-desenli-oversize-triko-kazak')][0];W,H=3000,3350;z=Kagit(W,H,seed=726)
def koy(i,w_,x,y,b1,b2,sd,k):
    a,m,L,R=hazir(S,i,w_,k,seed=sd);m=np.uint8(nd.binary_fill_holes(m));L,R=bolge(a,m,k,seed=sd);t=np.uint8(255*(np.clip(a/255.,0,1)**.5*.66+.30));h_,ww=m.shape;print(h_,ww,R)
    z.gecis(t,m,L,R,x,y,b1=b1,b2=b2,eg_=.10,seed=sd);z.F[y:y+h_,x:x+ww,:3]=a/255.;return h_
koy(3,1960,520,500,.30,.50,14,3)
koy(0,740,330,2520,.0,.02,9,3);koy(4,740,1230,2520,.0,.02,12,3)
z.yazi('diş desenli kazak',150,95,250,rot=2,kal=700,koyu=1);z.cizgi([(160,400),(700,385),(1560,352)],6,.95,tek=2);z.logo(lg,2440,180,410)
z.yazi('diş deseni\nörgüden',2290,760,112,rot=2);z.cizgi([(2560,1010),(2600,1140),(2470,1290)],5,.8,ok=True)
z.yazi('bisiklet\nyaka',330,640,112,rot=-2);z.cizgi([(660,720),(900,600),(1290,590)],5,.8,ok=True)
for i,(c,t) in enumerate((((112,14,34),'bordo'),((17,16,18),'siyah'),((226,221,211),'krem'))):z.boya(2190,2560+i*205,330,110,c,60+i);z.yazi(t,2590,2555+i*205,110)
z.leke();A,F_=z.bas();Image.fromarray(A).save('tex/k72.png');Image.fromarray(F_).save('tex/k72f.png');Image.fromarray(A).resize((1164,1300)).save('t5a.jpg')
