# python3 birlestir2.py x.png x.jpg : masa ışıklı çekim; kâğıt çizimi orijinal koyuluğunda ve odanın gölgesiyle; gerçek ürün birebir renginde
import sys,subprocess,cv2,numpy as np
a,o=sys.argv[1:3];q=lambda e:a.replace('.png',e+'.png');subprocess.run([sys.executable,'ton.py',a,q('-duvar')],check=True)
d=cv2.imread(q('-duvar')).astype('f4')/255;f=cv2.imread(q('-foto'),-1).astype('f4')/65535;m=cv2.imread(q('-maske'),-1).astype('f4')/65535
al=f[...,3:];U=f[...,:3];M=np.clip(m[...,1:2]/np.maximum(m[...,3:],1e-3),0,1)*al
sg=d.shape[1]/420;A=al[...,0];B=lambda x:cv2.GaussianBlur(x,(0,0),sg)
# çizgisiz kâğıt yüzeyinden ışık haritası: çizginin kendisi ışık sanılmasın
pk=np.median(U[(A>.99)&(M[...,0]<.01)],0);w=A*(np.abs(U-pk).max(2)<.05)*(1-M[...,0])*cv2.erode(np.float32(A>.995),np.ones((int(sg*2.2)|1,)*2))+1e-4;L=d.mean(2)/np.maximum(U.mean(2),.05);s=B(L*w)/B(w);g=cv2.GaussianBlur(L*w,(0,0),sg*8)/cv2.GaussianBlur(w,(0,0),sg*8);k=np.clip(B(w)*4,0,1) if pk.mean()>.5 else np.clip(B(w)*2.2-.9,0,1);s=s*k+g*(1-k)
if pk.mean()<.5:
    # koyu kâğıt: taş parıltısı ve boya ışık sanılmasın, yüzeye yumuşak eğri oturt
    H,W=A.shape;y,x=np.mgrid[:H,:W].astype('f4');x=x/W-.5;y=y/H-.5;T=np.stack([np.ones_like(x),x,y,x*x,x*y,y*y],2);v=w>.5;p=T[v][::97];q=L[v][::97];o_=q<np.percentile(q,90);c=np.linalg.lstsq(p[o_],q[o_],rcond=None)[0];s=(T@c).astype('f4')
ac=(A>.99)&(np.abs(U-pk).max(2)<.05) if pk.mean()>.5 else A>.99;n=np.percentile(s[ac],88);s=np.clip(s/n,.35,1.03 if pk.mean()>.5 else 1.5)[...,None]
renk=cv2.GaussianBlur(d,(0,0),sg*20);P=U*s;r=d*(1-al)+(P*(1-M)+U*M)*al if True else d
r=P*0+d*(1-al)+P*al*(1)+(U-U*s)*M
if 'kumas' in sys.argv: r=d*(1-M)+U*M
cv2.imwrite(o,np.uint8(np.clip(r,0,1)*255+.5),[cv2.IMWRITE_JPEG_QUALITY,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
