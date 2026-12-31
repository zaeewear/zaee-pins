from figur import *
z=Figur(3);cx=FW//2
s1='vintage-grafik-desenli-oversize-triko-kazak';s2='blade-star-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti'
k1=.577;k2=1.03;a,m=kesim(s1,5,k1);b,n=kesim(s2,4,k2)
ox=cx-int(638/345*2474*k1-465/345*2474*k1) ;oy=560-int(890*k1)
px=cx-int((1508-1200)/600*1320*k2);py=1418-int(96/600*1320*k2)
G=lambda u,v:(px+(u-1200)/600*1320*k2,py+v/600*1320*k2)
z.ayak(G(1395,0)[0]-14,0,int(G(0,744)[1])+30);z.ayak(G(1620,0)[0]+14,1,int(G(0,744)[1])+30)
z.bas(renkli(b,n,31,True),n,px,py);z.golge(m,ox,oy)
T=lambda u,v:(ox+(742+u*1.649)*k1,oy+(841+v*1.649)*k1)
C=lambda u,v:(ox+(u-465)/345*2474*k1,oy+v/345*2474*k1)
z.el(*C(504,350),0,-24);z.el(*C(773,350),1,-24)
z.bas(renkli(a,m,11),m,ox,oy)
z.boyun([T(*p) for p in((228,-110),(382,-110),(388,50),(402,86),(355,103),(305,108),(250,102),(203,86),(222,50))]);z.bas_(cx-4,T(0,-50)[1]-118)
np.save('f2b_F.npy',z.F);Image.fromarray(np.uint8(z.F.clip(0,1)*255)).resize((850,1650),3).save('p1.jpg')
print(ox,oy,px,py)
