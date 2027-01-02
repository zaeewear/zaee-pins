from figur import *
import sys
S0=lambda p:[k for k in J if k.startswith(p)][0]
T_={'m':((S0('minimal-deri'),100,105),(S0('dragon-nakisli-ayarlanabilir-paca-baggy'),0,3),1,1),'h':((S0('oversize-kapusonlu-f'),100,102),(S0('444-nak'),0,3),1,1),'d':((S0('siyah-oversize-deri'),123,125),(S0('blade-star'),4,3),1,1),'p':((S0('boxy-kalip-bomber'),120,103),(S0('tribal-star'),4,3),1,1),'v':((S0('vintage-ekstra-oversize-street'),100,104),(S0('creation-premium'),0,3),1070,800),'u':((S0('urban-panel'),100,104),(S0('dragon-nakisli'),0,3),1070,800),'g':((S0('guclu'),2,0),(S0('777-premium'),0,3),1060,860),'c':((S0('premium-nakisli-shadow'),107,102),(S0('flash-premium'),0,3),1100,860),'k':(('premium-kontrast-dikis-detayli-oversize-zip-hoodie',5,4),([k for k in J if k.startswith('dumbbell')][0],0,3),1050,860),'e':(('ekose-oversize-ic-tisort-detayli-gomlek',0,3),([k for k in J if k.startswith('ghost-nakisli')][0],0,3),1180,880),'s':(('star-her-mevsim-giyilebilen-double-zip-oversize-hoodie',5,7),([k for k in J if k.startswith('dino-nakisli')][0],0,3),1060,860),'t':(('tasli-kanat-oversize-premium-tisort',7,8),([k for k in J if k.startswith('flame-nakisli')][0],0,3),1080,860)}
_kes=kesim
def kesim(s_,i,ol,es=14):
    if i<100:return _kes(s_,i,ol,es)
    a=al(s_,i)[...,:3].copy();f=cv2.morphologyEx(np.uint8((255-a.min(2).astype(int))>5),cv2.MORPH_CLOSE,np.ones((11,11),np.uint8));n,l,st,_=cv2.connectedComponentsWithStats(f);m=np.uint8(l==1+st[1:,4].argmax());ys,xs=np.where(m);h=ys.max()-ys.min()
    if i==107:
        q=m.copy();q[ys.min()+int(.135*h):]=0;y_,x_=np.where(q);H_=cv2.convexHull(np.int32(np.stack([x_,y_],1)));c=np.zeros_like(m);cv2.fillPoly(c,[H_],1);x0,x1=x_.min(),x_.max();cv2.ellipse(c,((x0+x1)//2,ys.min()+int(.04*h)),(int((x1-x0)*.30),int(.06*h)),0,180,360,1,-1)
        b=(c>0)&(a.min(2)>150);a[b]=np.uint8(46+np.random.default_rng(3).normal(0,4,(int(b.sum()),1)).clip(-9,9));m=m|c
    m=np.uint8(nd.binary_fill_holes(m));sz=(round(a.shape[1]*ol),round(a.shape[0]*ol));return cv2.resize(a,sz,interpolation=cv2.INTER_AREA if ol<1 else cv2.INTER_CUBIC),bl(cv2.resize(np.float32(m),sz),2)>.5
def yap(kk,on,sd):
    (s1,fi,bi),(s2,pi,qi),wu,wp=T_[kk];z=Figur(sd);cx=FW//2;es=60 if kk=='k' else 14
    def K(s,i,h):
        a,m=kesim(s,i,1.,es if s==s1 else 14);ys,xs=np.where(m);o=(xs>xs.mean()-60)&(xs<xs.mean()+60);k=h/((ys[o].max() if s==s1 else ys.max())-ys.min());return kesim(s,i,k,es if s==s1 else 14)+(k,)
    a,m,k1=K(s1,fi if on else bi,HU.get(kk,1040));b,n,k2=K(s2,pi if on else qi,1420);ys,xs=np.where(m);yn,xn=np.where(n);ox=cx-(xs.min()+xs.max())//2;oy=(470 if kk in 'kstgch' else 395)-ys.min();hem=oy+ys[(xs>xs.mean()-60)&(xs<xs.mean()+60)].max();px=cx-(xn.min()+xn.max())//2;py=int(hem-70)-yn.min();alt=py+yn.max()
    q=xn[yn>yn.max()-60];mid=(xn.min()+xn.max())/2;z.ayak(px+q[q<mid].mean()-4,0,int(alt)+30,not on);z.ayak(px+q[q>mid].mean()+4,1,int(alt)+30,not on);z.bas(kursun_(b,n,sd+31,.46),n,px,py);z.golge(m,ox,oy,20,14,.5)
    x0,x1=xs.min(),xs.max();w=x1-x0;U=[]
    for u0,u1 in((x0,x0+int(w*.2)),(x1-int(w*.2),x1)):
        c=m[:,u0:u1+1];y=np.where(c.any(1))[0].max();r=np.where(c[y-14:y].any(0))[0];U.append((u0+(r.min()+r.max())/2,y))
    
    if kk=='t':
        r_=k1/(.92863 if on else json.load(open('eski/f7t_0.json'))['k1'])
        for g_ in(-1,1):
            f0=lambda x:cx-(cx-x)*r_;f_=lambda x:cx+(cx-f0(x)) if g_>0 else f0(x);fy=lambda y:470+(y-502)*r_
            z.boyun([(f_(x),fy(y)) for x,y in((345,980),(480,1040),(432,1250),(398,1440),(322,1428),(312,1230))]);z.el(f_(360),fy(1425),int(g_>0),-14,.85)
    if kk!='t':z.el(ox+U[0][0],oy+U[0][1]-34,0,-14,.85)
    if kk!='t':z.el(ox+U[1][0],oy+U[1][1]-34,1,-14,.85)
    ust=oy+ys[(xs>xs.mean()-40)&(xs<xs.mean()+40)].min()
    kap=kk in 'ksgch'
    if not on:z.bas_(cx,ust-(70 if kap else 100))
    C=kursun_(a,m,sd+11,.40)
    if kk=='m' and on:
        q=np.uint8((a.min(2)>120)&(np.ptp(a,axis=2)<70)&m);X=np.arange(a.shape[1]);q[:,np.abs(X-(xs.min()+xs.max())/2)>.2*(xs.max()-xs.min())]=0;q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((41,41)));q=cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((15,15)));n_,l_,s_,_=cv2.connectedComponentsWithStats(q);q=np.uint8(l_==1+s_[1:,4].argmax())&np.uint8(m);a=a.copy();g_=cv2.medianBlur(a,61) if a.dtype==np.uint8 else a;w=bl(q.astype('f4'),1.2)[...,None];yy=np.linspace(0,1,a.shape[0])[:,None,None];C=C*(1-w)+(.965-.05*bl(1-q.astype('f4'),9)[...,None])*w;si=bl(cv2.morphologyEx(q,cv2.MORPH_GRADIENT,np.ones((3,3))).astype('f4'),1.1)[...,None];C=C*(1-.55*np.clip(si,0,1))
    if kk=='p' and on:
        t=cv2.morphologyEx(np.uint8((a.min(2)>228)&m),cv2.MORPH_OPEN,np.ones((3,3)));w=bl(t.astype('f4'),1.2)[...,None];si=bl(cv2.morphologyEx(t,cv2.MORPH_GRADIENT,np.ones((3,3))).astype('f4'),1.1)[...,None];C=C*(1-w)+.97*w;C=C*(1-.55*np.clip(si,0,1))
    z.bas(C,m,ox,oy)
    if on:
        d=float(DY.get(kk+str(int(on)),0));P=PY[kk+str(int(on))]
        z.boyun([(cx+x,ust+y) for x,y in P]);z.bas_(cx,ust+d)
    np.save(f'f9{kk}_{int(on)}.npy',z.F);json.dump(dict(k1=k1,k2=k2,ox=int(ox),oy=int(oy),px=int(px),py=int(py),alt=int(alt),ust=int(ust),hem=int(hem)),open(f'f9{kk}_{int(on)}.json','w'));Image.fromarray(np.uint8(z.F.clip(0,1)*255)).resize((560,1087),3).save(f'f9{kk}_{int(on)}.jpg')
HU=dict(m=1000,h=1040,d=960,p=960,t=930,e=960,v=960,u=850,c=1040)
DY={'m1':-185,'m0':-95,'h1':-85,'d1':-165,'d0':-95,'p1':-115,'p0':-60,'v1':-185,'v0':-95,'u1':-185,'u0':-95,'g1':40,'c1':-75,'s1':40,'t1':-125,'t0':-125,'k1':40,'e1':-95,'e0':-95}
PY={'m1':[(-62,-130),(62,-130),(66,0),(44,60),(0,100),(-44,60),(-66,0)],'m0':[(-60,-60),(60,-60),(64,6),(0,12),(-64,6)],'h1':[(-62,-40),(62,-40),(66,40),(44,80),(0,105),(-44,80),(-66,40)],'d1':[(-58,-90),(58,-90),(60,0),(44,14),(0,18),(-44,14),(-60,0)],'d0':[(-60,-60),(60,-60),(64,6),(0,12),(-64,6)],'p1':[(-60,-60),(60,-60),(64,50),(40,82),(0,95),(-40,82),(-64,50)],'p0':[(-60,-60),(60,-60),(64,6),(0,12),(-64,6)],'v1':[(-62,-130),(62,-130),(66,0),(44,60),(0,100),(-44,60),(-66,0)],'u1':[(-62,-130),(62,-130),(66,0),(44,60),(0,100),(-44,60),(-66,0)],'v0':[(-60,-60),(60,-60),(64,6),(0,12),(-64,6)],'u0':[(-60,-60),(60,-60),(64,6),(0,12),(-64,6)],'g1':[(-62,60),(62,60),(66,190),(40,250),(0,300),(-40,250),(-66,190)],'c1':[(-62,60),(62,60),(66,190),(40,250),(0,300),(-40,250),(-66,190)],'s1':[(-62,60),(62,60),(66,190),(40,250),(0,300),(-40,250),(-66,190)],'t1':[(-66,-90),(66,-90),(72,30),(50,75),(0,95),(-50,75),(-72,30)],'k1':[(-62,60),(62,60),(66,190),(40,250),(0,300),(-40,250),(-66,190)],'e1':[(-66,-60),(66,-60),(70,60),(48,110),(0,150),(-48,110),(-70,60)],'e0':[(-60,-60),(60,-60),(64,6),(0,12),(-64,6)]}
yap(sys.argv[1],sys.argv[2]=='1',int(sys.argv[3]))
