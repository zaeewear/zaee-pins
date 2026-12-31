# konsept 8: gerçek stok fotoğrafta yalnız kâğıtların içi değişir; kişi olduğu gibi kalır
from figur import *
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');lg=lg.crop(lg.point(lambda v:255*(v<128)).getbbox())
def temiz(I,m,p=78,win=41,sc=8,doy=1.):
    q=cv2.resize(I,None,fx=1/sc,fy=1/sc,interpolation=cv2.INTER_AREA);mm=cv2.erode(cv2.resize(np.uint8(m),(q.shape[1],q.shape[0]),interpolation=cv2.INTER_NEAREST),np.ones((3,3)))>0;ys,xs=np.where(mm);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;q=q[y0:y1,x0:x1].copy();mm=mm[y0:y1,x0:x1]
    L=q.max(2);L=np.where(mm&((q.max(2)-q.min(2))/(q.max(2)+1e-3)<doy),L,np.nan);import warnings;warnings.simplefilter('ignore')
    O=np.zeros_like(q);H_,W_=L.shape;st=4;gy=np.arange(0,H_,st);gx=np.arange(0,W_,st);G=np.full((len(gy),len(gx),3),np.nan,'f4');r=win//2
    for a,y in enumerate(gy):
        for b,x in enumerate(gx):
            s=np.s_[max(0,y-r):y+r+1,max(0,x-r):x+r+1];l=L[s];ok=np.isfinite(l)
            if ok.sum()<30:continue
            t=np.nanpercentile(l,p);k=ok&(np.abs(l-t)<.05);G[a,b]=np.median(q[s][k],0)
    bad=~np.isfinite(G[...,0]);idx=nd.distance_transform_edt(bad,return_distances=False,return_indices=True);G=G[tuple(idx)];G=cv2.GaussianBlur(G,(0,0),1.2);q=cv2.resize(G,(W_,H_),interpolation=cv2.INTER_CUBIC);F=np.ones((I.shape[0],I.shape[1],3),'f4');Q=cv2.resize(q,((x1-x0)*sc,(y1-y0)*sc),interpolation=cv2.INTER_CUBIC);yy,xx=y0*sc,x0*sc;h=min(Q.shape[0],I.shape[0]-yy);w=min(Q.shape[1],I.shape[1]-xx);P=cv2.copyMakeBorder(Q[:h,:w],yy,I.shape[0]-yy-h,xx,I.shape[1]-xx-w,cv2.BORDER_REPLICATE);return P
def sayfa_(I,poly,quad,art,hariç,gren=.006,bulan=.8,**k):
    H_,W_=I.shape[:2];m=np.zeros((H_,W_),np.uint8);cv2.fillPoly(m,[np.int32(poly)],1);m[hariç>.5]=0;C=temiz(I,m,**k);h,w=art.shape[:2];M=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(quad));s=np.hypot(*(np.float32(quad[1])-np.float32(quad[0])))/w
    A=bl(art,max(.01,.45/s)) if s<1 else art;A=cv2.warpPerspective(A,M,(W_,H_),flags=cv2.INTER_CUBIC,borderValue=(1,1,1));A=bl(A,bulan);n=bl(np.random.default_rng(3).normal(0,1,(H_,W_)).astype('f4'),.8);n/=n.std();a=bl(np.float32(m),1.1)[...,None];return I*(1-a)+(C*A.clip(0,1)+n[...,None]*gren)*a
def cizim(s,i,w,ton=.40,renk=False,sd=3,e=14):
    a,m=kesim(s,i,1.,e);ys,xs=np.where(m);k=w/(xs.max()-xs.min());a,m=kesim(s,i,k,e);ys,xs=np.where(m);C=renkli(a,m,sd) if renk else kursun_(a,m,sd,ton);al_=bl(np.float32(m),.9)[...,None];C=1-(1-C)*al_;return C[max(0,ys.min()-8):ys.max()+9,max(0,xs.min()-8):xs.max()+9]
def yap(A,c,x,y):h,w=c.shape[:2];h=min(h,A.shape[0]-y);w=min(w,A.shape[1]-x);A[y:y+h,x:x+w]*=c[:h,:w]
def yaz_(A,t,x,y,b,koyu=.82,w=480,f='Caveat.ttf'):
    im=Image.new('L',(A.shape[1],A.shape[0]),0);d=ImageDraw.Draw(im);fo=ImageFont.truetype('fonts/'+f,b)
    try:fo.set_variation_by_axes([w])
    except Exception:pass
    for i,s in enumerate(t.split('\n')):d.text((x,y+i*b*.95),s,font=fo,fill=255)
    A*=(1-np.array(im).astype('f4')/255*koyu*np.clip(.9+.14*gur(5,A.shape[:2],1.4),0,1))[...,None]
def logo_(A,x,y,w,koyu=.85):l=lg.resize((w,int(w*lg.height/lg.width)),3);A[y:y+l.height,x:x+w]*=(1-(1-np.array(l).astype('f4')/255)*koyu)[...,None]
