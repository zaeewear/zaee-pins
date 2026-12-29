import sys;sys.path.insert(0,'.')
from kagit import *
S='2m-motive-tasli-oversize-zip-hoodie';W,H=3400,4200
z=KaraKagit(W,H,seed=7);a,m,L,R=hazir(S,12,2900,2);print(a.shape,al(S,12).shape,R)

sa=cv2.GaussianBlur(a,(0,0),4).astype('f4');sa=np.uint8((sa.max(2)-sa.min(2)<34)&(cv2.erode(m,np.ones((121,121),np.uint8))>0));sa=cv2.morphologyEx(sa,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8));n_,l_,s_,_=cv2.connectedComponentsWithStats(sa);st=np.uint8(l_==1+s_[1:,4].argmax());L=np.where(m>0,np.where(st>0,1,0),255).astype(np.uint8);R=[tuple(np.median(a[L==0],0)),tuple(np.median(a[L==1],0))];print(R)
gx,gy=250,640;gh=a.shape[0]
for P in([(W/2,380),(W/2,gy+gh+170)],[(130,gy+gh*.36),(W-130,gy+gh*.345)],[(160,gy+gh*.885),(W-160,gy+gh*.895)]):z.cizgi(P,3,.34,tek=2)
c,f=z.gecis(a,m,L,R,gx,gy,b1=.27,b2=.52,eg_=.16,seed=6)
sa_=cv2.GaussianBlur(a,(0,0),1.5).astype('f4');z.F[gy:gy+gh,gx:gx+a.shape[1],3]*=cv2.GaussianBlur(np.float32(cv2.erode(np.uint8((sa_.max(2)-sa_.min(2)>24)|(cv2.dilate(st,np.ones((25,25),np.uint8))>0)),np.ones((5,5),np.uint8))),(0,0),1.2)
z.yazi('2M Motive',160,130,300,rot=2,kal=700)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b=lg.point(lambda v:255*(v<128)).getbbox();z.logo(lg.crop(b),2690,190,520)
z.yazi('taşlar tek tek\ndizilecek',150,740,135,rot=5);z.cizgi([(640,960),(1000,1080),(1290,gy+gh*.375)],4,.85,ok=True)
z.yazi('altı kollu yıldız',2540,640,130,rot=-4);
z.yazi('fermuar önde',330,gy+gh+110,140,rot=2)
z.yazi('kış 26/27',2700,325,125,rot=1)
for j,c_ in enumerate(R):z.boya(1450+j*400,gy+gh+160,280,170,c_,seed=j+5)
z.yazi('pembe + gümüş',2330,gy+gh+170,140,rot=-2)
A,F_=z.bas();Image.fromarray(A).save('tex/k2.png');Image.fromarray(F_).save('tex/k2f.png');Image.fromarray(A).resize((1360,1680),3).save('t5.jpg')
# yıldız bölgesi: çizim tarafına konacak taşların yerleri (kâğıt px)
ys,xs=np.where(st);print('yıldız',xs.min(),xs.max(),ys.min(),ys.max(),a.shape);st=cv2.erode(st,np.ones((9,9),np.uint8));P=[];ad=27;r=np.random.default_rng(2)
for j,yy in enumerate(np.arange(ys.min(),ys.max(),ad*.87)):
    for xx in np.arange(xs.min()+(j%2)*ad/2,xs.max(),ad):
        yi,xi=int(yy),int(xx)
        if yi<gh and xi<a.shape[1] and st[yi,xi]:
            u=xi/a.shape[1]+.16*(yi/gh-.5)
            if u<.52 and r.random()<np.clip(1.25-abs(u-.50)*0-(.52-u)*4.2,.0,1):P.append(((gx+xx)/W-.5,.5-(gy+yy)/H))
np.save('tex/k2tas.npy',np.array(P));print(len(P))
