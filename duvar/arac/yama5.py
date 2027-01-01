# kesim(): 100 ve üstü numaralar giysi.py kesimidir, zemini tam beyaz
import figur,cv2,numpy as np
from scipy import ndimage as nd
_kes=figur.kesim;al=figur.al;bl=figur.bl
def kesim(s_,i,ol,es=14):
    if i<100:return _kes(s_,i,ol,es)
    a=al(s_,i)[...,:3].copy();f=cv2.morphologyEx(np.uint8((255-a.min(2).astype(int))>5),cv2.MORPH_CLOSE,np.ones((11,11),np.uint8));n,l,st,_=cv2.connectedComponentsWithStats(f);m=np.uint8(nd.binary_fill_holes(l==1+st[1:,4].argmax()))
    sz=(round(a.shape[1]*ol),round(a.shape[0]*ol));return cv2.resize(a,sz,interpolation=cv2.INTER_AREA if ol<1 else cv2.INTER_CUBIC),bl(cv2.resize(np.float32(m),sz),2)>.5
figur.kesim=kesim
