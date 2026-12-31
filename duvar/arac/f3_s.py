import sys,json
from sayfa2 import *
def ck(s,i,x,y,k):q=al(s,i)[...,:3];return q[y-k:y+k,x-k:x+k]
if sys.argv[1]=='g':
    S='graffiti-desenli-oversize-triko-kazak';P='ghost-nakisli-ayarlanabilir-paca-baggy-esofman-alti';j=json.load(open('f3g.json'));z=Sayfa(np.load('f3g.npy'),.93,340)
    a=z.n(985,545);z.cz((1690,a[1]),(a[0],a[1]));z.yz('kalın yaka',1880,a[1])
    z.daire(ck(S,0,1039,1170,250),1885,1120,200);z.yz('graffiti deseni\nörgüden akıyor',1885,1400,86)
    a=z.n(300,1180);z.cz((455,a[1]-150),(a[0],a[1]));z.yz('kollarda da\naynı desen',270,a[1]-215,86)
    st=z.n(j['px']+925*j['k2'],j['py']+543*j['k2']);X,Y=1890,st[1]+110;z.cz((X-200,Y-20),(st[0]+60,st[1]));z.daire(ck(P,4,925,543,66),X,Y,200);z.yz('Ghost nakışı',X,Y+275)
    a=z.n(445,2960);z.cz((400,a[1]-60),(a[0]-10,a[1]));z.yz('ayarlanabilir\npaça ipi',225,a[1]-95);z.bitir('f3g_s.jpg')
else:
    S='yildiz-desenli-oversize-triko-kazak';P='tribal-star-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti';j=json.load(open('f3y.json'));z=Sayfa(np.load('f3y.npy'),.93,400)
    a=z.n(720,545);z.cz((430,a[1]),(a[0],a[1]));z.yz('ribana yaka',250,a[1])
    z.daire(ck(S,5,517,826,118),280,1180,200);z.yz('araya küçük\nyıldızlar',280,1460,88)
    a=z.n(1385,1010);z.cz((1790,a[1]-120),(a[0],a[1]));z.yz('desen koldan\nkola devam',1890,a[1]-250,86)
    st=z.n(j['px']+925*j['k2'],j['py']+609*j['k2']);X,Y=1890,st[1]+60;z.cz((X-200,Y-10),(st[0]+60,st[1]));z.daire(ck(P,0,925,609,66),X,Y,200);z.yz('Tribal Star\nnakışı',X,Y+275)
    a=z.n(440,2820);z.cz((400,a[1]-60),(a[0]-10,a[1]));z.yz('ayarlanabilir\npaça ipi',225,a[1]-95);z.bitir('f3y_s.jpg')
