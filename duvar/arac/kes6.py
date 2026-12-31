# mankenleri çekimden saç dahil kes (kendi pikseli)
import sys,cv2,numpy as np
from kagit import al
from PIL import Image
def kes(s,i,y1,x0,x1,out,ortme):
    a=al(s,i)[...,:3];W0=a.shape[1];a=a[:int(y1*W0),int(x0*W0):int(x1*W0)];f=a.astype('f4');H,W=a.shape[:2];sc=700/W
    q=cv2.resize(a,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);h,w=q.shape[:2]
    e=np.concatenate([q[:12].reshape(-1,3),q[:,:6].reshape(-1,3)]);bg=np.median(e,0);d=np.abs(q.astype('f4')-bg);sat=q.max(2).astype(int)-q.min(2)
    m=np.full((h,w),cv2.GC_PR_BGD,np.uint8);m[q.max(2)<105]=1;m[sat>45]=1;m[(sat<14)&(q.min(2)>178)]=0;m[:6]=0
    cv2.grabCut(q[...,::-1].copy(),m,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK);M=np.uint8((m==1)|(m==3));n,l,st,_=cv2.connectedComponentsWithStats(M);M=np.uint8(l==1+st[1:,4].argmax())
    for g in ortme:cv2.fillPoly(M,[np.int32(np.array(g)*[w,h])],1)
    n,l,st,_=cv2.connectedComponentsWithStats(1-M)
    for j in range(1,n):
        if st[j,4]<140:M[l==j]=1
    M=cv2.GaussianBlur(cv2.resize(M.astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),W/900);k=W/700
    ic=cv2.erode(np.uint8(M>.5),np.ones((int(k*7),)*2));dis=cv2.dilate(np.uint8(M>.5),np.ones((int(k*17),)*2));ww=(1-dis).astype('f4')
    B=np.stack([cv2.GaussianBlur(f[...,c]*ww,(0,0),40*k)/(cv2.GaussianBlur(ww,(0,0),40*k)+1e-4) for c in range(3)],2)
    D=(B-f)@np.array([.25,.4,.35],'f4')+.5*np.clip((f.max(2)-f.min(2))-(B.max(2)-B.min(2))-6,0,99);yy,xx=np.mgrid[:H,:W];kv=((xx<.41*W)&(yy<.27*H)) if out=='m75' else (yy<.27*H);A=np.where(kv,np.clip((D-14)/125,0,1),np.clip((D-9)/72,0,1));sac=np.clip((.42-np.mgrid[:H,:W][0]/H)/.04,0,1) if out=='m46' else np.ones((H,W));hard=np.clip((M-.5)*2.2+.35,0,1);A=np.where(dis>0,A,0);A=A*sac+hard*(1-sac);A=np.where(ic>0,1,A)
    F=np.where(A[...,None]>.05,(f-(1-A[...,None])*B)/np.maximum(A[...,None],.05),f).clip(0,255);F=np.where(A[...,None]>.97,f,F)
    np.savez(out+'.npz',F=np.uint8(F),A=np.uint8(A*255));Image.fromarray(np.dstack([np.uint8(F),np.uint8(A*255)])).resize((700,h),3).save(f'tex/{out}.png')
    t=F*A[...,None]+np.array([95,95,97])*(1-A[...,None]);return Image.fromarray(np.uint8(t))
if __name__=='__main__':
    A=kes('acid-wash-nmtnakisli-oversize-zipp-hoodie',2,1.02,0,1,'m46',[[(.05,.36),(.13,.32),(.27,.40),(.27,.61),(.10,.61),(.05,.56)],[(.53,.32),(.76,.32),(.75,.39),(.53,.39)]]);B=kes('-on-siparis-angel-pullu-oversize-hoodie',6,.70,.10,.84,'m75',[[(.335,.47),(.53,.47),(.53,.62),(.47,.78),(.38,.79),(.335,.70)]])
    O=Image.new('RGB',(2000,1050));A.thumbnail((980,1050));B.thumbnail((1010,1050));O.paste(A,(0,0));O.paste(B,(990,0));O.save('t8.jpg',quality=93)
