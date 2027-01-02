import yama5,sys
from ins import *
g=lambda p:[k for k in J if k.startswith(p)][0]
def duz(s,i,o,sol=14):
    a=al(s,i)[...,:3].copy();m=a.min(2)<250;ys,xs=np.where(m);y0,y1=ys.min(),ys.max();ya=int(y0+.60*(y1-y0));yb=int(y1-.065*(y1-y0));R=[np.where(m[y])[0] for y in range(ya,ya+40)];xl=int(np.median([r.min() for r in R]));xr=int(np.median([r.max() for r in R]))
    XL,XR=xl,xr;G=.055*(xr-xl)
    for y in range(ya,yb):
        u=min(1,(y-ya)/(.5*(yb-ya)));xl=int(XL-G*u);xr=int(XR+G*u);r=np.where(m[y])[0];l,q=max(r.min()+sol,xl),min(r.max()-sol,xr);a[y,xl:l]=a[y,l];a[y,q:xr]=a[y,q]
        a[y,:xl]=255;a[y,xr:]=255
    XX=[]
    for y in range(ya,yb):
        r=np.where(m[y])[0];l,q=max(r.min()+sol,XL),min(r.max()-sol,XR);XX.append((l,q,np.median(a[y,l:l+50],0),np.median(a[y,q-50:q],0)))
    Cl=cv2.GaussianBlur(np.float32([x[2] for x in XX])[:,None],(0,0),sigmaX=.1,sigmaY=60)[:,0];Cr=cv2.GaussianBlur(np.float32([x[3] for x in XX])[:,None],(0,0),sigmaX=.1,sigmaY=60)[:,0];rn=np.random.default_rng(2)
    for n_,y in enumerate(range(ya,yb)):
        u=min(1,n_/(.5*(yb-ya)));xl=int(XL-G*u);xr=int(XR+G*u);l,q,_,_=XX[n_];yum=40 if sol>40 else 8
        for s0,s1,c,t in((xl,l+yum,Cl[n_],1),(q-yum,xr,Cr[n_],0)):
            k=np.arange(s0,s1);w=np.clip((l+yum-k)/yum,0,1) if t else np.clip((k-q+yum)/yum,0,1);a[y,s0:s1]=np.uint8((a[y,s0:s1]*(1-w[:,None])+(c+rn.normal(0,2.5,(len(k),1)))*w[:,None]).clip(0,255))
    a[yb:]=255;Image.fromarray(a).save(f'prodb/{s[:90]}-{o}.png')
if __name__=='__main__':
    for t in sys.argv[1:]:
        p,a,b,c=t.split(':');duz(g(p),int(a),int(b),int(c))
