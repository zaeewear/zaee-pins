import sys,glob;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
N=[('8','siyah'),('9','füme'),('0','gri'),('12','lacivert'),('15','saks'),('14','çam'),('13','haki'),('10','bordo'),('11','pembe')]
# nakışın merkezi (x,y) ham görüntüde bulunur
r=np.random.default_rng(7);PZ=760;K=4;W,H=2800,3350
z=Kagit(W,H,seed=160);lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
z.yazi('VNM eşofman',150,100,260,rot=2,kal=700,koyu=1);z.cizgi([(160,395),(700,375),(1330,340)],6,.95,tek=2);z.logo(lg,2210,190,420)
D=np.zeros((H,W,4),'u1')
C0={'0':(767,396),'10':(752,426),'11':(759,392),'12':(728,467),'13':(755,395),'14':(753,395),'15':(758,395),'8':(729,478),'9':(729,467)}
# nakış şekli: ürünün kendi VNM nakışı (saks fotoğrafı, en net kontrast)
q=np.asarray(Image.open(glob.glob('prodb/her-mevsim*alti-15.png')[0]).convert('RGB'))[395-56:395+56,758-56:758+56].astype('f4');q=q[...,0];q=cv2.resize(q,(PZ,PZ),interpolation=cv2.INTER_CUBIC);q[:,int(PZ*.86):]=0;q=np.clip((q-20)/210,0,1);q=cv2.GaussianBlur(q,(0,0),2.5);A=np.clip((q-.40)*9,0,1);l,n=nd.label(A>.3);sz=np.bincount(l.ravel());sz[0]=0;A*=np.isin(l,np.where(sz>350)[0]);A=cv2.GaussianBlur(A.astype('f4'),(0,0),1.1)
ys,xs=np.where(A>.5);A=np.roll(np.roll(A,PZ//2-(ys.min()+ys.max())//2,0),PZ//2-(xs.min()+xs.max())//2,1)[...,None];Image.fromarray(np.uint8(A[...,0]*255)).save('t7.png')
for i,(k,ad) in enumerate(N):
    a=np.asarray(Image.open(glob.glob(f'prodb/her-mevsim*alti-{k}.png')[0]).convert('RGB'));cx,cy=C0[k]
    ref=a[cy+38:cy+66,cx-34:cx+8].reshape(-1,3).astype('f4');kum=np.median(ref,0);print(ad,kum,ref.std(0).max())
    # kumaş: ürünün gerçek rengi + çekimdeki yumuşak ışık geçişi + şardon dokusu
    c=cv2.resize(a[cy+4:cy+74,cx-62:cx+8],(PZ,PZ),interpolation=cv2.INTER_CUBIC).astype('f4');w2=(np.abs(c-kum).max(2)<14).astype('f4')+1e-3;low=cv2.GaussianBlur(c*w2[...,None],(0,0),150)/cv2.GaussianBlur(w2,(0,0),150)[...,None];low=low/low.reshape(-1,3).mean(0)*kum
    t1=cv2.GaussianBlur(r.normal(0,1,(PZ,PZ)).astype('f4'),(0,0),sigmaX=1.0,sigmaY=2.4);t1/=t1.std();t2=cv2.GaussianBlur(r.normal(0,1,(PZ,PZ)).astype('f4'),(0,0),sigmaX=7,sigmaY=2);t2/=t2.std();s_=.045 if kum.mean()>60 else .085
    F=low*(1+(.05*t1+.075*t2 if k=='0' else s_*(.75*t1+.55*t2)))[...,None]
    Y,X=np.mgrid[:PZ,:PZ].astype('f4');yon=np.where(X<PZ/2,1,-1);ip=.5+.5*np.sin((X*yon*.55+Y*.85)*.95+t2*.5);nk=np.array([240,238,236],'f4')*(.84+.16*ip)[...,None]
    dt=cv2.distanceTransform(np.uint8(A[...,0]>.5),cv2.DIST_L2,5);nk*=(.80+.20*np.clip(dt/7,0,1))[...,None]
    go=cv2.GaussianBlur(np.roll(np.roll(A[...,0],7,0),4,1),(0,0),5)*(1-A[...,0]);F*=(1-.45*go)[...,None];P=F*(1-A)+nk*A
    # testere kenar
    al_=np.zeros((PZ,PZ),'u1');e=16;ts=[(x,e if (x//e)%2 else 2) for x in range(e,PZ-e+1,e)];pt=ts+[(PZ-e if (y//e)%2 else PZ-2,y) for y in range(e,PZ-e+1,e)]+[(x,PZ-e if (x//e)%2 else PZ-2) for x in range(PZ-e,e-1,-e)]+[(e if (y//e)%2 else 2,y) for y in range(PZ-e,e-1,-e)];im=Image.new('L',(PZ*2,PZ*2));ImageDraw.Draw(im).polygon([(x*2,y*2) for x,y in pt],fill=255);al_=np.asarray(im.resize((PZ,PZ),Image.LANCZOS))
    Q=Image.fromarray(np.dstack([np.uint8(P.clip(0,255)),al_])).rotate(r.uniform(-1.6,1.6),Image.BICUBIC,expand=False)
    gx=150+(i%3)*(PZ+110);gy=500+(i//3)*(PZ+185);qq=np.asarray(Q);ma=qq[...,3:]/255.;D[gy:gy+PZ,gx:gx+PZ]=qq
    z.yazi(ad,gx+20,gy+PZ+20,125,rot=1.5,koyu=1)
A,_=z.bas();Image.fromarray(A).save('tex/k16k.png');Image.fromarray(D).save('tex/k16.png');Image.fromarray(D).save('tex/k16f.png')
o=Image.fromarray(A);o.paste(Image.fromarray(D),(0,0),Image.fromarray(D));o.resize((1100,1316)).save('t6.jpg')
# kartona yapıştırılmış kumaşlar: kenarında ince temas gölgesi
al_=D[...,3].astype('f4')/255;g1=cv2.GaussianBlur(np.roll(np.roll(al_,9,0),-7,1),(0,0),8);g2=cv2.GaussianBlur(al_,(0,0),3)
P=A.astype('f4')*(1-.42*np.maximum(g1,g2*.8))[...,None]*(1-al_[...,None])+D[...,:3]*al_[...,None]
Image.fromarray(np.uint8(P.clip(0,255))).save('tex/k16.png');Image.fromarray(np.dstack([D[...,:3],D[...,3]])).save('tex/k16f.png')
