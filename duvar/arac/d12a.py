import yama5
from ins import *
I=np.array(Image.open('px2/o8085940.jpg').convert('RGB'))[:5240].astype('f4')/255;H_,W_=I.shape[:2];q4=lambda P:[(x*4,y*4) for x,y in P]
yok=np.zeros((H_,W_),np.float32)
S=[k for k in J if k.startswith('arabic-art')][0]
A=np.ones((1500,1240,3),'f4');c=cizim(S,106,570,.40,renk=True);print(c.shape);yap(A,c,360,205);yaz_(A,'Arabic Art hoodie',70,40,118);yaz_(A,'sırtı nakış',70,800,80);logo_(A,960,80,215)
Q=q4([(404,424),(657,449),(658,776),(374,768)])
P=q4([(409,426),(655,451),(656,668),(575,668),(560,655),(530,665),(385,672)])
I=sayfa_(I,P,Q,A,yok,p=70)
# başkasının kapak yazıları: yalnız yazının olduğu yer silinir
def sil(I,b,es,k):
    x0,y0,x1,y1=[v*4 for v in b];r=np.uint8(I[y0:y1,x0:x1]*255);g=r.mean(2);z=cv2.medianBlur(np.uint8(g),101).astype('f4');m=np.uint8((np.abs(g-z)>es));m=cv2.dilate(m,np.ones((k,k)));o=cv2.inpaint(r,m,9,cv2.INPAINT_TELEA);n=np.random.default_rng(1).normal(0,1.6,r.shape[:2])[...,None];I[y0:y1,x0:x1]=np.where(m[...,None]>0,(o+n)/255,I[y0:y1,x0:x1]);return I
I=sil(I,(425,24,535,47),9,15);I=sil(I,(380,44,575,62),7,13);
x0,y0,x1,y1=1784,876,2030,956;r=np.uint8(I[y0-60:y1+60,x0-60:x1+60]*255);b=cv2.GaussianBlur(cv2.medianBlur(cv2.erode(r,np.ones((13,13))),61),(0,0),9)/255.;w=np.zeros(r.shape[:2],'f4');cv2.fillPoly(w,[np.int32([(56,62),(310,112),(302,140),(50,92)])],1);w=bl(cv2.dilate(w,np.ones((9,9))),5)[...,None];I[y0-60:y1+60,x0-60:x1+60]=I[y0-60:y1+60,x0-60:x1+60]*(1-w)+b*w
o=Image.fromarray(np.uint8(I.clip(0,1)*255+.5)).resize((2400,int(H_*2400/W_)),3);o=o.crop((0,0,2400,3000));o.save('d12a.png');o.resize((960,1200),3).save('p1.jpg');o.crop((800,0,1700,1800)).save('p2.jpg')
