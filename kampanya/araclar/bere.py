"""1020 Star Premium Beanie: bere, karli zirvelerin ardindan dogan ay gibi. python3 bere.py <renk> ..."""
import sys
from seri31 import *
Q={'bordo':('00','First Snow','BURGUNDY',(214,150,150),(248,222,206),(92,20,34)),'siyah':('01','Black Ice','BLACK',(120,134,152),(222,228,232),(24,28,36)),'lacivert':('02','Cold Front','NAVY',(120,164,210),(232,238,240),(20,34,74)),
'pembe':('03','Après Ski','PINK',(118,190,214),(250,226,226),(150,30,92)),'siyah-tasli':('04','Night Run','BLACK / RHINESTONE',(66,70,112),(186,178,204),(18,18,34)),'tasli':('05','Red Peak','BURGUNDY / RHINESTONE',(228,140,96),(252,222,184),(84,22,26)),
'pembe-02':('06','Snow Candy','PINK 02',(176,150,214),(252,220,232),(112,34,104)),'vintage-lacivert':('07','High Altitude','VINTAGE NAVY',(206,176,132),(240,228,206),(24,32,62))}
def ridge(seed,base,amp):
    R=np.random.default_rng(seed);x=np.linspace(0,1,W);p=np.zeros(W)
    for o in range(1,8): n=2**o+1;p+=np.interp(x,np.linspace(0,1,n),R.uniform(-1,1,n))/1.75**o
    return (base-amp*p)*S
def bere(n):
    f,t,s,c0,c1,c2=Q[n];v=np.linspace(0,1,H)[:,None,None]**.8;C=((np.array(c0,'f4')*(1-v)+np.array(c1,'f4')*v)/255*np.ones((1,W,1),'f4')).astype('f4')
    I=np.asarray(Image.open(f'u1020/src/{f}.webp').convert('RGB'));m=(I.min(2)<236).astype('u1');_,lb,st,_=cv2.connectedComponentsWithStats(m);j=1+np.argmax(st[1:,4]);x,y,w,h=st[j][:4];z=(lb==j).astype('u1');cn,_=cv2.findContours(z,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);z[:]=0;cv2.drawContours(z,cn,-1,1,-1);z=cv2.GaussianBlur(cv2.erode(z.astype('f4'),np.ones((3,3))),(0,0),.8)
    ww=800*S;hh=int(h*ww/w);i=cv2.resize(I[y:y+h,x:x+w].astype('f4')/255,(ww,hh),interpolation=cv2.INTER_LANCZOS4);a=cv2.resize(z[y:y+h,x:x+w],(ww,hh));X=140*S;Y=250*S;A=np.zeros((H,W),'f4');A[Y:Y+hh,X:X+ww]=a
    C=np.clip(C+cv2.GaussianBlur(A,(0,0),60*S)[...,None]*.16,0,1);C=C*(1-.30*cv2.GaussianBlur(np.roll(A,20*S,0),(0,0),24*S))[...,None];B=C.copy();B[Y:Y+hh,X:X+ww]=i;C=C*(1-A[...,None])+np.clip(B,0,1)*A[...,None]
    R=np.random.default_rng(4);c2=np.array(c2,'f4')/255
    for q,(b,am) in enumerate(((1098,66),(1150,70),(1214,52))):
        r=ridge(q+11,b,am);g=np.clip(yy-r[None],0,1);d=(yy-r[None])/S;col=c2*(.55+.45*q/2)+np.array(c1,'f4')/255*(.45-.45*q/2);C=ink(C,g,col*255)
        lo,hi=r.min(),r.max();xn=np.arange(W)/S;z=np.abs(((xn/(38+9*q))%1)-.5)*2;z2=np.abs(((xn/(97-14*q)+.3)%1)-.5)*2
        line=lo+(hi-lo)*.30+(z*22+z2*30-20)*S+(r-lo)*.42;snow=g*np.clip(line[None]-yy,0,1);C=ink(C,snow*.94,(250,250,252))
    for _ in range(170):
        px,py,rr=R.uniform(0,W),R.uniform(0,H*.86),R.uniform(1.2,4.6)*S;y0,y1,x0,x1=int(max(0,py-20*S)),int(py+20*S),int(max(0,px-20*S)),int(px+20*S);d=np.hypot(xx[y0:y1,x0:x1]-px,yy[y0:y1,x0:x1]-py);k=(np.clip((rr-d)/rr*2,0,1)*.85)[...,None];C[y0:y1,x0:x1]=C[y0:y1,x0:x1]*(1-k)+k
    ft=fit('Shrikhand.ttf',t,900*S);ft=font('Shrikhand.ttf',min(ft.size,150*S));C=ink(C,mask(lambda d:d.text((W/2,212*S),t,font=ft,fill=255,anchor='ms')),L if n=='siyah-tasli' else c2*255).astype('f4')
    finish(C,f'bere-{n}',lambda im:lines(im,'STAR PREMIUM BEANIE',s,L if n=='siyah-tasli' else tuple(int(v*255) for v in c2),L,0))
if __name__=='__main__':
    for a in sys.argv[1:]: bere(a)
