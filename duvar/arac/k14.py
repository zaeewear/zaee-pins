import sys;sys.path.insert(0,'.')
from kagit import *
S='nmt-cltive-nakisli-oversize-zip-hoodie'
W,H=2700,3250;z=Kagit(W,H,seed=88);a,m,L,R=hazir(S,3,2350,3,seed=2);h,w=m.shape;print(h,w,R,m.mean());gx,gy=(W-w)//2,520
z.gecis(a,m,L,R,gx,gy,b1=.27,b2=.46,eg_=.10,seed=9)
z.yazi('NMT zip',140,100,260,rot=2,kal=700,koyu=1);z.cizgi([(150,390),(480,376),(860,352)],6,.95,tek=2)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();z.logo(lg.crop(b_),2110,170,420)
z.yazi('metal fermuar',330,gy+h+60,140,rot=2,koyu=1);z.cizgi([(980,gy+h+90),(1220,gy+h+60),(1345,gy+h-60)],5,.85,ok=True)
A,F_=z.bas();Image.fromarray(A).save('tex/k14.png');Image.fromarray(F_).save('tex/k14f.png');Image.fromarray(A).resize((900,1083)).save('t5.jpg')
