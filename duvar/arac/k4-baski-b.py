import sys;sys.path.insert(0,'.')
from kagit import *
q=np.load('v4/k4.npz');c=q['c'];M=q['M'];h,w=M.shape;M[:,:int(w*.05)]=0
mn=cv2.GaussianBlur(c,(0,0),1.2).min(2).astype('f4');A=np.clip((186-mn)/36,0,1);g=cv2.dilate(M,np.ones((25,25),np.uint8));g[:int(h*.05)]=0;g[int(h*.99):]=0;A*=g
cb=cv2.GaussianBlur(c,(0,0),1.2).astype('f4');pem=np.clip((cb[...,0]-cb[...,1]-22)/30,0,1);yb=int(h*.84);A[yb:]=np.maximum(np.clip((165-mn[yb:])/80,0,1),pem[yb:])*g[yb:]
# --- tişört kumaşı: ince örgü, etek dikişi ; 9000 px/m
PM=8200;W,H=int(.50*PM),int(.66*PM);r=np.random.default_rng(4)
yy,xx=np.mgrid[:H,:W].astype('f4');rib=np.sin(xx*2*np.pi/7.5+np.sin(yy*2*np.pi/8)*.9);C=np.full((H,W),.905,'f4')+rib*.012+cv2.GaussianBlur(r.normal(0,1,(H,W)).astype('f4'),(0,0),sigmaX=1,sigmaY=5)*.05;hg=128+rib*20
def dikis(y,mm=.0028):
    for x in range(0,W,int(mm*PM*1.25)):cv2.line(hg,(x,y),(x+int(mm*PM),y),190,5,cv2.LINE_AA);cv2.line(C,(x,y),(x+int(mm*PM),y),.95,4,cv2.LINE_AA);cv2.line(C,(x+int(mm*PM),y),(x+int(mm*PM*1.25),y),.70,4,cv2.LINE_AA)
for k in(.020,.0255):dikis(H-int(k*PM))
C[H-int(.0275*PM):H-int(.0268*PM)]*=.93
im=np.uint8(np.clip(np.dstack([C*1.0,C*.995,C*.98]),0,1)*255);F_=np.zeros((H,W,4),np.uint8)
s=.405*PM/h;c2=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);A2=cv2.resize(A,(c2.shape[1],c2.shape[0]),interpolation=cv2.INTER_AREA);x=int(W*.5-c2.shape[1]/2-.028*PM);y=int(H-.050*PM-c2.shape[0]);F_[y:y+c2.shape[0],x:x+c2.shape[1]]=np.dstack([c2,np.uint8(A2*255)])
a=F_[...,3:].astype('f4')/255;T=np.uint8(im*(1-a)+F_[...,:3]*a);Image.fromarray(T).save('tex/k4.png');Image.fromarray(F_).save('tex/k4f.png');hg+=a[...,0]*22;Image.fromarray(np.uint8(hg.clip(0,255))).save('tex/k4h.png')
# --- elek: emülsiyon + açık desen (siyah katın kalıbı)
D=np.uint8(c.max(2)<112)*M;P2=6000;EW,EH=int(.30*P2),int(.46*P2);sd=.405*P2/h;D2=cv2.resize(D.astype('f4'),None,fx=sd,fy=sd,interpolation=cv2.INTER_AREA);S=np.zeros((EH,EW),'f4');ox,oy=(EW-D2.shape[1])//2,(EH-D2.shape[0])//2;S[oy:oy+D2.shape[0],ox:ox+D2.shape[1]]=D2
yy,xx=np.mgrid[:EH,:EW];mesh=((xx%6<2)|(yy%6<2)).astype('f4');n=gur(3,(EH,EW),60)*.03+gur(4,(EH,EW),3)*.015;em=np.array([.42,.50,.10])*(1+n[...,None]);ink=np.array([.055,.052,.055]);k=np.clip(gur(9,(EH,EW),45)*.22+.93,0,1)*S
rgb=em*(1-k[...,None])+ink*k[...,None];rgb=rgb*(1-.10*mesh[...,None]);Image.fromarray(np.uint8(np.dstack([rgb,np.full((EH,EW),.97)]).clip(0,1)*255)).save('tex/k4e.png')
# --- renk deneme kartı
P=Kagit(1100,1500,seed=5);P.yazi('06 baskı',90,70,230,rot=2,kal=700,koyu=1)
for i,(cc,ad) in enumerate([((232,92,146),'pembe'),((200,28,62),'kırmızı'),((28,27,29),'siyah')]):P.boya(110,430+i*330,420,210,cc,seed=i+2);P.yazi(ad,610,470+i*330,150,rot=(1,-1,1)[i],koyu=1)
Image.fromarray(P.bas()[0]).save('tex/k4p.png')
Z=Image.new('RGB',(1900,1100));Z.paste(Image.fromarray(T).resize((833,1100)),(0,0));Z.paste(Image.open('tex/k4e.png').convert('RGB').resize((717,1100)),(840,0));Z.save('t5.jpg')
