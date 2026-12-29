import sys;sys.path.insert(0,'.')
from kagit import *
S='siyah-oversize-deri-mont-1'
W,H=2800,3300;z=Kagit(W,H,seed=41);a,m,L,R=hazir(S,3,2350,3,seed=2);L=np.where(m>0,0,255).astype(np.uint8);R=[(44,45,46)];h,w=m.shape;print(h,w,R);gx,gy=(W-w)//2,640
z.cizgi([(W/2,440),(W/2,gy+h+110)],3,.4);z.gecis(a,m,L,R,gx,gy,b1=.30,b2=.50,eg_=.10,seed=6)
z.yazi('deri mont',130,110,270,rot=2,kal=700,koyu=1);z.cizgi([(140,410),(700,390),(1150,365)],6,.95,tek=2)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();z.logo(lg.crop(b_),2210,180,430)
z.yazi('lastikli etek',150,gy+h+80,130,rot=2,koyu=1);z.cizgi([(640,gy+h+110),(860,gy+h+90),(1010,gy+h-40)],5,.85,ok=True)
A,F_=z.bas();Image.fromarray(A).save('tex/k9.png');Image.fromarray(F_).save('tex/k9f.png');Image.fromarray(A).resize((1060,1250)).save('t5.jpg')
