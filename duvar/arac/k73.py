import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
S='zstudio-premium-beanie';W,H=3000,3350;z=Kagit(W,H,seed=731)
def koy(i,w_,x,y,b1,b2,sd,k):
    a,m,L,R=hazir(S,i,w_,k,seed=sd);m=np.uint8(nd.binary_fill_holes(m));L,R=bolge(a,m,k,seed=sd);t=np.uint8(255*(np.clip(a/255.,0,1)**.5*.66+.30));h_,ww=m.shape
    z.gecis(t,m,L,R,x,y,b1=b1,b2=b2,eg_=.10,seed=sd);z.F[y:y+h_,x:x+ww,:3]=a/255.;return h_
koy(0,1900,560,560,.30,.50,14,3)
koy(2,620,160,2560,.0,.02,9,3);koy(3,620,860,2560,.0,.02,12,3);koy(4,620,1560,2560,.0,.02,15,3)
z.yazi('zaee studio bere',150,95,250,rot=2,kal=700,koyu=1);z.cizgi([(160,400),(700,385),(1500,352)],6,.95,tek=2);z.logo(lg,2440,180,410)
z.yazi('yazı\nörgünün\niçinde',2540,1130,112,rot=2);z.cizgi([(2590,1500),(2520,1600),(2330,1610)],5,.8,ok=True)
z.yazi('tek dikiş,\ntepede',2060,500,112,rot=-2);z.cizgi([(2040,600),(1800,570),(1560,640)],5,.8,ok=True)
z.yazi('kısa kesim',150,1560,112,rot=-3);z.cizgi([(330,1700),(380,1850),(560,1900)],5,.8,ok=True)
z.yazi('bu da taşlı',2270,2700,120,rot=-4);z.cizgi([(2420,2850),(2380,2960),(2220,2960)],5,.8,ok=True)
z.leke();A,F_=z.bas();Image.fromarray(A).save('tex/k73.png');Image.fromarray(F_).save('tex/k73f.png');Image.fromarray(A).resize((1164,1300)).save('p1.jpg')
