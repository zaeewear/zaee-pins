import sys,json
from sayfa3 import *
g=lambda p:[k for k in J if k.startswith(p)][0]
def ck(s,i,u,v,r):q=al(s,i)[...,:3];h,w=q.shape[:2];x,y,k=int(u*w),int(v*h),int(r*w);print(i,q.shape);return q[y-k:y+k,x-k:x+k]
k=sys.argv[1];j=json.load(open(f'f9{k}.json'));z=Sayfa(np.load(f'f9{k}.npy'),.90,330);P=lambda x,y:z.n_(x,y)
if k=='q':
    S=g('nakisli-zip-h');T=g('flash-premium')
    z.daire(ck(S,2,.50,.455,.155),1885,1130,200);a=P(1060,840);z.cz((1690,1120),a);z.yz('göğüste\nyıldız nakışı',1885,1410,86)
    a=P(670,560);z.cz((450,a[1]),a);z.yz('geniş\nkapüşon',270,a[1]-30,86)
    a=P(470,1390);z.cz((380,a[1]-40),a);z.yz('ribana\nmanşet',240,a[1]-100,86)
    st=P(1160,1760);X,Y=1890,st[1]+290;z.cz((X-195,Y-50),st);z.daire(ck(T,4,.738,.34,.07),X,Y,200);z.yz('flash nakışı',X,Y+275)
    a=P(425,2712);z.cz((350,a[1]-50),a);z.yz('ayarlanabilir\npaça ipi',225,a[1]-150,80)
else:
    S=g('oversize-dik-yaka-s');T=g('dragon-nakisli-ayarlanabilir-paca-premium')
    z.daire(ck(S,0,.60,.66,.14),1885,1130,200);a=P(1180,1010);z.cz((1690,1120),a);z.yz('yatay dikişli\nşişme dolgu',1885,1410,86)
    a=P(745,545);z.cz((450,a[1]),a);z.yz('dik yaka',270,a[1]-30,86)
    a=P(840,1180);z.cz((400,a[1]-40),a);z.yz('boydan\nfermuar',230,a[1]-100,86)
    st=P(1135,1755);X,Y=1890,st[1]+290;z.cz((X-195,Y-50),st);z.daire(ck(T,6,.738,.34,.07),X,Y,200);z.yz('dragon nakışı',X,Y+275)
    a=P(405,2712);z.cz((350,a[1]-50),a);z.yz('ayarlanabilir\npaça ipi',225,a[1]-150,80)
z.bitir(f'f9{k}_s.jpg')
