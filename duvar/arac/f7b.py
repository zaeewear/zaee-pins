from figur import *
s1='zaee-edition-nakisli-premium-oversize-cropped-zipper';s2='444-nakisli-ayarlanabilir-paca-baggy-esofman-alti'
def yap(on,sd):
    z=Figur(sd);cx=FW//2;k1=1.17;k2=1.13;a,m=kesim(s1,0 if on else 2,k1);b,n=kesim(s2,0 if on else 3,k2)
    ys,xs=np.where(m);print(on,xs.min()/k1/2.2,xs.max()/k1/2.2,ys.min()/k1/2.2,ys.max()/k1/2.2);mx=(xs.min()+xs.max())//2;ox=cx-mx;oy=430-ys.min()
    ys2,xs2=np.where(n);px=cx-(xs2.min()+xs2.max())//2;C=lambda u,v:(ox+u*2.2*k1,oy+v*2.2*k1);py=int(C(0,512)[1])-ys2.min();G=lambda u,v:(px+u*2.2*k2,py+v*2.2*k2);alt=py+ys2.max()
    q=[xs2[ys2>ys2.max()-60]];L=q[0];mid=(xs2.min()+xs2.max())//2;xl=px+L[L<mid].mean();xr=px+L[L>mid].mean()
    z.ayak(xl-6,0,int(alt)+30,not on);z.ayak(xr+6,1,int(alt)+30,not on);z.bas(kursun_(b,n,sd+31,.44),n,px,py);z.golge(m,ox,oy,20,14,.5)
    e=(108,492,634) if on else (89,473,612);z.el(*C(e[0],e[2]),0,-14,.85);z.el(*C(e[1],e[2]),1,-14,.85)
    if not on:
        z.bas_(cx,C(0,195)[1]-112)
    z.bas(kursun_(a,m,sd+11,.40),m,ox,oy)
    if on:
        T=lambda u,v:C(150+u*.5,(v-520)*.5+120)
        z.boyun([T(*p) for p in((243,690),(357,690),(362,790),(385,812),(345,862),(303,915),(258,862),(218,812),(238,790))]);z.bas_(cx,T(0,700)[1]-92)
    np.save(f'f7b_{int(on)}.npy',z.F);json.dump(dict(k1=k1,k2=k2,ox=int(ox),oy=int(oy),px=int(px),py=int(py),alt=int(alt)),open(f'f7b_{int(on)}.json','w'));return np.uint8(z.F.clip(0,1)*255)
yap(sys.argv[1]=="1",int(sys.argv[2]))
