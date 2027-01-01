# Eski pano sayfaları: gerçek giysi boyuna göre (alt parça üstün 1,42 katı)
import sys,re;sys.argv=sys.argv[:1]
s=open('n6u.py').read();exec(s[:s.index("def foy")]);KF=s[s.index("    q=Image.fromarray"):s.index("foy('ZIP")]
exec(open('n6x.py').read().split('\n')[2]);exec(open('n6x.py').read().split('\n')[3])
import ps5
for _k,_v in vars(ps5).items():
    if _k.isupper() or (len(_k)<=3 and _k[0].isupper()):
        if _k!='SC':globals().setdefault(_k,_v)

ALT=('flame','ghost','777','444','95-nak','dumbbell','dragon-nakisli','dino-nakisli','blade-star','tribal-star','eye-of-horus','creation','kislik-nmt')
ALT_={FH,S7,F4,DR,CR,N5}
exec('def bas(im,ad,alt,yol):\n    H,W=im.shape[:2]\n'+KF.replace("q.save(f'tex/n6{n}.png');return n",'q.save(yol)'))
def tip(u):
    k=u[0]
    if k=='kamuflaj-desenli-oversize-zip-hoodie-ve-bol' or k=='kamuflaj-serit':return 2.3
    if k.startswith('r-drop'):return .62
    if 'beanie' in k:return .40
    if k in ALT_ or any(k.startswith(a) for a in ALT):return 1.42
    if 'cropped' in k or k in(ZE,SC,VN):return .88
    return 1.
def foy(PF,n,ad,alt,L1,L2,nx=.90):
    W,H=3508,2480;im=np.full((H,W,3),252,'f4');im[520:2300,150:3358]=226
    C=[]
    for L in(L1,L2):
        R=[]
        for u in L:c=kes(bul(u[0]),u[1]);R.append((c,tip(u)))
        C.append(R)
    U=(1780-3*75)/sum(max(t for _,t in R) for R in C)
    for R in C:
        w=sum(c.shape[1]/c.shape[0]*t for c,t in R)*nx;U=min(U,2980/w)
    hh=[max(t for _,t in R)*U for R in C];g=(1780-sum(hh))/3;y0=520+g
    for R,h_ in zip(C,hh):
        B=[cv2.resize(c,(int(c.shape[1]*t*U/c.shape[0]),int(t*U)),interpolation=cv2.INTER_AREA) for c,t in R]
        st=[b.shape[1]*nx for b in B];x=W/2-(sum(st[:-1])+B[-1].shape[1])/2
        for c,sx in zip(B,st):
            h,w=c.shape[:2];X=int(x);y=int(y0);x+=sx;b=im[y:y+h,X:X+w];m=np.uint8(c.min(2)<243);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));i_=1-m;n_,l_,st_,_=cv2.connectedComponentsWithStats(i_)
            for q in range(1,n_):
                if st_[q,0]>0 and st_[q,1]>0 and st_[q,0]+st_[q,2]<w and st_[q,1]+st_[q,3]<h and st_[q,4]<w*w*.02:m[l_==q]=1
            a=cv2.GaussianBlur(m.astype('f4'),(0,0),1.2)[...,None];im[y:y+h,X:X+w]=b*(1-a)+c*a
        y0+=h_+g
    bas(im,ad,alt,f'tex/{PF}{n}.png')
from ps7 import *
import kagit
ZE_='x'
A=[('r6',0,'CEKET',K7,[(PL,100),(MR,110),(DM,103)],[(KB,109),(MR,109),(KB,100)]),
('r6',1,'TRİKO',K7,[(GT,106),(RB,6),(GT,100)],[(RB,8),(GT,107),(RB,7)]),
('r6',2,'TİŞÖRT',K7,[(VS,100),(SL,100),(H9,8)],[(H9,7),(VS,110),(SL,108)]),
('r6',3,'HOODIE',K7,[(DN,0),(AI,100),(DN,3)],[(AI,108),(DN,2),('star-kislik-oversize',102)]),
('r6',4,'EŞOFMAN',K7,[(NM,0),(NM,3),(NM,4),(NM,2)],[('blade-star',4),('777-premium',4),('flame-nakisli',5),('tribal-star',0)]),
('r6',5,'GÖMLEK',K7,[(GO,100),(GO,106)],[(CG,102),('ekose-oversize-ic',4)]),
('s6',0,'KREM',K7,[(PL,100),(KB,109),(MR,100)],[(GO,106),(RB,6),(PL,106)]),
('s6',1,'KIRMIZI BORDO',K7,[(AI,108),(RB,7),(MR,110)],[(NM,3),('flame-nakisli',6),('ghost-nakisli',6)]),
('s6',2,'MAVİ',K7,[(DN,0),(MR,109),(RB,8)],[(NM,0),('flame-nakisli',5),('dino-nakisli',5)]),
('s6',3,'SİYAH',K7,[(SL,100),(DM,103),(KB,100)],[(NM,2),('ghost-nakisli',0),('blade-star',4)]),
('s6',4,'GRİ',K7,[('kislik-kumas-oversize-p',105),(GT,107),('star-kislik-oversize',102)],[(NM,4),('777-premium',4),('dino-nakisli',0)]),
('s6',5,'MOR PEMBE',K7,[(VS,110),(GT,100),(H9,8)],[('tribal-star',0),('flame-nakisli',7)])]
if __name__=='__main__':
    from multiprocessing import Pool
    def g(a):return foy(*a)
    with Pool(4) as p:p.map(g,A)
    O=Image.new('RGB',(5*560,3*400))
    for i,a in enumerate(A):O.paste(Image.open(f'tex/{a[0]}{a[1]}.png').convert('RGB').resize((555,392),3),(i%5*560,i//5*400))
    O.save('boy2_k.jpg')
