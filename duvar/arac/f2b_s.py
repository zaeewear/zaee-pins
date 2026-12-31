from sayfa2 import *
z=Sayfa(np.load('f2b_F.npy'),.93,330);S='vintage-grafik-desenli-oversize-triko-kazak';P='blade-star-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti'
a=z.n(1010,600);z.cz((1690,a[1]),(a[0],a[1]));z.yz('ribana\nbisiklet yaka',1890,a[1]-42)
a=z.n(470,860);z.cz((480,a[1]),(a[0],a[1]));z.yz('düşük omuz',270,a[1])
a=z.n(260,1430);z.cz((330,a[1]+170),(a[0],a[1]+20));z.yz('dar, kalın\nmanşet',250,a[1]+235)
q=al(P,4)[...,:3];h,w=q.shape[:2];cx_,cy_=int((1627-1200)/600*1320),int(275/600*1320);R=205;st=z.n(153+cx_*1.03,1201+cy_*1.03);X,Y=1890,st[1]+30;z.cz((X-R,st[1]),(st[0]+50,st[1]));k=62;z.daire(q[cy_-k:cy_+k,cx_-k:cx_+k],X,Y,R);z.yz('Blade Star\nnakışlı eşofman',X-10,Y+R+75)
z.daire(al(S,5)[1560:2160,1440-60:1440+540,:3],290,625,195);z.yz('desen örgünün içinde',320,890,84)
a=z.n(400,2790);z.cz((420,a[1]),(a[0]+10,a[1]));z.yz('ayarlanabilir\npaça ipi',235,a[1]-42)
z.bitir('f2b.jpg')
