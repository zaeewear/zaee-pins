# 04 ZAEECLUB: şönil kolej harfleri + saten el yazısı, yün keçe. kullanım: GEN=3000 YUK=4500 club.py cikti.jpg
from lib import *
K=N/2000
def harf(c):                                                       # sıfırdan çizilmiş kolej harfleri, 10x14 ızgara
    V={'Z':[[(.9,0),(10,0),(10,3.7),(4.9,10.5),(10,10.5),(10,14),(0,14),(0,10.3),(5.1,3.5),(0,3.5),(0,.9)]],
       'A':[[(3,0),(7.4,0),(8,.7),(10.9,14),(7.2,14),(6.7,11.3),(4.2,11.3),(3.7,14),(0,14),(2.6,.6)],[(5.45,4.0),(6.2,8.3),(4.7,8.3)]],
       'E':[[(0,0),(8.7,0),(9.5,.8),(9.5,3.5),(3.7,3.5),(3.7,5.4),(8.3,5.4),(8.3,8.5),(3.7,8.5),(3.7,10.5),(9.5,10.5),(9.5,13.2),(8.7,14),(0,14)]]}[c]
    w=int(max(p[0] for p in V[0])*50);m=np.zeros((700,w),'u1');cv2.fillPoly(m,[np.round(np.array(v)*50*16).astype(np.int32) for v in V],255,shift=4,lineType=cv2.LINE_AA);return m
def main(out):
    fold=noise(1500*K,21,2);fl,_=light(gf(fold,60*K)*70*K,-40,50)                       # kumaşın hafif dalgası
    fib=noise(3.2*K,3,2)*.05+noise(9*K,4,2)*.04+noise(28*K,5,2)*.03
    im=np.clip(bg('#0F3A2D')*((1+fib)*(.52+.62*fl))[...,None],0,1)
    r=rng(8);hair=np.zeros((M,N),'u1')                                                    # yün tüyleri
    for _ in range(9000):
        p=r.uniform((0,0),(N,M));a=r.uniform(0,6.28);l=r.uniform(10,34)*K;b=a+r.normal(0,.7)
        q=bez([p,p+l*np.array([np.cos(a),np.sin(a)]),p+l*np.array([np.cos(a)+np.cos(b),np.sin(a)+np.sin(b)])],10);cv2.polylines(hair,[np.round(q*16).astype(np.int32)],False,int(r.uniform(40,150)),1,cv2.LINE_AA,4)
    im=mix(im,'#5E9A80',hair/255.*.30)
    g=np.concatenate([np.pad(harf(c),((0,0),(0,0 if i==3 else 62))) for i,c in enumerate('ZAEE')],1)
    top=lambda u:(800+250*(2*u-1)**2)*K;bot=lambda u:(1830+190*(2*u-1)**2)*K
    d=sdf(envelope(g,top,bot,165*K,1835*K));E=46*K
    s=T('Club','kaushan-script',430*K,1690*K,1560*K,2360*K,None,rot=7);sw=np.zeros((M,N),'u1')
    blade(sw,[(330*K,2470*K),(820*K,2250*K),(1260*K,2420*K),(1760*K,2150*K)],62*K,.5);s=np.maximum(s,sw/255.);ds=sdf(s)+5*K
    # keçe taban, kesik kenar kalınlığı
    f=aa(d+E,2);im*=(1-.62*shadow(f,int(16*K),int(24*K),20*K)-.25*shadow(f,int(4*K),int(6*K),4*K))[...,None]
    b=np.clip((d+E)/(9*K),0,1);l,_=light(np.sqrt(b)*7*K,k=1);felt=hx('#F3E4C4')*((1+.045*noise(4*K,6,2)+.03*noise(16*K,7,2))*(.42+.80*l))[...,None];im=mix(im,np.clip(felt,0,1),f)
    # dikiş: konturu izleyen gerçek dikişler
    cn,_=cv2.findContours((d>-29*K).astype('u1'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);st=np.zeros((M,N),'u1')
    for c in cn:
        c=c[:,0,:].astype(float)
        if len(c)<120*K:continue
        c=np.c_[gf(c[:,0],3*K,mode='wrap'),gf(c[:,1],3*K,mode='wrap')];L=int(27*K);G=int(10*K);n=len(c);k=max(1,round(n/(L+G)));P=n/k
        for i in range(k):
            a=int(i*P);cv2.polylines(st,[np.round(c[a:int(a+P*.72)]*16).astype(np.int32)],False,255,max(2,int(6*K)),cv2.LINE_AA,4)
    sm=st/255.;im*=(1-.45*shadow(sm,int(2*K),int(3*K),2.5*K)*f)[...,None];sl,_=light(gf(sm,2.2*K)*8*K,k=1);im=mix(im,np.clip(hx('#E0607E')*(.45+.8*sl)[...,None],0,1),sm*f)
    # şönil: yumuşak ilmek tümsekleri + on binlerce kıvrık lif
    puff=np.sqrt(np.clip(1-(1-np.clip(d/(46*K),0,1))**2,0,1));q=r.uniform((0,0),(N,M),(int(30000*N*M/6e6/K/K),2))
    t=cKDTree(q);ys,xs=np.where(d>-14*K);D,I=t.query(np.c_[xs,ys]+np.c_[noise(26*K,31,2)[ys,xs],noise(26*K,32,2)[ys,xs]]*3*K);H=np.zeros((M,N),'f4');Tn=np.ones((M,N),'f4')
    H[ys,xs]=np.exp(-(D/(8.5*K))**2);Tn[ys,xs]=r.normal(1,.06,len(q))[I]
    lo=np.full((M,N),128,'u1');zone=(d>-9*K);c0=r.uniform((0,0),(N,M),(int(330000*N*M/6e6/K/K),2));ok=zone[c0[:,1].astype(int),c0[:,0].astype(int)];c0=c0[ok]
    A=r.uniform(0,6.283,len(c0));Lh=r.uniform(7,17,len(c0))*K;B=A+r.normal(0,1.5,len(c0));tone=np.clip(r.normal(128,58,len(c0)),10,250)
    tt=np.linspace(0,1,6)[None,:,None];u1=np.c_[np.cos(A),np.sin(A)]*Lh[:,None];u2=u1*.6+np.c_[np.cos(B),np.sin(B)]*Lh[:,None]*.7
    pts=np.round((c0[:,None]+2*tt*(1-tt)*u1[:,None]+tt**2*u2[:,None])*16).astype(np.int32)
    for p,v in zip(pts,tone):cv2.polylines(lo,[p],False,int(v),max(1,int(1.5*K)),cv2.LINE_AA,4)
    fb=gf(lo.astype('f4')/255-.5,.45*K);hh=gf(H,1.6*K)*9*K+gf(fb,1.2*K)*2.2*K+puff*34*K;l,_=light(hh,-42,46,1)
    ao=.50+.50*np.clip(gf(H,1.5*K)*1.7,0,1);col=hx('#F793B4')*(Tn*(.46+.72*l)*ao*(1+.80*fb))[...,None]+hx('#FFE3EC')*(np.clip(fb-.15,0,1)*np.clip(l-.45,0,1)*.75)[...,None]
    pm=aa(d+fb*16*K+noise(12*K,8,2)*2*K,2.5);im*=(1-.45*shadow(pm,int(5*K),int(9*K),8*K)*f*(1-pm))[...,None];im=mix(im,np.clip(col,0,1),pm)
    # el yazısı: kabartma saten nakış, koyu taban
    ps=aa(ds+24*K,2);im*=(1-.60*shadow(ps,int(13*K),int(20*K),14*K))[...,None]
    fl2,_=light(np.sqrt(np.clip((ds+24*K)/(8*K),0,1))*6*K);im=mix(im,np.clip(hx('#0C2C23')*((1+.06*noise(4*K,16,2))*(.4+.9*fl2))[...,None],0,1),ps)
    c,a=satin(aa(ds),'#FFF1D2',28,6.4*K,3,22*K);im*=(1-.5*shadow(a,int(3*K),int(5*K),4*K)*ps)[...,None];im=mix(im,c,a)
    vg=np.hypot((X-N/2)/N,(Y-M*.47)/M);im*=(1.06-.42*vg**2)[...,None]
    im=cv2.resize(np.clip(im,0,1).astype('f4'),(2000,3000),interpolation=cv2.INTER_AREA);im+=rng(9).normal(0,.007,(3000,2000,1));Image.fromarray((np.clip(im,0,1)*255).astype('u1')).save(out,quality=94)
main(sys.argv[1])
