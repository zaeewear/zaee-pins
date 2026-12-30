import sys;sys.path.insert(0,'.')
from kagit import *
S='eclipse-baskili-ekstra-oversize-premium-tisort'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1650;z=Kagit(W,H,seed=601);w,h=840,1050
for j,(i,cx,cy,g) in enumerate(((0,.50,.50,.92),(5,.50,.62,.86),(4,.50,.50,.92),(7,.50,.50,.92))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_LANCZOS4);px,py=130+j*900,460
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('gravür',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(420,334),(700,324)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k60.png');Image.fromarray(F_).save('tex/k60f.png')
Image.fromarray(A).resize((1100,478)).save('t6.jpg')

a=al(S,5);H0,W0=a.shape[:2];ko=990/(.8*W0);X=lambda v:int(.1*W0+(v-1000)/ko);Y=lambda v:int(.5*H0+v/ko)
x0,y0,x1,y1=1226,72,1754,690;b=a[Y(y0):Y(y1),X(x0):X(x1)];g=cv2.cvtColor(b,cv2.COLOR_RGB2GRAY).astype('f4');sc_=2400/g.shape[1];g=cv2.resize(g,None,fx=sc_,fy=sc_,interpolation=cv2.INTER_CUBIC);h,w=g.shape
bg=cv2.erode(cv2.GaussianBlur(cv2.resize(g,(w//8,h//8)),(0,0),2),np.ones((41,41),'u1'));bg=cv2.resize(cv2.GaussianBlur(bg,(0,0),14),(w,h));tp=cv2.dilate(cv2.GaussianBlur(cv2.resize(g,(w//8,h//8),interpolation=cv2.INTER_AREA),(0,0),1.5),np.ones((41,41),'u1'));tp=cv2.resize(cv2.GaussianBlur(tp,(0,0),14),(w,h))
f=cv2.GaussianBlur(g,(0,0),2.2);n=(f-bg)/np.maximum(tp-bg,40)
px=lambda x,y:((x-x0)/(x1-x0)*w,(y-y0)/(y1-y0)*h)
et=np.zeros((h,w),'u1');cv2.fillPoly(et,[np.int32([px(*p) for p in((1200,40),(1780,40),(1780,606),(1700,640),(1620,662),(1540,668),(1450,668),(1380,656),(1300,638),(1200,612))])],1)
m=np.uint8((n>.52)&(et>0));nn,l,st,_=cv2.connectedComponentsWithStats(m);m=np.uint8(np.isin(l,np.flatnonzero(st[:,4]>500))&(l>0));print(h,w,m.mean())
np.save('tex/k60m.npy',m);O=Image.new('RGB',(1900,1250));O.paste(Image.fromarray(A).resize((850,369)),(0,0));O.paste(Image.fromarray(m*255).resize((int(1240*w/h),1240)),(855,0));O.save('t6.jpg')
# --- levha dokuları
m=m[:2716];h,w=m.shape;B=130;rng=np.random.default_rng(60);H2,W2=h+2*B,w+2*B;M=np.zeros((H2,W2),'f4');M[B:B+h,B:B+w]=m
yy,xx=np.mgrid[:H2,:W2].astype('f4');nz=lambda s,k:cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(H2//s+1,W2//s+1)).astype('f4'),(0,0),k),(W2,H2))*k*3.5
ic=np.zeros((H2,W2),'f4');ic[B-34:B+h+34,B-34:B+w+34]=1
# henüz kazınmamış köşe
sn=(xx/W2-.42)+(yy/H2-.62)*1.15+.022*nz(8,14);bit=np.clip((sn-.30)/.012,0,1)
q=nz(8,20)*3;hat=.5+.5*np.sin((xx*.60+yy*.80+q)*2*np.pi/15);hat2=.5+.5*np.sin((xx*.80-yy*.60)*2*np.pi/19+nz(8,20))
Ms=cv2.GaussianBlur(M,(0,0),1.6);zem=.10*np.clip((hat-.62)/.3,0,1)+.05*np.clip((hat2-.7)/.3,0,1)
yuk=np.where(ic>0,np.maximum(Ms,zem),1.);
# kenar gölgesi, kabartma içinde ince tarama
dt=cv2.distanceTransform(np.uint8(M>0),cv2.DIST_L2,5);tar=(.5+.5*np.sin((xx*.35-yy*.94+q)*2*np.pi/11))*np.clip(1-dt/26,0,1)*(nz(8,16)>0);yuk=np.where((ic>0)&(M>.5),yuk-.34*np.clip((tar-.55)/.3,0,1),yuk)
ko=cv2.morphologyEx(np.uint8(M>0),cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4');cerc=((np.abs(ic-cv2.erode(ic,np.ones((9,9),'u1'))))>0);yari=1-.75*cv2.GaussianBlur(np.maximum(ko,cerc),(0,0),1.)
yuk=yuk*(1-bit)+yari*bit
ciz=np.zeros((H2,W2),'f4')
for _ in range(260):
    x,y=rng.uniform(0,W2),rng.uniform(0,H2);t=rng.normal(.4,.5);l=rng.uniform(60,420);cv2.line(ciz,(int(x),int(y)),(int(x+l*np.cos(t)),int(y+l*np.sin(t))),float(rng.uniform(.1,.5)),1,cv2.LINE_AA)
lek=np.clip(nz(16,12)*.5+.5,0,1);top_=np.array((214,122,82),'f4')*(1-.20*lek[...,None])+np.array((-10,-4,14))*np.clip(nz(16,8),0,1)[...,None];dip=np.array((34,21,17),'f4')*(1+.35*nz(4,2)[...,None]*.4)
k_=np.clip(yuk,0,1)[...,None]**1.25;C_=dip*(1-k_)+top_*k_;C_=C_-(ciz*22)[...,None]
cv2.imwrite('tex/k60c.png',np.uint8(np.clip(C_,0,255))[...,::-1]);cv2.imwrite('tex/k60r.png',np.uint8(np.clip(155*(1-k_[...,0])+62+26*lek*k_[...,0]+ciz*70,0,255)))
np.save('tex/k60h.npy',cv2.resize(cv2.GaussianBlur(yuk.astype('f4'),(0,0),1.6),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA));O=Image.fromarray(np.uint8(np.clip(C_,0,255)));O.thumbnail((1150,1250));O.save('t6.jpg');print(W2,H2)
