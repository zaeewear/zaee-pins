import sys;sys.path.insert(0,'.')
from kt import *
from concurrent.futures import ThreadPoolExecutor
def kesm(s,i,w):
    c=kes(bul(s),i);k=w/c.shape[1];return cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
Z='star-nakisli-premium-oversize-cropped-zipper'
def foy(ad,alt,ust,altr,n,uw,aw):
    W,H=3508,2480;im=np.full((H,W,3),252,'f4');im[520:2300,150:3358]=226
    def sira(L,w,y):
        A=[kesm(s,i,w) for s,i in L];st=w*.90 if len(L)>1 else 0;x=W/2-(st*(len(A)-1)+w)/2
        for j,c in enumerate(A):
            h=c.shape[0];X=int(x+j*st);b=im[y:y+h,X:X+w];m=np.uint8(c.min(2)<243);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));i_=1-m;n_,l_,st_,_=cv2.connectedComponentsWithStats(i_)
            for q in range(1,n_):
                if st_[q,0]>0 and st_[q,1]>0 and st_[q,0]+st_[q,2]<c.shape[1] and st_[q,1]+st_[q,3]<c.shape[0] and st_[q,4]<w*w*.02:m[l_==q]=1
            a=cv2.GaussianBlur(m.astype('f4'),(0,0),1.2)[...,None];im[y:y+h,X:X+w]=b*(1-a)+c*a
    sira(ust,uw,640);sira(altr,aw,1500)
    q=Image.fromarray(np.uint8(im.clip(0,255)));d=ImageDraw.Draw(q);d.line((150,300,3358,300),fill=(20,20,22),width=5);l=lg.resize((620,int(lg.height*620/lg.width)),Image.LANCZOS);bx=Image.new('RGB',(720,120),(252,)*3);q.paste(bx,(W//2-360,240));q.paste(l.convert('RGB').point(lambda v:min(v,252)),(W//2-310,300-l.height//2));d.text((W//2,410),f'{ad}   {alt}',font=fo('Jost.ttf',62,500),fill=(20,20,22),anchor='mm');q.save(f'tex/n6{n}.png');return n
a=[('HOODIE','KIŞ 26/27',[('tiger-nakisli-limited',3),('tiger-nakisli-limited',2),('samuray-nakisli-oversize-d',3),('nmt-cltive-nakisli-oversize',3),('nmt-cltive-nakisli-oversize',4),('zs-tasli-oversize-double',0)],[('blade-star',4),('dragon-nakisli-ayarlanabilir-paca-baggy',4),('blade-star',6),('blade-star',7),('dino-nakisli',4),('dino-nakisli',0)],0,560,400),
('CROPPED ZIP','KIŞ 26/27',[(Z,0),(Z,2),(Z,4),(Z,5),(Z,6),(Z,7)],[('tribal-star',4),('tribal-star',0),('blade-star',5),('blade-star',6),('blade-star',7),('blade-star',0)],1,560,400),
('TRİKO','KIŞ 26/27',[('vintage-grafik-desenli',0),('vintage-grafik-desenli',3),('vintage-grafik-desenli',4),('high-flyer',0),('graffiti-desenli',0)],[('yildiz-desenli',0),('yildiz-desenli',3),('yildiz-desenli',4),('dis-desenli-oversize-triko-kazak',0),('dis-desenli-oversize-triko-kazak',3)],2,640,620),
('TİŞÖRT','YAZ 27',[('cherry-tasli',0),('cherry-tasli',3),('cherry-kiss',0),('cherry-kiss',3),('vnm-premium-tasli',2)],[('tribal-heart',0),('tribal-heart',3),('star-arc',0),('star-arc',3),('hrdstudios',2)],3,620,600)]
with PX(3) as p:print(list(p.map(foy,*zip(*a))))
O=Image.new('RGB',(1800,1280),(90,90,90))
for n in range(4):q=Image.open(f'tex/n6{n}.png');q.thumbnail((890,630));O.paste(q,(n%2*900,n//2*640))
O.save('t9.jpg')
# arkası dönük manken: saç dahil temiz kesim
a=al('zaee-kapuson-nakisli-oversize-hoodie',5)[...,:3];k=a.shape[1]/600;a=a[:int(622*k)];f=a.astype('f4');H,W=a.shape[:2]
s=cv2.resize(a,None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA);m=np.full(s.shape[:2],cv2.GC_PR_BGD,np.uint8);g=s.max(2);m[g<95]=cv2.GC_FGD;sat=s.max(2).astype(int)-s.min(2);m[(sat>38)&(np.mgrid[:s.shape[0],:s.shape[1]][0]<s.shape[0]*.30)]=cv2.GC_FGD;m[:,:int(80*k*.3)]=0;m[:,int(525*k*.3):]=0;m[:int(18*k*.3)]=0;cv2.grabCut(s[...,::-1].copy(),m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);M=np.uint8((m==1)|(m==3));n,l,st,_=cv2.connectedComponentsWithStats(M);M=np.uint8(l==1+st[1:,4].argmax());i=1-M;n,l,st,_=cv2.connectedComponentsWithStats(i)
for j in range(1,n):
    if st[j,0]>0 and st[j,1]>150*k*.3 and st[j,0]+st[j,2]<M.shape[1] and st[j,1]+st[j,3]<M.shape[0]:M[l==j]=1
    elif st[j,1]<60*k*.3 and st[j,0]>0:M[l==j]=0
M=cv2.resize(M.astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC);r=int(k*7);iç=cv2.erode(np.uint8(M>.5),np.ones((r,r)));dis=cv2.dilate(np.uint8(M>.5),np.ones((int(k*13),)*2));B=np.stack([cv2.GaussianBlur(f[...,c]*(1-dis),(0,0),90)/(cv2.GaussianBlur((1-dis).astype('f4'),(0,0),90)+1e-4) for c in range(3)],2)
Y=np.mgrid[:H,:W][0];lum=f.mean(2);A=np.clip((B.mean(2)-lum-10)/(B.mean(2)-70),0,1);A=np.where(iç>0,1,np.where(dis>0,A,0));A2=cv2.GaussianBlur(np.clip((M-.5)*3+.35,0,1),(0,0),2.);ten=(Y>125*k)&(Y<165*k);A=np.where(Y>165*k,np.where(iç>0,1,np.clip(A*1.25,0,1)),A);A=np.where(ten,np.maximum(A2,A*(A2>.2)),A)
F_=np.where(A[...,None]>.05,(f-(1-A[...,None])*B)/np.maximum(A[...,None],.05),f).clip(0,255);F_=np.where(A[...,None]>.97,f,F_)
np.savez('n6m.npz',F=np.uint8(F_),A=np.uint8(A*255));t=np.uint8(F_*A[...,None]+np.array([150,150,152])*(1-A[...,None]));Image.fromarray(t).resize((900,int(900*H/W)),3).save('t8.jpg')
