from figur import *
import sys
T_={'k':(('premium-kontrast-dikis-detayli-oversize-zip-hoodie',5,4),([k for k in J if k.startswith('dumbbell')][0],0,3),1050,860),'e':(('ekose-oversize-ic-tisort-detayli-gomlek',0,3),([k for k in J if k.startswith('ghost-nakisli')][0],0,3),1180,880),'s':(('star-her-mevsim-giyilebilen-double-zip-oversize-hoodie',5,7),([k for k in J if k.startswith('dino-nakisli')][0],0,3),1060,860),'t':(('tasli-kanat-oversize-premium-tisort',7,8),([k for k in J if k.startswith('flame-nakisli')][0],0,3),1080,860)}
def yap(kk,on,sd):
    (s1,fi,bi),(s2,pi,qi),wu,wp=T_[kk];z=Figur(sd);cx=FW//2;es=60 if kk=='k' else 14
    def K(s,i,w):
        a,m=kesim(s,i,1.,es if s==s1 else 14);xs=np.where(m)[1];return kesim(s,i,w/(xs.max()-xs.min()),es if s==s1 else 14)+(w/(xs.max()-xs.min()),)
    a,m,k1=K(s1,fi if on else bi,wu);b,n,k2=K(s2,pi if on else qi,wp);ys,xs=np.where(m);yn,xn=np.where(n);ox=cx-(xs.min()+xs.max())//2;oy=(470 if kk in 'kst' else 395)-ys.min();hem=oy+ys[(xs>xs.mean()-60)&(xs<xs.mean()+60)].max();px=cx-(xn.min()+xn.max())//2;py=int(hem-70)-yn.min();alt=py+yn.max()
    q=xn[yn>yn.max()-60];mid=(xn.min()+xn.max())/2;z.ayak(px+q[q<mid].mean()-4,0,int(alt)+30,not on);z.ayak(px+q[q>mid].mean()+4,1,int(alt)+30,not on);z.bas(kursun_(b,n,sd+31,.46),n,px,py);z.golge(m,ox,oy,20,14,.5)
    x0,x1=xs.min(),xs.max();w=x1-x0;U=[]
    for u0,u1 in((x0,x0+int(w*.2)),(x1-int(w*.2),x1)):
        c=m[:,u0:u1+1];y=np.where(c.any(1))[0].max();r=np.where(c[y-14:y].any(0))[0];U.append((u0+(r.min()+r.max())/2,y))
    
    if kk=='t':
        for g_ in(-1,1):
            f_=lambda x:cx+g_*(cx-x) if g_>0 else x
            z.boyun([(f_(x),y) for x,y in((345,980),(480,1040),(432,1250),(398,1440),(322,1428),(312,1230))]);z.el(f_(360),1425,int(g_>0),-14,.85)
    if kk!='t':z.el(ox+U[0][0],oy+U[0][1]-34,0,-14,.85)
    if kk!='t':z.el(ox+U[1][0],oy+U[1][1]-34,1,-14,.85)
    ust=oy+ys[(xs>xs.mean()-40)&(xs<xs.mean()+40)].min()
    kap=kk in 'ks'
    if not on:z.bas_(cx,ust-(70 if kap else 100))
    C=kursun_(a,m,sd+11,.40);z.bas(C,m,ox,oy)
    if on:
        d=float(DY.get(kk+str(int(on)),0));P=PY[kk+str(int(on))]
        z.boyun([(cx+x,ust+y) for x,y in P]);z.bas_(cx,ust+d)
    np.save(f'f7{kk}_{int(on)}.npy',z.F);json.dump(dict(k1=k1,k2=k2,ox=int(ox),oy=int(oy),px=int(px),py=int(py),alt=int(alt),ust=int(ust),hem=int(hem)),open(f'f7{kk}_{int(on)}.json','w'));Image.fromarray(np.uint8(z.F.clip(0,1)*255)).resize((560,1087),3).save(f'f7{kk}_{int(on)}.jpg')
DY={'s1':40,'t1':-125,'t0':-125,'k1':40,'e1':-95,'e0':-95}
PY={'s1':[(-62,60),(62,60),(66,190),(40,250),(0,300),(-40,250),(-66,190)],'t1':[(-66,-90),(66,-90),(72,30),(50,75),(0,95),(-50,75),(-72,30)],'k1':[(-62,60),(62,60),(66,190),(40,250),(0,300),(-40,250),(-66,190)],'e1':[(-66,-60),(66,-60),(70,60),(48,110),(0,150),(-48,110),(-70,60)],'e0':[(-60,-60),(60,-60),(64,6),(0,12),(-64,6)]}
yap(sys.argv[1],sys.argv[2]=='1',int(sys.argv[3]))
