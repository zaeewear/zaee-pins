import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='geisha-nakisli-ayarlanabilir-paca-baggy-esofman-alti'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=2500,3400;z=Kagit(W,H,seed=291);a=al(S,0);h0,w0=a.shape[:2];rng=np.random.default_rng(6)
v=cv2.GaussianBlur(a,(0,0),1).max(2);k=np.uint8(v<92);k[:155]=0;k[155:159,672:800]=1;k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax())
inv=np.uint8(k==0);n,l,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,0]>2 and st[i,1]>2 and st[i,0]+st[i,2]<w0-2 and st[i,1]+st[i,3]<h0-2:k[l==i]=1
ys,xs=np.where(k);e=16;y0,y1,x0,x1=ys.min()-e,ys.max()+e,xs.min()-e,xs.max()+e;a=a[y0:y1,x0:x1];k=k[y0:y1,x0:x1];
hh_,ww_=k.shape;q0=int(.30*hh_)
for A_ in(slice(0,ww_//2-6),slice(ww_//2+6,ww_)):
    al_=np.pad(k[q0:,A_],80);k[q0:,A_]=cv2.morphologyEx(al_,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(61,61)))[80:-80,80:-80]
k[:,:]=cv2.erode(k,np.ones((3,3)))
f=1640/a.shape[1];a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);h,w=a.shape[:2];m=np.uint8(cv2.GaussianBlur(cv2.resize(k.astype('f4'),(w,h)),(0,0),3)>.5);print(h,w)
Y,X=np.mgrid[:h,:w].astype('f4');st_=rng.normal(0,1,900);ust=np.clip((Y-150-st_[np.int32((X+Y*.30)/30)]*42+260*np.exp(-((X-.715*w)/190)**4))/3,0,1);px,py=(W-w)//2,450
fm=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')).astype('f4'),(0,0),1.5)*ust;z.F[py:py+h,px:px+w]=np.dstack([a/255.,fm])
kn=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((5,5),'u1')).astype('f4'),(0,0),1.1);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),45);j/=j.std();g=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),1.1);g/=g.std()
K=np.maximum(cv2.remap(kn,X+j*5+5,Y+j*3,1),cv2.remap(kn,X-j*4-3,Y+2,1)*.7);z.koy(np.clip(K*(.95+.25*g),0,1),None,px,py)
z.yazi('ipek yelpaze',130,90,230,rot=2,kal=700,koyu=1);z.cizgi([(140,370),(600,358),(1010,338)],6,.95,tek=2);z.logo(lg,2010,170,370)
A,F_=z.bas();Image.fromarray(A).save('tex/k29.png');Image.fromarray(F_).save('tex/k29f.png')

# yelpaze yaprağı: desen ipeğe işlenmiş gibi, düzlemde yerleştirilir
N=4000;PP=N/.56;cy=.262   # metre başına piksel; mil noktası (0,0)
T=np.zeros((int(.285*PP),N,3),'f4')
r=np.random.default_rng(4);g=r.normal(0,1,T.shape[:2]).astype('f4');T+=15;T+=(cv2.GaussianBlur(g,(0,0),.7,sigmaY=6)*3+cv2.GaussianBlur(g,(0,0),6,sigmaY=.7)*4)[...,None]
q=al(S,0)
def ekle(kut,yuk,x,y,rot,ayna=False,mask=None):
    c=q[kut[1]:kut[3],kut[0]:kut[2]].astype('f4');bg=c.min(2)>205;lb,l2=cv2.connectedComponents(np.uint8(bg));st=np.bincount(l2.ravel())
    for i in range(1,lb):
        if st[i]>1500:c[cv2.dilate(np.uint8(l2==i),np.ones((9,9),'u1'))>0]=0
    al__=np.clip((c.max(2)-46)/40,0,1);kn_=np.minimum(np.minimum(*np.ogrid[:c.shape[0],:c.shape[1]][::1]),np.minimum((c.shape[0]-1-np.arange(c.shape[0]))[:,None],(c.shape[1]-1-np.arange(c.shape[1]))[None]));al__*=np.clip(kn_/8,0,1)
    if mask is not None:al__*=mask(*np.mgrid[:c.shape[0],:c.shape[1]].astype('f4'))
    if yuk<.05:
        n_,l_,s_,_c=cv2.connectedComponentsWithStats(cv2.dilate(np.uint8(al__>.2),np.ones((5,5),'u1')));al__*=l_==1+s_[1:,4].argmax()
    if ayna:c=c[:,::-1];al__=al__[:,::-1]
    sf=yuk*PP/c.shape[0];M=cv2.getRotationMatrix2D((c.shape[1]/2,c.shape[0]/2),rot,sf);M[0,2]+=N/2+x*PP-c.shape[1]/2;M[1,2]+=(T.shape[0]-.012*PP-y*PP)-c.shape[0]/2
    C=cv2.warpAffine(np.ascontiguousarray(c),M,(N,T.shape[0]),flags=cv2.INTER_CUBIC);A2=cv2.warpAffine(np.ascontiguousarray(al__),M,(N,T.shape[0]))[...,None];T[:]=T*(1-A2)+C.clip(0,255)*A2
G=(570,150,910,830)
K_=(166,1036,512,1362)
ekle(K_,.128,-.128,.126,44);ekle(K_,.128,.128,.126,-44,True)
F1=(818,378,882,442);F2=(558,680,634,768);F3=(796,1192,884,1306)
for F_i,yy_,x_,y_,r_ in((F3,.036,-.216,.066,20),(F3,.036,.216,.066,-30),(F1,.026,-.052,.226,10),(F2,.030,.060,.218,-15),(F1,.018,-.050,.150,40),(F2,.020,.056,.148,30),(F1,.017,-.100,.212,60),(F1,.017,.104,.208,0),(F2,.018,-.180,.160,0),(F2,.018,.184,.154,50),(F1,.020,-.190,.028,0),(F1,.020,.196,.030,90)):ekle(F_i,yy_,x_,y_,r_)
ekle((560,150,910,790),.146,.002,.174,0)
Image.fromarray(np.uint8(T.clip(0,255))).save('tex/k29y.png');print(T.shape)
o=Image.new('RGB',(2100,1200));o.paste(Image.fromarray(A).resize((880,1197)),(0,0));p=Image.fromarray(np.uint8(T.clip(0,255)));p.thumbnail((1200,1200));o.paste(p,(890,0));o.save('t5.jpg')
