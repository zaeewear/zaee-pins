import sys,json
from sayfa3 import *
g=lambda p:[k for k in J if k.startswith(p)][0]
def ck(s,i,x,y,k):q=al(s,i)[...,:3];return q[y-k:y+k,x-k:x+k]
if sys.argv[1]=='c':
    S=g('studio-stripe');P=g('creation-premium');j=json.load(open('f8c.json'));z=Sayfa(np.load('f8c.npy'),.93,400);z.es=(json.load(open('eski/f8c.json')),j)
    a=z.n(960,560);z.cz((1640,a[1]-60),(a[0],a[1]));z.yz('dik triko yaka',1850,a[1]-60,88)
    q=al(S,2).shape;z.daire(al(S,2)[int(.30*q[0]):int(.30*q[0])+int(.34*q[1]),int(.33*q[1]):int(.67*q[1]),:3],1885,1180,200);z.yz('yazı örgünün\niçinde',1885,1460,86)
    a=z.n(330,1180);z.cz((430,a[1]-170),(a[0],a[1]));z.yz('şerit kolda\nsürüyor',250,a[1]-250,86)
    st=z.n(j['px']+975*j['k2'],j['py']+614*j['k2']);X,Y=1890,st[1]+110;z.cz((X-200,Y-20),(st[0]+90,st[1]));q=al(P,0).shape;z.daire(ck(P,0,940,614,78),X,Y,200);z.yz('Creation nakışı',X,Y+275)
    a=z.n(430,3040);z.cz((400,a[1]-60),(a[0]-10,a[1]));z.yz('ayarlanabilir\npaça ipi',225,a[1]-95);z.bitir('f8c_s.jpg')
else:
    b=al(g('ghost-nakisli'),6)[...,:3];yy,xx=np.where(b[1500:].min(2)<200);PC=(float(xx.min()),1500+float(np.median(yy[xx<xx.min()+12])))
    S=g('star-kislik-oversize');P=g('ghost-nakisli');j=json.load(open('f8z.json'));z=Sayfa(np.load('f8z.npy'),.90,330);z.es=(json.load(open('eski/f8z.json')),j)
    q=al(S,2).shape;z.daire(ck(S,2,int(.63*q[1]),int(.425*q[0]),int(.07*q[1])),1885,1130,200);a=z.n(1130,1010);z.cz((1690,1120),(a[0],a[1]));z.yz('göğüste\nyıldız nakışı',1885,1410,86)
    a=z.n(846,1700);z.cz((420,a[1]-20),(a[0]-6,a[1]));z.yz('ribana\nmanşet',260,a[1]-70,86)
    a=z.n(620,620);z.cz((430,a[1]),(a[0],a[1]));z.yz('kışlık\nkapüşon',260,a[1]-30,86)
    st=z.n(j['px']+985*j['k2'],j['py']+560*j['k2']);X,Y=1890,st[1]+290;z.cz((X-195,Y-50),st);q=al(P,6).shape;z.daire(ck(P,6,929,560,92),X,Y,200);z.yz('Ghost nakışı',X,Y+275)
    a=z.n(j['px']+PC[0]*j['k2'],j['py']+PC[1]*j['k2']);z.cz((410,a[1]-50),(a[0]-8,a[1]));z.yz('ayarlanabilir\npaça ipi',225,a[1]-95);z.bitir('f8z_s.jpg')
