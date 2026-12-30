import sys;sys.path.insert(0,'.')
from kagit import *
S='leopar-desenli-premium-oversize-dugmeli-ceket'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3800,1650;z=Kagit(W,H,seed=551);w,h=840,1050
for j,(i,cx,cy,g) in enumerate(((0,.50,.53,.92),(0,.50,.52,.46),(2,.50,.53,.92),(2,.50,.52,.46))):
    a=al(S,i);H0,W0=a.shape[:2];cw=W0*g;ch=cw*h/w;x0=int(np.clip(cx*W0-cw/2,0,W0-cw));y0=int(np.clip(cy*H0-ch/2,0,max(0,H0-ch)));c=cv2.resize(a[y0:int(y0+ch),x0:int(x0+cw)],(w,h),interpolation=cv2.INTER_LANCZOS4);px,py=130+j*900,460
    z.F[py:py+h,px:px+w]=np.dstack([c/255.,np.ones((h,w),'f4')])
    for P in(((px-12,py-9),(px+w+15,py-11)),((px+w+11,py-14),(px+w+9,py+h+13)),((px+w+13,py+h+10),(px-14,py+h+12)),((px-10,py+h+15),(px-12,py-15))):z.cizgi(P,4,.8,tek=2)
z.yazi('ebru',150,65,235,rot=2,kal=700,koyu=1);z.cizgi([(160,345),(350,334),(580,324)],6,.95,tek=2);z.logo(lg,3230,150,430)
A,F_=z.bas();Image.fromarray(A).save('tex/k55.png');Image.fromarray(F_).save('tex/k55f.png')
# --- ebru: her damla öncekileri iter (tersten çözüm)
rng=np.random.default_rng(55);R_=2700,2200
def ebru(W,H,D,zemin):
    Y,X=np.mgrid[:H,:W].astype('f4');X=X.ravel();Y=Y.ravel();K=np.full(X.size,-1,'i2');ac=np.arange(X.size)
    for cx,cy,r,k in D[::-1]:
        dx=X-cx;dy=Y-cy;d2=dx*dx+dy*dy;ic=d2<r*r
        if ic.any():
            K[ac[ic]]=k;m=~ic;X,Y,ac,dx,dy,d2=X[m],Y[m],ac[m],dx[m],dy[m],d2[m]
        s=np.sqrt(1-r*r/np.maximum(d2,r*r+1e-3));X=cx+dx*s;Y=cy+dy*s
    return K.reshape(H,W)
R=np.random.default_rng(7);w,h=1350,1100;D=[]
P=[];
for _ in range(60000):
    p=R.uniform(-60,1),R.uniform(0,1);p=R.uniform(-120,w+120),R.uniform(-120,h+120)
    if all((p[0]-q[0])**2+(p[1]-q[1])**2>41**2 for q in P):P.append(p)
    if len(P)>1000:break
R.shuffle(P)
# renk: 0 siyah 1 lacivert 2 bordo 3 petrol 4 hardal 5 gri mavi 6 vizon
for x,y in P:
    r=R.uniform(13,20);a=R.uniform(0,6.28);D.append((x,y,r,0));D.append((x+R.normal(0,3),y+R.normal(0,3),r*.80,1))
    for t in range(R.integers(1,3)):D.append((x+r*.45*math.cos(a+t*2.4),y+r*.45*math.sin(a+t*2.4),r*R.uniform(.30,.52),int(R.choice([2,3,4,5,5,3,2]))))
for x,y,r,k in [d for d in D if d[3]==0]:
    if R.uniform()<.55:
        a=R.uniform(0,6.28);D.append((x+r*1.02*math.cos(a),y+r*1.02*math.sin(a),r*R.uniform(.22,.40),6))
for _ in range(200):D.append((R.uniform(0,w),R.uniform(0,h),R.uniform(4,8),6))
for _ in range(260):D.append((R.uniform(0,w),R.uniform(0,h),R.uniform(2,4.5),0))
s=1.7;K=ebru(int(w*s),int(h*s),[(x*s,y*s,r*s,k) for x,y,r,k in D],6)
C=np.array([(16,16,20),(24,33,58),(104,20,38),(38,84,92),(168,132,58),(102,118,146),(150,126,106)],'f4');zem=np.array((150,126,106),'f4')
im=np.where((K<0)[...,None],zem,C[K]);n=cv2.GaussianBlur(rng.normal(0,1,(int(h*s),int(w*s))).astype('f4'),(0,0),1.2);n2=cv2.GaussianBlur(rng.normal(0,1,(int(h*s),int(w*s))).astype('f4'),(0,0),26);im=im*(1+.10*n/n.std()*.5+.07*n2/n2.std())[...,None]
Image.fromarray(np.uint8(np.clip(cv2.GaussianBlur(im,(0,0),.8),0,255))).save('tex/k55e.png')
# --- dalgalı kâğıt: ince çizgiler, iç içe karelere doğru bükülmüş
w2,h2=1700,1300;Y,X=np.mgrid[:h2,:w2].astype('f4')
u=X/190;v=Y/190;u1=u+.30*np.sin(v*1.9+.6)+.14*np.sin(v*4.3+u*1.1);v1=v+.30*np.sin(u*2.1+1.2)+.12*np.sin(u*4.7+v*.9)
q=lambda t:np.abs(((t+1)%2)-1);a,b=q(u1),q(v1);t=np.maximum(a,b)*8.6+.5*np.sin((u1+v1)*2.2);f=t%1;i=np.floor(t).astype(int);L=np.array([(14,13,15),(205,198,190),(30,24,32),(96,62,66),(16,15,17),(150,140,140),(22,20,26)],'f4')[(i*3)%7]
ba=np.array((17,16,19),'f4');k=np.clip((.25-np.abs(f-.5))/.09,0,1)[...,None]*(.55+.45*np.sin(u*9+v*7)[...,None]**2);g=ba*(1-k)+L*k
n=cv2.GaussianBlur(rng.normal(0,1,(h2,w2)).astype('f4'),(0,0),1.1);g=g*(1+.06*n/n.std())[...,None];M=60;g[:M]=g[-M:]=(238,234,226);g[:,:M]=g[:,-M:]=(238,234,226)
Image.fromarray(np.uint8(np.clip(g,0,255))).save('tex/k55d.png')
O=Image.new('RGB',(2000,1330));O.paste(Image.fromarray(A).resize((1100,478)),(0,0));O.paste(Image.open('tex/k55e.png').resize((1020,831)),(0,485));O.paste(Image.open('tex/k55d.png').resize((960,734)),(1030,485));O.save('t6.jpg')
