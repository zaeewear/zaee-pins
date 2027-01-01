import sys,json
from sayfa3 import *
g=lambda p:[k for k in J if k.startswith(p)][0]
def ck(s,i,u,v,r):q=al(s,i)[...,:3];h,w=q.shape[:2];x,y,k=int(u*w),int(v*h),int(r*w);print(i,q.shape);return q[y-k:y+k,x-k:x+k]
k=sys.argv[1];j=json.load(open(f'f9{k}.json'));z=Sayfa(np.load(f'f9{k}.npy'),.90,330);P=lambda x,y:z.n_(x,y)
if k=='m':
    S=g('grafik-desenli-oversize-triko');T=g('777-premium')
    z.daire(ck(S,0,.41,.46,.11),1885,1130,200);a=P(1150,900);z.cz((1690,1120),a);z.yz('desen örgünün\niçinde',1885,1410,86)
    a=P(790,530);z.cz((470,a[1]),a);z.yz('dik ribana\nyaka',290,a[1]-30,86)
    a=P(500,1120);z.cz((370,a[1]-60),a);z.yz('mor ve siyah\nkalın şerit',240,a[1]-160,80)
    st=P(1130,1724);X,Y=1890,st[1]+290;z.cz((X-195,Y-50),st);z.daire(ck(T,4,.71,.32,.07),X,Y,200);z.yz('777 nakışı',X,Y+275)
    a=P(425,2728);z.cz((350,a[1]-50),a);z.yz('ayarlanabilir\npaça ipi',225,a[1]-150,80)
else:
    S=g('ince-kumas-zaee');T=g('kislik-nmt-tasli')
    z.daire(ck(S,0,.68,.42,.085),1885,1130,200);a=P(1090,762);z.cz((1690,1120),a);z.yz('göğüste\nZAEE nakışı',1885,1410,86)
    a=P(660,560);z.cz((450,a[1]),a);z.yz('iki kat\nkapüşon',270,a[1]-30,86)
    a=P(470,1400);z.cz((380,a[1]-40),a);z.yz('ribana\nmanşet',240,a[1]-100,86)
    st=P(1120,2050);X,Y=1890,st[1]+60;z.cz((X-198,Y-10),st);z.daire(ck(T,3,.66,.52,.10),X,Y,200);z.yz('taşlı yazı,\nbacak boyu',X,Y+275,86)
    a=P(499,2735);z.cz((380,a[1]-50),a);z.yz('ayarlanabilir\npaça ipi',235,a[1]-150,80)
z.bitir(f'f9{k}_s.jpg')
