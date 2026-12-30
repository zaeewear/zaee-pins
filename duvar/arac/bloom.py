# neonun havaya yaydığı ışık; ürün pikselleri birlestir2'de sonradan orijinal basıldığı için etkilenmez
import sys,cv2,numpy as np
f=sys.argv[1];d=cv2.imread(f,-1);mx=65535. if d.dtype==np.uint16 else 255.;x=d[...,:3].astype('f4')/mx;w=x.shape[1]
b,g,r=cv2.split(x);k=np.clip((r-.55)/.25,0,1)*np.clip((r-g-.10)/.2,0,1);k=np.maximum(k,np.clip((r-.93)/.06,0,1)*np.clip((r-b-.02)/.05,0,1)*np.clip(cv2.GaussianBlur(k,(0,0),w/500)*4,0,1))
B=sum(a*cv2.GaussianBlur(k,(0,0),w*s) for a,s in((.40,.0028),(.45,.008),(.75,.024),(.95,.07)));c=np.array([.10,.055,1.0],'f4')
y=1-(1-x)*(1-np.clip(B[...,None]*c*.62,0,.95));d=d.copy();d[...,:3]=np.clip(y*mx,0,mx).astype(d.dtype);cv2.imwrite(f,d)
