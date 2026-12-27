import sys; from hik import *
H=1620
def yerles(n):
    if n<=3: return [n]
    if n==4: return [2,2]
    r=2 if n<=10 else 3; q,m=divmod(n,r); return [q+(i<m) for i in range(r)]
def alt(ink,t): return f'<div style="position:absolute;left:0;width:1080px;top:1486px;text-align:center"><span style="display:inline-block;background:{ink};color:#fff;font:600 32px/1 Inter;letter-spacing:-.4px;padding:23px 40px;border-radius:60px">{t}</span></div>'
def pin(n):
    t,sub,son,tm,pal,mo=M[n]; ink=PAL[pal][2]; bg=getattr(tema,tm)(ink,mo,random.Random(n*7+3)); ks=renkler(n); rs=yerles(len(ks)); y0,y1=430,1440; rh=(y1-y0)/len(rs); o1=o2=''; no=1; mx=max(rs)
    for j,c in enumerate(rs):
        W=min(1040/mx,500); 
        for i in range(c):
            f=dosya(n,ks[no-1]); pw,ph,_=bilgi(f); hh=min(rh-108,(W-(20 if mx<5 else 8))*ph/pw); w=hh*pw/ph; y=y0+j*rh+(rh-108-hh)/2+6
            s,l,_=urun(f,540+(i-(c-1)/2)*W,y,w,ks[no-1],ink,num=no); o1+=s; o2+=l.replace('600 25px','600 21px') if mx>4 else l; no+=1
    return sayfa(bg,pal,logo(ink,96)+baslik(t,sub,ink,166,92)+o1+o2+alt(ink,'Numaranı yorumlara yaz'),H)
def pduel(d):
    h=duello(d); import re
    i=h.index('<div style="position:absolute;left:0;width:1080px;top:1628px'); h=h[:i]
    return h.replace('height:1920px;position:relative','height:1620px;position:relative').replace('</style>','</style>',1).replace('stroke-width="7"/></svg>','stroke-width="7"/></svg><div style="position:absolute;left:0;top:-110px;width:1080px;height:1620px">',1)+alt('#17130f','Hangisi? Yorumlara yaz').replace('top:1486px','top:1560px')+'</div>'
def pkutu():
    h=kutu(); i=h.index('<div style="position:absolute;left:0;width:1080px;top:1628px'); return h[:i].replace('height:1920px;position:relative','height:1620px;position:relative')+alt('#2b2208','Tahminini yorumlara yaz')
if __name__=='__main__':
    os.makedirs(B+'pn',exist_ok=True); a,b=map(int,sys.argv[1].split('/')); sec=set(eval(sys.argv[2])) if len(sys.argv)>2 else None
    J=[(f'{B}pn/{n:03d}-{slug(n)}.jpg',(lambda n=n:pin(n)),{n}) for n in sorted(M)]+[(f'{B}pn/duello-{d[0]:03d}-{d[1]:03d}-{sl(d[9])}-{sl(d[10])}.jpg',(lambda d=d:pduel(d)),{d[0],d[1]}) for d in D]+[(f'{B}pn/073-{slug(73)}.jpg',pkutu,{73})]
    J=[j for j in J if sec is None or j[2]&sec]; I=[]
    for o,f,_ in J[a::b]:
        try: I.append((o,f(),H))
        except Exception as e: print('HATA',o,repr(e)[:150])
    ciz(I); print('tamam',len(I))
