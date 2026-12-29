import sys;sys.path.insert(0,'.');sys.path.insert(0,'v4')
from j0 import *
a,m=jean(6);h,w=m.shape;s=2.0;P=lambda L:np.array([(int(x*s),int(y*s)) for x,y in L],np.int32)
b=cv2.GaussianBlur(a,(0,0),3);m[(b.min(2)>195)]=0
hol=cv2.fillPoly(np.zeros_like(m),[P([(306,146),(286,215),(247,384),(330,392),(330,146)]),P([(680,146),(716,146),(728,215),(762,382),(670,392)])],1);el=hol&(1-m);el=cv2.dilate(el,np.ones((9,9),np.uint8))&(hol)
base=np.median(a[int(h*.3):int(h*.34)][m[int(h*.3):int(h*.34)]>0],0);a2=a.copy();a2[el>0]=base;m=np.maximum(m,hol);m=np.uint8(cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)).astype('f4'),(0,0),4)>.5)
ys,xs=np.where(m);y0,y1,x0,x1=ys.min()-30,ys.max()+30,xs.min()-30,xs.max()+30;a2,m=a2[y0:y1,x0:x1],m[y0:y1,x0:x1];f=1.12;a2=cv2.resize(a2,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);m=np.uint8(cv2.resize(m.astype('f4'),(a2.shape[1],a2.shape[0]))>.5);h,w=m.shape;print(h,w)
W,H=2900,3750;z=Kagit(W,H,seed=17,pp=np.array([244,242,236],'f4')/255);mm=W/360
# kalıp kâğıdı ızgarası
G=np.ones((H,W,3),'f4')
for i in range(0,361,10):x=int(i*mm);G[:,x:x+(4 if i%50==0 else 2)]=np.array([.72,.83,.90]) if i%50==0 else np.array([.84,.91,.95])
for i in range(0,470,10):y=int(i*mm);G[y:y+(4 if i%50==0 else 2)]=np.array([.72,.83,.90]) if i%50==0 else np.array([.84,.91,.95])
z.C*=G
gx,gy=(W-w)//2-60,700
L=np.where(m>0,0,255).astype(np.uint8);R=[(62,84,112)];a3=a2.copy();n_=int(h*.62);a3[:n_]=np.median(a2[m>0],0);K=kalem(a3,m,L,4,tone=.9);K[n_-30:]*=0;K=np.maximum(K,kalem(a2*0+120,m,L,4,tone=.0));C=keceli(m,L,R,5);Y,X=np.mgrid[:h,:w].astype('f4');u=Y/h+.10*(X/w-.5)
def kenar(b_,sd):
    r=np.random.default_rng(sd);v=(X+Y*.42)/34;q=r.normal(0,1,3000)[np.floor(v).astype(int)%3000]*.016+gur(sd,(h,w),240)*.006;return np.clip((u-b_-q)*h/3,0,1)
c=kenar(.27,3);f_=kenar(.50,8);fm=cv2.GaussianBlur(cv2.erode(m,np.ones((13,13),np.uint8)).astype('f4'),(0,0),1.4)*f_
z.C[gy:gy+h,gx:gx+w]*=(1-m[...,None])+m[...,None]*(1/np.maximum(G[gy:gy+h,gx:gx+w],.5))**0
z.koy(K,1-(1-C)*c[...,None],gx,gy);z.F[gy:gy+h,gx:gx+w]=np.dstack([a2.astype('f4')/255,fm])
Q=lambda L_:[((x*2-x0)*f+gx,(y*2-y0)*f+gy) for x,y in L_]
for L_,kk in (([(300,172),(510,178),(718,170)],6),([(286,214),(395,226),(409,174)],6),([(286,221),(402,234),(416,176)],3),([(726,214),(606,228),(581,174)],6),([(726,221),(599,236),(574,176)],3),([(497,152),(499,240),(497,384)],6),([(541,176),(548,320),(498,334)],4),([(546,176),(556,326),(500,341)],3),([(312,182),(338,186),(366,184)],4),([(366,184),(364,200),(360,216)],4),([(405,146),(406,162),(406,178)],5),([(417,146),(418,162),(418,178)],5),([(568,146),(568,162),(568,178)],5),([(580,146),(580,162),(580,178)],5)):z.cizgi(Q(L_),kk,.9,tek=2)
bx,by=Q([(514,160)])[0];O=np.zeros((H,W),'f4');cv2.circle(O,(int(bx),int(by)),24,.9,6,cv2.LINE_AA);cv2.circle(O,(int(bx),int(by)),12,.7,4,cv2.LINE_AA);z.K=np.maximum(z.K,O)
z.yazi('balloon jean',130,110,270,rot=2,kal=700,koyu=1);z.cizgi([(140,410),(700,390),(1330,360)],6,.95,tek=2)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();z.logo(lg.crop(b_),2300,190,440)
z.yazi('beş cep',150,820,130,rot=3);z.cizgi([(470,890),(620,880),(gx+300,gy+230)],5,.85,ok=True)
z.yazi('bol\npaça',2560,2380,130,rot=-3);z.cizgi([(2600,2720),(2560,2850),(gx+w-20,gy+h*.86)],5,.85,ok=True)
z.yazi('hangi yıkama?',1750,540,140,rot=-2)
A,F_=z.bas();Image.fromarray(A).save('tex/k5.png');Image.fromarray(F_).save('tex/k5f.png')
# yıkama numuneleri
o=Image.new('RGB',(2000,1250),(120,120,120));o.paste(Image.fromarray(A).resize((967,1250)),(0,0))
for k,i in enumerate((10,0,5,6,12,9,8,11)):
    q=al(S,i);H_,W_=q.shape[:2];d=q[int(.60*H_):int(.60*H_)+165,int(.25*W_):int(.25*W_)+165];Image.fromarray(d).resize((1500,1500),Image.LANCZOS).save(f'tex/k5n{k}.png');o.paste(Image.fromarray(d),(980+(k%4)*250,100+(k//4)*300))
o.save('t5.jpg')
