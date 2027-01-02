from kagit import *
from scipy import ndimage as nd
L=[]
for s in ('geisha-nakisli','desert-nomad-nakisli-b','alone-sov','anatolia-rug'):
    S=next(k for k in J if k.startswith(s));a=al(S,0)[...,:3];d=np.uint8(a.max(2)<85)
    k=max(9,a.shape[1]//40)|1;m=cv2.morphologyEx(d,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))
    n,l,st,_=cv2.connectedComponentsWithStats(m);m=np.uint8(nd.binary_fill_holes(l==1+st[1:,4].argmax()))
    # renkli nakış dışa taşıyorsa ekle
    sat=np.uint8((a.max(2).astype(int)-a.min(2))>40);y0=np.where(m.any(1))[0][0];sat[:y0+int(.25*(a.shape[0]-y0))]=0
    m|=cv2.morphologyEx(sat&cv2.dilate(m,np.ones((k,k),np.uint8)),cv2.MORPH_OPEN,np.ones((3,3),np.uint8));m=np.uint8(nd.binary_fill_holes(m));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
    A=cv2.GaussianBlur(m.astype('f4'),(0,0),1)[...,None];o=np.uint8(a*A+255*(1-A));Image.fromarray(o).save(f'prodb/{S}-150.png');L.append(Image.fromarray(o).resize((500,int(500*o.shape[0]/o.shape[1]))));print(S,a.shape)
O=Image.new('RGB',(2020,max(q.height for q in L)),(200,60,60));[O.paste(q,(i*505,0)) for i,q in enumerate(L)];O.save('nk.jpg')
