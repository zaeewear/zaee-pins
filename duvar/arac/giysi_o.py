# mankenli fotoğraftan yalnız giysiyi ayırır: beyaz zeminli kesim prodb/<slug>-<100+i>.png
# giysi.py ust|alt|tum slug:i ...
import sys,os
A_=sys.argv[:];sys.argv=sys.argv[:1]
import cv2,numpy as np,onnxruntime as ort,json
from PIL import Image
from scipy import ndimage as nd
from kagit import al,J
so=ort.SessionOptions();so.intra_op_num_threads=4;S=ort.InferenceSession('model/giysi.onnx',so)
def olas(a):
    q=cv2.resize(a,(512,512),interpolation=cv2.INTER_AREA).astype('f4')/255;q=((q-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f4');l=S.run(None,{S.get_inputs()[0].name:q})[0][0];l=np.exp(l-l.max(0));return l/l.sum(0)
def olasilik(a):
    h,w=a.shape[:2];P=np.zeros((18,h//4,w//4),'f4');N=np.zeros((h//4,w//4),'f4')
    for x0,y0,x1,y1 in((0,0,1,1),(0,0,1,.7),(0,.3,1,1)):
        X0,Y0,X1,Y1=int(x0*w),int(y0*h),int(x1*w),int(y1*h);p=olas(a[Y0:Y1,X0:X1]);s=np.s_[Y0//4:Y0//4+(Y1-Y0)//4,X0//4:X0//4+(X1-X0)//4];hh,ww=N[s].shape
        P[(slice(None),)+s]+=np.stack([cv2.resize(c,(ww,hh),interpolation=cv2.INTER_CUBIC) for c in p]);N[s]+=1
    return P/N
SN={'ust':(4,7),'alt':(5,6,8),'tum':(4,5,6,7,8)}
def maske(a,tur):
    h,w=a.shape[:2];P=olasilik(a);p=P[list(SN[tur])].sum(0).clip(0,1);ten=P[[2,11,12,13,14,15]].sum(0)
    # kenarı gerçek fotoğrafa oturt
    k=1100/max(h,w);b=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);H,W=b.shape[:2];p_=cv2.resize(p,(W,H));g=np.where(p_>.5,3,2).astype(np.uint8);g[p_>.97]=1;g[p_<.06]=0
    i_=cv2.erode(np.uint8(p_>.8),np.ones((17,17)));d_=cv2.dilate(np.uint8(p_>.2),np.ones((15,15)));g[i_>0]=1;g[d_==0]=0
    if tur=='ust':
        o=cv2.resize(P[[5,6]].sum(0),(W,H));g[(o>.5)&(p_<.9)]=0
    m,_,_=cv2.grabCut(b[...,::-1].copy(),g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);m=np.uint8((m==1)|(m==3));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)));n,l,st,_=cv2.connectedComponentsWithStats(m)
    if n<2:return np.zeros((h,w),'f4')
    t=st[1:,4];m=np.isin(l,1+np.where(t>.04*t.max())[0]);m=nd.binary_fill_holes(m) if tur!='ust' else m
    f=cv2.GaussianBlur(m.astype('f4'),(0,0),2.2);f=cv2.resize(f,(w,h),interpolation=cv2.INTER_CUBIC);return np.clip((f-.5)*3+.42,0,1)
if __name__=='__main__':
    L=[]
    for t in A_[2:]:
        s,_,i=t.rpartition(':');i=int(i);s=[k for k in J if k.startswith(s)][0];a=al(s,i)[...,:3];f=maske(a,A_[1])
        if A_[1]=='ust':
            # etekten sarkan beyaz iç tişört
            ys=np.where(f.max(1)>.5)[0];y0=int(ys[0]+.80*(ys[-1]-ys[0]));b=cv2.GaussianBlur(a,(0,0),3).astype('f4');ak=np.uint8((b.min(2)>125)&(np.ptp(b,axis=2)<26));ak[:y0]=0;n,l,st,_=cv2.connectedComponentsWithStats(ak&np.uint8(f>.5))
            if b[f>.5].mean()<150:
                for q in range(1,n):
                    if st[q,4]>.002*(f>.5).sum():f=f*(1-cv2.GaussianBlur(cv2.dilate(np.float32(l==q),np.ones((9,9))),(0,0),1.5))
                n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(f>.4));f=f*cv2.GaussianBlur(cv2.dilate(np.float32(l==1+st[1:,4].argmax()),np.ones((5,5))),(0,0),1)
        f=f[...,None];o=np.uint8((a*f+255*(1-f)).clip(0,255));k=100+i+(50 if A_[1]=='alt' else 0);Image.fromarray(o).save(f'prodb/{s[:90]}-{k}.png');q=Image.fromarray(o);q.thumbnail((420,560));L.append(q);print(s[:40],k,a.shape)
    O=Image.new('RGB',(425*min(5,len(L)),565*-(-len(L)//5)),(120,160,200));[O.paste(q,(j%5*425,j//5*565)) for j,q in enumerate(L)];O.save(os.environ.get('OO','giysi.jpg'))
