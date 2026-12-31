from figur import *
import sys
T_={'k':(('premium-kontrast-dikis-detayli-oversize-zip-hoodie',5,4),([k for k in J if k.startswith('dumbbell')][0],0,3),1050,860),'e':(('ekose-oversize-ic-tisort-detayli-gomlek',0,3),([k for k in J if k.startswith('ghost-nakisli')][0],0,3),1180,880)}
def yap(kk,on,sd):
    (s1,fi,bi),(s2,pi,qi),wu,wp=T_[kk];z=Figur(sd);cx=FW//2;es=60 if kk=='k' else 14
    def K(s,i,w):
        a,m=kesim(s,i,1.,es if s==s1 else 14);xs=np.where(m)[1];return kesim(s,i,w/(xs.max()-xs.min()),es if s==s1 else 14)+(w/(xs.max()-xs.min()),)
    a,m,k1=K(s1,fi if on else bi,wu);b,n,k2=K(s2,pi if on else qi,wp);ys,xs=np.where(m);yn,xn=np.where(n);ox=cx-(xs.min()+xs.max())//2;oy=(470 if kk=='k' else 395)-ys.min();hem=oy+ys[(xs>xs.mean()-60)&(xs<xs.mean()+60)].max();px=cx-(xn.min()+xn.max())//2;py=int(hem-70)-yn.min();alt=py+yn.max()
    q=xn[yn>yn.max()-60];mid=(xn.min()+xn.max())/2;z.ayak(px+q[q<mid].mean()-4,0,int(alt)+30,not on);z.ayak(px+q[q>mid].mean()+4,1,int(alt)+30,not on);z.bas(kursun_(b,n,sd+31,.46),n,px,py);z.golge(m,ox,oy,20,14,.5)
    x0,x1=xs.min(),xs.max();w=x1-x0;U=[]
    for u0,u1 in((x0,x0+int(w*.2)),(x1-int(w*.2),x1)):
        c=m[:,u0:u1+1];y=np.where(c.any(1))[0].max();r=np.where(c[y-14:y].any(0))[0];U.append((u0+(r.min()+r.max())/2,y))
    z.el(ox+U[0][0],oy+U[0][1]-34,0,-14,.85);z.el(ox+U[1][0],oy+U[1][1]-34,1,-14,.85)
    ust=oy+ys[(xs>xs.mean()-40)&(xs<xs.mean()+40)].min()
    kap=kk=='k'
    if not on:z.bas_(cx,ust-(70 if kap else 100))
    C=kursun_(a,m,sd+11,.40);z.bas(C,m,ox,oy)
    if on:
        d=float(DY.get(kk+str(int(on)),0));P=PY[kk+str(int(on))]
        z.boyun([(cx+x,ust+y) for x,y in P]);z.bas_(cx,ust+d)
    np.save(f'f7{kk}_{int(on)}.npy',z.F);json.dump(dict(k1=k1,k2=k2,ox=int(ox),oy=int(oy),px=int(px),py=int(py),alt=int(alt),ust=int(ust),hem=int(hem)),open(f'f7{kk}_{int(on)}.json','w'));Image.fromarray(np.uint8(z.F.clip(0,1)*255)).resize((560,1087),3).save(f'f7{kk}_{int(on)}.jpg')
DY={'k1':40,'e1':-95,'e0':-95}
PY={'k1':[(-62,60),(62,60),(66,190),(40,250),(0,300),(-40,250),(-66,190)],'e1':[(-66,-60),(66,-60),(70,60),(48,110),(0,150),(-48,110),(-70,60)],'e0':[(-60,-60),(60,-60),(64,6),(0,12),(-64,6)]}
yap(sys.argv[1],sys.argv[2]=='1',int(sys.argv[3]))
