import sys;sys.path.insert(0,'.')
from kagit import *
S='sakura-flow-premium-embroidered-zip-hoodie'
a=al(S,8)[250:2900,600:3500].copy();h,w=a.shape[:2];k=w/1090
P=np.int32(np.array([(240,85),(352,45),(420,45),(700,150),(890,255),(1015,390),(1035,520),(1000,700),(850,950),(100,950),(30,800),(45,585),(115,420)])*k);pl=np.zeros((h,w),'u1');cv2.fillPoly(pl,[P],1)
b=cv2.GaussianBlur(a,(0,0),3).astype('f4');m=np.uint8((b.max(2)>74)&(pl>0));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(25,25)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9)));n,l,st,_=cv2.connectedComponentsWithStats(m);kb=np.zeros_like(pl);cv2.polylines(kb,[P],True,1,9);dg=set(np.unique(l[kb>0]));m=np.isin(l,[i for i in range(1,n) if st[i,4]>9000]).astype('u1')
ys,xs=np.where(m);e=30;y0,y1,x0,x1=ys.min()-e,ys.max()+e,xs.min()-e,xs.max()+e;y0=max(0,y0);x0=max(0,x0);a=a[y0:y1,x0:x1];m=m[y0:y1,x0:x1];print(a.shape)
# kapüşon kenarındaki parlama: çiçeklerin üstünden geçen çizgiyle ayrılır
C_=(np.array([(560,200),(620,312),(720,378),(800,413),(822,430),(845,434),(872,462),(930,510),(1000,590),(1100,600),(1100,0),(560,0)])*3000/1100-np.array([250,640]))*2621/2500;kk=np.zeros_like(m);cv2.fillPoly(kk,[np.int32(C_)],1);m[kk>0]=0;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(15,15)));n,l,st,_=cv2.connectedComponentsWithStats(m);m=np.isin(l,[i for i in range(1,n) if st[i,4]>6000]).astype('u1')
w=2620;h=round(a.shape[0]*w/a.shape[1]);a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA);m=np.uint8(cv2.resize(m.astype('f4'),(w,h))>.5)
W,H=3000,3020;z=KaraKagit(W,H,seed=19);L,R=bolge(a,m,5);print(R,h)
z.gecis(a,m,L,R,(W-w)//2+10,560,b1=.17,b2=.30,eg_=.18,seed=4,taban=.10)
z.yazi('koi & sakura',170,110,280,rot=2,kal=700,koyu=1);z.cizgi([(180,430),(700,415),(1330,380)],6,.95,tek=2)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();z.logo(lg.crop(b_),2330,200,460)
A,F_=z.bas();Image.fromarray(A).save('tex/k19.png');Image.fromarray(F_).save('tex/k19f.png');Image.fromarray(A).resize((1100,1210)).save('t5.jpg')
