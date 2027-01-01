import cv2,numpy as np,glob
from PIL import Image
def ac(p,i):f=glob.glob(f'prodb/{p}*-{i}.png')[0];return f,np.array(Image.open(f).convert('RGB'))
def kes(p,i,b,k,S,renk=None):
    f,a=ac(p,i);h,w=a.shape[:2];Y,X=np.mgrid[:h,:w];m=np.zeros((h,w),bool)
    T=lambda q:(b[0]+q[0]*k,b[1]+q[1]*k)
    for yan,P in S:
        P=[T(q) for q in P];ys=[q[1] for q in P];xs=[q[0] for q in P];l=np.interp(Y[:,0],ys,xs)[:,None];r=(Y>=ys[0])&(Y<=ys[-1]);m|=r&((X<l) if yan<0 else (X>l))
    if renk:m|=renk(a,Y,X,h,w)
    M=cv2.GaussianBlur(np.float32(m),(0,0),1.6)[...,None];Image.fromarray(np.uint8(a*(1-M)+255*M)).save(f);print(f)
K=1.0406
D=lambda P,ox,oy:[((x*K-ox),(y*K-oy)) for x,y in P]
kes('angel-dust',100,(460,1015),3.58,[(-1,D([(93,322),(88,420),(83,520)],0,0)),(1,D([(371,322),(377,400),(388,500)],0,0))])
kes('zaeestudio-logo',102,(310,1055),3.62,[(1,D([(1853,310),(1857,380),(1872,470),(1885,520)],1500,0))])
kes('zaee-kapuson',105,(432,678),4.06,[],lambda a,Y,X,h,w:(Y>678+4.06*555*K)&(cv2.GaussianBlur(a,(0,0),3).max(2)>70)&(a.min(2)<252)|((Y>678+4.06*583*K)&(X>432+4.06*85*K)&(X<432+4.06*400*K)))
kes('cherie-coffee',106,(328,835),3.46,[(-1,D([(589,302),(588,400),(580,500),(577,540)],500,0)),(1,D([(843,300),(846,400),(862,480),(882,535)],500,0))])

from kagit import al,J
S=[k for k in J if k.startswith('sakura-flow')][0];f,a=ac('sakura-flow',102);o=al(S,2)[...,:3];m=np.zeros(a.shape[:2],np.uint8)
cv2.fillPoly(m,[np.int32([(x+600,y+800) for x,y in((152,140),(132,190),(121,250),(116,380),(113,470),(112,540),(118,620),(128,700),(138,765),(150,810),(164,860),(180,905),(260,905),(300,140))])],1);M=cv2.GaussianBlur(np.float32(m),(0,0),1.3)[...,None]
Image.fromarray(np.uint8(a*(1-M)+o*M)).save(f);print(f)
