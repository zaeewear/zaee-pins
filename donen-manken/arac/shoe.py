import numpy as np,json
P=np.load('body.npy')[5];J=json.load(open('body.json'))['J'][5];V=[];F=[]
for s,sg in(('L',1),('R',-1)):
    q=P[(P[:,2]<.07)&(P[:,0]*sg>0)];c=q[:,:2].mean(0);u,_,vt=np.linalg.svd(q[:,:2]-c);ax=vt[0]*(-1 if vt[0][1]>0 else 1);pe=np.array([-ax[1],ax[0]])*1.
    t=(q[:,:2]-c)@ax;lo,hi=t.min()-.022,t.max()+.03;L=hi-lo
    ns=44;nr=28
    def ring(e,zs):  # e: govde genisleme
        pass
    # taban profili: yari genislik (dis/ic)
    xs=np.linspace(0,1,ns);tt=.5-.5*np.cos(np.pi*xs)
    hw=np.interp(tt,[0,.12,.3,.5,.72,.85,1],[.037,.039,.041,.045,.053,.051,.047]);rn=lambda v:np.sqrt(np.clip(1-np.clip(v,0,1)**2.3,0,1));hw=hw*rn((tt-.76)/.24)*rn((.12-tt)/.12)
    H=np.interp(tt,[0,.04,.12,.28,.38,.52,.7,.85,.95,1],[.10,.13,.137,.128,.122,.108,.088,.074,.060,.042])
    from numpy import convolve
    H=np.r_[H[0],np.convolve(np.pad(H,2,'edge'),np.ones(5)/5,'valid')[1:-1],H[-1]]
    b=len(V)
    for i in range(ns):
        # profil: taban duz, yanlar, taban cikintisi, ust
        w=hw[i];z=H[i];pr=[(w*.0,0),(w*.55,0),(w*.93,.001),(w*1.0,.006),(w*1.03,.016),(w*1.03,.027),(w*1.015,.0305),(w*.945,.0312),(w*.945,.036)]
        for a in np.linspace(0,np.pi/2,8)[1:]: pr.append((w*.95*np.cos(a)**.75,.036+(z-.036)*np.sin(a)**.85))
        full=pr+[(-x,y) for x,y in pr[-2:0:-1]]
        for x,y in full:
            pt=c+ax*(lo+tt[i]*L)+pe*x;V.append((pt[0],pt[1],y+(.012*max(0,tt[i]-.8)/.2)))
        n=len(full)
    for i in range(ns-1):
        for k in range(n): F.append([b+i*n+k,b+i*n+(k+1)%n,b+(i+1)*n+(k+1)%n,b+(i+1)*n+k])
np.savez('shoe.npz',V=np.array(V),F=np.array(F));print(len(V))
