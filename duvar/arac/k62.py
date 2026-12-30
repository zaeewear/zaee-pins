import sys;sys.path.insert(0,'.')
from kagit import *
S='starline-oversize-tas-islemeli-tisort'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1650;z=Kagit(W,H,seed=621);w,h=840,1050
for j,(i,cx,cy,g) in enumerate(((0,.50,.50,.92),(6,.50,.45,.80),(5,.50,.50,.92),(3,.50,.50,.92))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_LANCZOS4);px,py=130+j*900,460
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('yakma',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(420,334),(690,324)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k62.png');Image.fromarray(F_).save('tex/k62f.png')
Image.fromarray(A).resize((1100,478)).save('t6.jpg')


W,H=3400,2380;MX=.1445;MY=MX*H/W  # yarı ölçü (m)
rng=np.random.default_rng(62);yy,xx=np.mgrid[:H,:W].astype('f4');X=(xx/W-.5)*2*MX;Y=(.5-yy/H)*2*MY
nz=lambda s,k:cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(H//s+2,W//s+2)).astype('f4'),(0,0),k),(W,H))*k*3.5
ld=2.45/1500*1500/1330*.0 ;OL=.226/1332   # m / çizim pikseli
def P(L):return [(int(round(((x-741)*OL/MX/2+.5)*W*16)),int(round((.5+(y-378)*OL/MY/2)*H*16))) for x,y in L]
DIS=[(80,197),(200,183),(330,178),(464,178),(461,218),(490,203),(600,200),(690,60),(697,205),(900,184),(1070,179),(1250,185),(1357,197),(1215,295),(1213,362),(1303,328),(1285,390),(1405,392),(1250,468),(1305,555),(1213,478),(1191,695),(1172,487),(1095,560),(950,412),(846,570),(712,440),(725,675),(608,472),(420,474),(250,490),(320,605),(215,520),(168,635),(188,518),(123,547),(178,482),(75,430),(190,425),(165,348),(228,418),(345,285),(243,300)]
IC=[[(1215,362),(1195,255),(1168,400),(1095,560)],[(692,205),(712,440)],[(960,185),(950,412)],[(490,203),(340,410),(452,407)],[(490,322),(445,325),(455,472)],[(442,180),(445,262)]]
st=[(567+(60 if k%2==0 else 27)*np.sin(k*np.pi/5),303-(60 if k%2==0 else 27)*np.cos(k*np.pi/5)) for k in range(10)]
DO=[st,[(522,383),(622,383),(622,412),(522,412)],[(773,277),(873,277),(873,308),(773,308)],[(1027,272),(1128,272),(1128,303),(1027,303)],[(780,360),(952,358),(952,388),(885,394),(835,452),(780,418)],[(1033,350),(1170,358),(1164,386),(1140,394),(1087,440),(1033,405)]]
def ciz(w):
    m=np.zeros((H,W),'u1');t=max(1,int(w*OL/MX/2*W))
    cv2.polylines(m,[np.int32(P(DIS))],True,255,t,cv2.LINE_AA,4)
    for L in IC:cv2.polylines(m,[np.int32(P(L))],False,255,t,cv2.LINE_AA,4)
    return m.astype('f4')/255
def dol(L,a=1):
    m=np.zeros((H,W),'u1')
    for q in L:cv2.fillPoly(m,[np.int32(P(q))],255,cv2.LINE_AA,4)
    return m.astype('f4')/255
hat=ciz(15);blok=dol(DO);govde=dol([DIS]);kal=np.maximum(ciz(2.2),cv2.morphologyEx(np.uint8(blok*255),cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4')/255)
# --- odun
th=np.arctan2(Y/.094,X/.137);f=1+.016*np.sin(2*th+.7)+.014*np.sin(3*th+2)+.009*np.sin(5*th+1)+.004*np.sin(11*th)
q=np.hypot((X-.012*(1-np.hypot(X/.137,Y/.094)).clip(0,1))/.137,(Y+.008*(1-np.hypot(X/.137,Y/.094)).clip(0,1))/.094)/f
u=q**.9*34+nz(32,9)*.35+nz(8,10)*.10;fr=u-np.floor(u);hl=fr**3.2;hl=np.where(fr>.94,hl*(1-fr)/.06,hl);kali=.55+.45*np.sin(np.floor(u)*2.4)
od=np.array((222,190,146),'f4')*np.ones((H,W,1),'f4');od-=np.array((44,54,58),'f4')*(hl*kali)[...,None];od-=np.array((26,34,38),'f4')*np.clip(1-q/.42,0,1)[...,None]**.7
isin=cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(60,2600)).astype('f4'),(0,0),sigmaX=1.1,sigmaY=5),(2600,900));iy=np.clip(q*880,0,899).astype('f4');ix=((th+np.pi)/(2*np.pi)*2599).astype('f4');od+=(cv2.remap(isin,ix,iy,cv2.INTER_LINEAR)*22)[...,None]*np.array((1,1.1,1.2),'f4');od+=(nz(16,10)*6+rng.normal(0,2.4,(H,W)))[...,None]
def cat(t0,q0,w):
    d=(np.mod(th-t0+.005*np.sin(q*21)+.010*nz(32,3)*.3+np.pi,2*np.pi)-np.pi)*q*.11;return np.clip(1-abs(d)/(w*np.clip((q-q0)/(1-q0),0,1)+1e-7),0,1)*(q>q0)
ct=np.maximum(np.clip(cat(-2.25,.70,.0011)*2,0,1),np.clip(cat(.52,.86,.0006)*2,0,1));oz=np.clip(1-np.hypot(X-.010,Y+.007)/.0016,0,1)
# --- yakma: sağ yıldız henüz kalemle
sn=(X-.0725)/.0018+nz(8,10)*.25;ykl=np.clip(.5-sn,0,1);D=cv2.distanceTransform(np.uint8(hat<.5),cv2.DIST_L2,5)*(2*MX/W)
vur=nz(4,3)*.10+nz(16,8)*.10;ton=1-.10*hl
ic=(.62*np.exp(-D/.0021)+.10)*govde*(1-blok);nok=(.5+.5*nz(4,1.6)*.9)
ys=np.clip(.5-(X-.0735)/.004+nz(16,8)*.15,0,1)
B=np.maximum.reduce([hat*(.93+vur*.5),blok*(.76+vur*.9+.10*np.sin(xx*.55+yy*.32))*np.clip(ys*1.15,0,1),ys*ic*(1+vur*2.2)*(.72+.5*np.clip(nok,0,1)),.30*np.exp(-D/.0011)*(1-govde)])*ton*ykl
B=np.clip(cv2.GaussianBlur(B,(0,0),1.2),0,1);is_=np.clip(cv2.GaussianBlur(np.float32(B>.5),(0,0),26)*.16,0,.2)*(q<.98)
def karis(B):
    ys=[0,.22,.5,.78,1];C=np.array([[1,1,1],[.80,.66,.50],[.50,.31,.18],[.23,.125,.07],[.095,.058,.04]]);return np.stack([np.interp(B,ys,C[:,i]) for i in range(3)],-1).astype('f4')
K=od*karis(np.maximum(B,is_));K*=(1-.55*kal*(1-ykl))[...,None]*np.array((.98,1,1.03),'f4')**(kal*(1-ykl))[...,None];K*=(1-.82*ct)[...,None];K*=(1-.6*oz)[...,None]
cv2.imwrite('tex/k62c.png',np.uint8(np.clip(K,0,255))[...,::-1]);yk=np.clip(150+40*B-28*hl*(1-B)-120*ct+rng.normal(0,3,(H,W))-75*cv2.GaussianBlur(B,(0,0),2),0,255);cv2.imwrite('tex/k62h.png',np.uint8(yk))
# --- deneme çubuğu
h2,w2=420,2200;y2,x2=np.mgrid[:h2,:w2].astype('f4');n2=lambda sx,sy:cv2.GaussianBlur(rng.normal(0,1,(h2,w2)).astype('f4'),(0,0),sigmaX=sx,sigmaY=sy)*np.sqrt(sx*sy)*3
da=np.array((206,170,122),'f4')*np.ones((h2,w2,1),'f4');u=y2/26+cv2.resize(n2(90,5)[:210,:1100]*.12,(w2,h2))*.5+1.5*np.sin(x2/760);fr=u-np.floor(u);da-=(fr**2.5*30)[...,None]*np.array((.8,1,1.05),'f4');da+=(n2(60,.8)*5)[...,None]
B2=np.zeros((h2,w2),'f4');sr=n2(3,3)*.06
for k in range(6):
    cx=180+k*250;m=((abs(x2-cx)<92)&(abs(y2-210)<92)).astype('f4');m=cv2.GaussianBlur(m,(0,0),3);t=(k+1)/6.3
    if k in(0,1,2,3):m=m*t
    elif k==4:m=m*(.25+.6*(np.sin((x2+y2)*.21)>.35))
    else:m=m*(.2+.68*np.maximum(np.sin((x2+y2)*.19)>.45,np.sin((x2-y2)*.19)>.45))
    B2=np.maximum(B2,m)
for k in range(5):
    m=np.zeros((h2,w2),'u1');pt=np.array([(1640+i*9,118+k*46+(14*np.sin(i*.35) if k%2 else 0)) for i in range(50)],'i4');cv2.polylines(m,[pt],False,255,3+k*3,cv2.LINE_AA);B2=np.maximum(B2,m/255.*(.6+.07*k))
B2=np.clip(cv2.GaussianBlur(B2*(1+sr*2),(0,0),1.4),0,1);da*=karis(np.maximum(B2,.12*cv2.GaussianBlur(B2,(0,0),16)));cv2.imwrite('tex/k62d.png',np.uint8(np.clip(da,0,255))[...,::-1]);cv2.imwrite('tex/k62e.png',np.uint8(np.clip(150-80*B2+n2(40,.8)*6,0,255)))
O=Image.new('RGB',(1800,1500));O.paste(Image.fromarray(np.uint8(np.clip(K,0,255))).resize((1800,1260),3),(0,0));O.paste(Image.fromarray(np.uint8(np.clip(da,0,255))).resize((1200,229)),(0,1265));O.save('t6.jpg')
