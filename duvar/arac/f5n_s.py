import sys,json
from sayfa3 import *
g=lambda p:[k for k in J if k.startswith(p)][0]
def ck(s,i,x,y,k):q=al(s,i)[...,:3];return q[y-k:y+k,x-k:x+k]
if sys.argv[1]=='a':
    S=g('stl-over');P=g('flash-premium');j=json.load(open('f3a.json'));z=Sayfa(np.load('f3a.npy'),.93,400);z.es=(json.load(open('eski/f3a.json')),j)
    a=z.n(1010,500);z.cz((1660,a[1]-30),(a[0],a[1]));z.yz('ribana yaka',1880,a[1]-30,88)
    z.daire(ck(S,0,655,655,95),1885,1130,200);z.yz('krem yazı\nörgünün içinde',1885,1410,86)
    a=z.n(320,1560);z.cz((430,a[1]-170),(a[0],a[1]));z.yz('yazı sol kola\ntaşıyor' if 0 else 'yazı kola\ntaşıyor',260,a[1]-260,88)
    st=z.n(j['px']+975*j['k2'],j['py']+624*j['k2']);X,Y=1890,st[1]+110;z.cz((X-200,Y-20),(st[0]+60,st[1]));z.daire(ck(P,4,975,624,66),X,Y,200);z.yz('Flash nakışı',X,Y+275)
    a=z.n(445,2960);z.cz((400,a[1]-60),(a[0]-10,a[1]));z.yz('ayarlanabilir\npaça ipi',225,a[1]-95);z.bitir('f3a_s.jpg')
else:
    S=g('desenli-oversize-premium-triko');P=g('777-premium');j=json.load(open('f3b.json'));z=Sayfa(np.load('f3b.npy'),.93,330);z.es=(json.load(open('eski/f3b.json')),j)
    z.daire(ck(S,5,680,830,115),1885,1120,200);z.yz('desende gri,\nörgü gölgeli',1885,1400,86)
    a=z.n(330,1180);z.cz((455,a[1]-150),(a[0],a[1]));z.yz('sivri uçlu\ndesen',270,a[1]-245,86)
    a=z.n(330,1800);z.cz((400,a[1]+120),(a[0],a[1]));z.yz('uzun manşet',260,a[1]+190,86)
    st=z.n(j['px']+923*j['k2'],j['py']+592*j['k2']);X,Y=1890,st[1]+150;z.cz((X-200,Y-20),(st[0]+60,st[1]));z.daire(ck(P,0,923,592,66),X,Y,200);z.yz('777 nakışı',X,Y+275)
    a=z.n(430,3120);z.cz((400,a[1]-60),(a[0]-10,a[1]));z.yz('ayarlanabilir\npaça ipi',225,a[1]-95);z.bitir('f3b_s.jpg')
