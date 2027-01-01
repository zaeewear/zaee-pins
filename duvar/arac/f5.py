from figur import *
G_=dict(s='graffiti-desenli-oversize-triko-kazak',i=0,o=(694,614),k=.693,P=((365,-230),(635,-230),(645,100),(690,155),(620,212),(500,238),(380,208),(305,150),(355,100)),p='ghost-nakisli-ayarlanabilir-paca-baggy-esofman-alti',pi=4,siy=False)
Y_=dict(s='yildiz-desenli-oversize-triko-kazak',i=5,o=(406,339),k=.509,P=((370,-210),(625,-210),(632,110),(672,150),(600,228),(500,266),(400,232),(325,150),(365,110)),p='tribal-star-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti',pi=0,siy=False,e=75)
K_=dict(s='on-siparis-kirmizi-nakis-detayli-kamuflaj-uzun-kollu-oversize-tisort',i=3,o=(708,723),k=1.061,P=((365,-210),(625,-210),(632,90),(670,160),(610,232),(500,268),(390,232),(325,160),(362,90)),p='flame-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti',pi=0,siy=True)
D_=dict(s='desenli-oversize-triko-kazak',i=0,o=(755,835),k=.974,P=((375,-210),(615,-210),(625,90),(640,180),(590,258),(500,280),(405,258),(350,180),(370,90)),p='eye-of-horus-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti',pi=0,siy=False,e=20)
A_=dict(s='stl-oversize-triko-kazak',i=100,o=(293,311),k=.48,P=((365,-215),(635,-215),(645,110),(690,165),(620,235),(500,262),(380,235),(305,165),(355,110)),p='flash-premium-baggy-ayarlanabilir-paca-esofman-alti',pi=4,siy=False)
B_=dict(s='desenli-oversize-premium-triko',i=105,o=(293,311),k=.48,P=((365,-215),(635,-215),(645,110),(690,165),(620,235),(500,262),(380,235),(305,165),(355,110)),p='777-premium-baggy-ayarlanabilir-paca-esofman-alti',pi=0,siy=True)
HT,HP=dict(k=(940,1420),z=(1060,1420),c=(960,1420)).get(sys.argv[1],(950,1420))
def olc(m,h):
    ys,xs=np.where(m);o=(xs>xs.mean()-60)&(xs<xs.mean()+60);return h/(ys[o].max()-ys.min())
def ucl(m):
    ys,xs=np.where(m);x0,x1=xs.min(),xs.max();w=x1-x0;R=[]
    for a,b in((x0,x0+int(w*.20)),(x1-int(w*.20),x1)):
        q=m[:,a:b+1];y=np.where(q.any(1))[0].max();r=np.where(q[y-14:y].any(0))[0];R.append((a+(r.min()+r.max())/2,y))
    return R
def yap(D,ad,sd):
    a,m=kesim(D['s'],D['i'],1.,D.get('e',14));ys,xs=np.where(m);k1=olc(m,HT);a,m=kesim(D['s'],D['i'],k1,D.get('e',14))
    if D is D_:
        m=m.copy();yy=np.where(m)[0];q=np.asarray(a);q=q*255 if q.max()<=1.01 else q;m[(np.arange(m.shape[0])[:,None]>yy.min()+.86*(yy.max()-yy.min()))&(q[...,:3].min(2)>70)]=0;n_,l_,t_,_=cv2.connectedComponentsWithStats(np.uint8(m));m=(l_==1+t_[1:,4].argmax()).astype(m.dtype)
    ys,xs=np.where(m);b,n=kesim(D['p'],D['pi'],1.);yn,xn=np.where(n);k2=HP/(yn.max()-yn.min());b,n=kesim(D['p'],D['pi'],k2);yn,xn=np.where(n)
    cx=FW//2;ox=cx-(xs.min()+xs.max())//2;oy=480-ys.min();hem=oy+ys[(xs>xs.mean()-60)&(xs<xs.mean()+60)].max();px=cx-(xn.min()+xn.max())//2;py=int(hem-85)-yn.min();alt=py+yn.max()
    q=xn[yn>yn.max()-60];mid=(xn.min()+xn.max())/2;z=Figur(sd);z.ayak(px+q[q<mid].mean()-4,0,int(alt)+30);z.ayak(px+q[q>mid].mean()+4,1,int(alt)+30)
    z.bas(renkli(b,n,sd+31,D['siy']),n,px,py);z.golge(m,ox,oy);U=ucl(m);z.el(ox+U[0][0],oy+U[0][1]-38,0,-22);z.el(ox+U[1][0],oy+U[1][1]-38,1,-22);z.bas(renkli(a,m,sd+11),m,ox,oy)
    T=lambda p:(ox+(D['o'][0]+p[0]*D['k'])*k1,oy+(D['o'][1]+p[1]*D['k'])*k1);z.boyun([T(p) for p in D['P']]);z.bas_(T((500,0))[0],T((0,-60))[1]-118)
    np.save(ad+'.npy',z.F);json.dump(dict(ox=int(ox),oy=int(oy),k1=k1,px=int(px),py=int(py),k2=k2,alt=int(alt),U=[[float(v) for v in u] for u in U]),open(ad+'.json','w'));Image.fromarray(np.uint8(z.F.clip(0,1)*255)).resize((850,1650),3).save(ad+'.jpg')
yap(*{'g':(G_,'f3g',5),'y':(Y_,'f3y',8),'k':(K_,'f3k',11),'d':(D_,'f3d',14),'a':(A_,'f3a',17),'b':(B_,'f3b',20)}[sys.argv[1]])
