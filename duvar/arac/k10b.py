import sys;sys.path.insert(0,'.')
from kagit import *
from kes6 import kes
S='zaee-star-premium-oversize-triko-kazak';bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s);R=1.38;W=1800;H=int(W*R)
def foto(i,n,dy=.5,z=1.):
    a=al(S,i)[...,:3];h,w=a.shape[:2];cw=w/z;ch=cw*R
    if ch>h:ch=h;cw=h/R
    x=(w-cw)/2;y=(h-ch)*dy;q=Image.fromarray(a[int(y):int(y+ch),int(x):int(x+cw)]).resize((W,H),Image.LANCZOS);q.convert('RGBA').save(f'tex/{n}.png');return q
A=foto(5,'a101',.02,1.19);C=foto(4,'a103',0,1.0)
# orta: aynı çekimin karakalemi
kes(S,4,1.40,0,1,'m91',[[(.30,.33),(.70,.33),(.70,.66),(.28,.66)]]);z=np.load('m91.npz');F=z['F'];M=z['A'].astype('f4')/255;k=1500/F.shape[1];F=al(S,4)[...,:3][:F.shape[0]];F=cv2.resize(F,None,fx=k,fy=k,interpolation=3);M=cv2.resize(M,None,fx=k,fy=k,interpolation=3);h,w=M.shape
G=cv2.cvtColor(F,cv2.COLOR_RGB2GRAY).astype('f4')/255;Y,X=np.mgrid[:h,:w].astype('f4');sat=F.max(2).astype('f4')-F.min(2);ten=bl(np.float32((sat>28)&(F.max(2)>75)),2)>.5
sac=(Y<.21*h)&(M>.5)&~ten&(G<.45);g=np.float32((M>.5)&(~ten)&(~sac))
def yol(aci,uz,ince,sd):
    n=np.random.default_rng(sd).normal(0,1,(h+300,w+300)).astype('f4');n=cv2.GaussianBlur(n,(0,0),sigmaX=ince,sigmaY=uz);Q=cv2.getRotationMatrix2D((n.shape[1]/2,n.shape[0]/2),aci,1);n=cv2.warpAffine(n,Q,(n.shape[1],n.shape[0]),borderMode=cv2.BORDER_REFLECT)[150:150+h,150:150+w];return n/n.std()
n1,n2,tn=yol(-38,20,1.3,1),yol(24,16,1.2,2),gur(3,(h,w),1.1);dok=lambda t:np.clip(t*(1+.34*(.6*n1+.25*n2+.42*tn))+.04*n1*(t>.04),0,1)
yazi=bl(np.float32((G>.38)&(g>0)&(sat<30)),.8);kum=g*(yazi<.25);wm=lambda x,s:bl(x*kum,s)/(bl(kum,s)+1e-3)
lo=np.log(wm(G,2.2)+.03);b=wm(lo,8)-wm(lo,130);b/=np.std(b[kum>0]);b2=wm(lo,24)-wm(lo,260);b2/=np.std(b2[kum>0]);t=np.clip(.44-.13*np.clip(b,-2.2,2.2)-.09*np.clip(b2,-2,2),.12,.92)*(1-yazi)
I=dok(t*g);I=np.where(ten&(M>.4),dok(np.clip((.74-G)*.75,.02,.6)),I);I=np.where(sac,np.clip(dok(np.clip(1.02-G*1.7,.25,.95)),0,1),I);I*=np.clip(M*1.6-.3,0,1)
c=0
for s_ in(1.6,3.2):c=np.maximum(c,np.clip((bl(G,s_*1.7)-bl(G,s_))*np.where(ten,16,9)-.05,0,1))
ke=bl(np.abs(cv2.Sobel(bl(np.float32(M>.5),1.5),cv2.CV_32F,1,0))+np.abs(cv2.Sobel(bl(np.float32(M>.5),1.5),cv2.CV_32F,0,1)),1.2);ke=np.clip(ke/ke.max()*1.5,0,1);yk=cv2.morphologyEx(np.float32(yazi>.5),cv2.MORPH_GRADIENT,np.ones((3,3)));yk=bl(yk,.9)*g
I=1-(1-I)*(1-c*.75*(M>.3))*(1-ke*.85)*(1-np.clip(yk*.9,0,1));al_=np.clip((h*.93-Y+40*n1)/(h*.10),0,1);I*=al_
P=np.zeros((H,W),'f4');y0=int(H*.10);x0=(W-w)//2;hh=min(h,H-y0);P[y0:y0+hh,x0:x0+w]=I[:hh]
im=Image.new('L',(W*2,H*2),0);d=ImageDraw.Draw(im);fo=ImageFont.truetype('fonts/Caveat.ttf',156);fo.set_variation_by_axes([480]);at=lambda u,v:(x0+u*w,y0+v*h)
def ok_(A,B,sd):
    A,B=np.array(A,'f4')*2,np.array(B,'f4')*2;n=np.array([-(B-A)[1],(B-A)[0]])*.10;p=[A*(1-u)**2+2*((A+B)/2+n)*u*(1-u)+B*u*u for u in np.linspace(0,1,40)];d.line([tuple(q) for q in p],fill=215,width=6,joint='curve');e=p[-1]-p[-4];e/=np.linalg.norm(e);m=np.array([-e[1],e[0]])
    for s in(-1,1):d.line([tuple(B),tuple(B-e*34+m*s*16)],fill=215,width=6)
def y(t,x,yy,a='lm'):
    for i,s in enumerate(t.split('\n')):d.text((x*2,(yy+i*72)*2),s,font=fo,fill=225,anchor=a)
y('bisiklet yaka',1290,480);ok_((1280,510),at(.56,.262),1);y('düşük omuz',90,700);ok_((330,730),at(.215,.385),2);y('örgüden\nSTAR deseni',1420,760);ok_((1410,870),(1212,1048),3);y('kalın triko',90,1990);ok_((280,1950),at(.20,.66),4);y('ribana bel',1430,2170);ok_((1420,2160),at(.72,.80),5)
P=np.maximum(P,np.array(im.resize((W,H),3)).astype('f4')/255*np.clip(.9+.12*gur(8,(H,W),1.4),0,1))
pg=np.array([.972,.970,.965],'f4')*(1+gur(5,(H,W),1.1)*.005)[...,None]*(1-P[...,None]*.9)+.10*P[...,None]*.9;B=Image.fromarray(np.uint8(pg.clip(0,1)*255));B.convert('RGBA').save('tex/a102.png')
O=Image.new('RGB',(1840,840));[O.paste(q.convert('RGB').resize((600,828),3),(j*612,0)) for j,q in enumerate((A,B,C))];O.save('t8.jpg',quality=93)
