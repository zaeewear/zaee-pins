import sys;sys.path.insert(0,'.')
from kagit import *
S='zaee-balloon-baggy-jean-pantolon'
def jean(i,w=2000):
    a=al(S,i);f=w/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_LANCZOS4);h=a.shape[0];b=cv2.GaussianBlur(a,(0,0),3).astype('f4');m=np.uint8((b[...,2]-b[...,0]>7)&(b.max(2)<225))
    m[:int(h*.05)]=0;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((13,13),np.uint8));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8));n,l,s,_=cv2.connectedComponentsWithStats(m);m=np.uint8(l==1+s[1:,4].argmax());q=m.copy();q=cv2.copyMakeBorder(q,1,1,1,1,cv2.BORDER_CONSTANT);cv2.floodFill(q,None,(0,0),2);m=np.uint8(q[1:-1,1:-1]!=2);m=np.uint8(cv2.GaussianBlur(m.astype('f4'),(0,0),5)>.5);return a,m
if __name__=='__main__':
    W=Image.new('RGB',(2000,1500))
    for k,i in enumerate((6,5)):
        a,m=jean(i);print(a.shape,al(S,i).shape);o=a.copy();o[m==0]=(255,0,255);o=Image.fromarray(o);o.thumbnail((1000,1500));W.paste(o,(k*1000,0))
    W.save('t5.jpg')
