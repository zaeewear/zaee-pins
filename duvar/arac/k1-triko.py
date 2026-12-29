import sys;sys.path.insert(0,'.')
from kagit import *
S='starline-oversize-triko-kazak';W,H=3400,4200
z=Kagit(W,H,seed=3);a,m,L,R=hazir(S,0,2820,3);print(a.shape,R)
gx,gy=290,560;gh=a.shape[0]
# yardımcı çizgiler ürünün altında kalır
for P in([(W/2,330),(W/2,gy+gh+120)],[(150,gy+gh*.255),(W-150,gy+gh*.235)],[(200,gy+gh*.905),(W-200,gy+gh*.915)]):z.cizgi(P,3,.30,tek=2)
z.gecis(a,m,L,R,gx,gy,seed=4)
z.yazi('yıldızlı triko',170,120,250,rot=2.2,kal=700);z.cizgi([(180,385),(700,360),(1180,352)],5,.7,tek=2)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b=lg.point(lambda v:255*(v<128)).getbbox();z.logo(lg.crop(b),2680,190,520)
z.yazi('kış 26/27',2700,320,120,rot=1)
z.yazi('fitilli yaka',300,520,130,rot=4);z.cizgi([(760,600),(1050,560),(1390,690)],4,.8,ok=True)
z.yazi('düşük omuz',2700,600,130,rot=-3);z.cizgi([(2900,760),(2900,960),(2480,985)],4,.8,ok=True)
z.yazi('büzgülü kol ucu',90,gy+gh+20,125,rot=2);z.cizgi([(520,gy+gh+20),(480,gy+gh-30),(420,gy+gh-90)],4,.8,ok=True)
yy=3130
for j,(i,ad) in enumerate(((2,'kahve'),(3,'pembe'),(4,'sarı'))):
    a2,m2,L2,R2=hazir(S,i,1800,3,seed=j);x=170+j*1080;K2=kalem(a2,m2,L2,9+j);C2=keceli(m2,L2,R2,20+j,en=64);n=(900,m2.shape[0]//2);K2=cv2.resize(K2,n,interpolation=cv2.INTER_AREA);z.koy(np.clip(K2*1.3,0,1),cv2.resize(C2,n,interpolation=cv2.INTER_AREA),x,yy);z.yazi(ad,x+340,yy+n[1]+10,120,rot=(2,-1,1)[j])
z.yazi('diğer renkler',2560,2960,120,rot=-2)
for j,c in enumerate(R):z.boya(1500+j*330,2870,230,150,c,seed=j+5)
z.leke();A,F_=z.bas();Image.fromarray(A).save('tex/k1.png');Image.fromarray(F_).save('tex/k1f.png');Image.fromarray(A).resize((1360,1680),3).save('t5.jpg')
