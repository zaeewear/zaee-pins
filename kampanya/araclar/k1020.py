from k44 import *
from k60 import g as yg
def bere():
    I=cv2.imread('u1020/src/01.webp')[:,:,::-1].astype('f4')/255
    b=(I.min(2)<.9).astype('u1');b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((25,25)));cs,_=cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k=max(cs,key=cv2.contourArea);m=np.zeros(b.shape,'u1');cv2.drawContours(m,[k],-1,255,-1);m=cv2.erode(m,np.ones((5,5)));m=cv2.GaussianBlur(m.astype('f4')/255,(0,0),1.5)
    x,y,w,h=cv2.boundingRect(k);s=1360/w;T=np.array([[s,0,1000-(x+w/2)*s],[0,s,1560-(y+h/2)*s]],'f4')
    A=np.maximum(cv2.warpAffine(I**2.2,T,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0)*1.12;m=np.clip(cv2.warpAffine(m,T,(W,H)),0,1)
    ton=(188,150,146);t=(np.array(ton)/255.)**2.2;Y,X=np.mgrid[0:1:H*1j,0:1:W*1j].astype('f4');r=np.random.default_rng(5);ik=1.1-.3*np.hypot((X-.62)*.9,(Y-.38)*.8)+.016*cv2.GaussianBlur(r.normal(0,1,(H,W)).astype('f4'),(0,0),1.3);B=ik[...,None]*t
    G=Image.new('L',(W,H),0);yg(ImageDraw.Draw(G),G);gr=(np.asarray(G).astype('f4')/255)[...,None];B=B*(1-gr*(1-.9**2.2))
    sh=cv2.warpAffine(m,np.array([[1,0,-60],[0,1,70]],'f4'),(W,H));sh=.6*cv2.GaussianBlur(sh,(0,0),34)+.4*cv2.GaussianBlur(m,(0,0),18);B=B*(1-.5*sh[...,None])
    m=m[...,None];O=netles(np.clip(A*m+B*(1-m),0,1)**(1/2.2))
    bitir(Image.fromarray((O*255+.5).astype('u1')),dict(ton=ton,detay='1020/01',kirp=(.36,.36,.36),baslik=basl('Unbounded','Star Premium',['Beanie'],1120,150,[800],[600],96),beden='Unisex',**N('Yıldızı örgüde','Premium triko, yumuşak doku. Önünde yıldız grafiği ve ZAEE logosu.')),np.ones(3),'k44/1020-star-beanie_siyah.jpg')
bere()
