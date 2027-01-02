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
def foy(PF,n,ad,alt,L1,L2,nx=None):
    W,H=3508,2480;im=np.full((H,W,3),252,'f4');im[520:2300,150:3358]=226
    nx=.90 if L2 else 1.04;C=[]
    for L in [q for q in(L1,L2) if q]:
        R=[]
        for u in L:c=kes(bul(u[0]),u[1]);R.append((c,tip(u)))
        C.append(R)
    U=(1780-3*75)/sum(max(t for _,t in R) for R in C)
    for R in C:
        w=sum(c.shape[1]/c.shape[0]*t for c,t in R)*nx;U=min(U,2980/w)
    hh=[max(t for _,t in R)*U for R in C];g=(1780-sum(hh))/(len(C)+1);y0=520+g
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
from ps8 import *
ALT=ALT+('geisha','desert-nomad-nakisli-b','alone-sov','anatolia-rug','flash')
NM='kislik-nmt-tasli'
A=[('t6',0,'NAKIŞ',K7,[(NZ,101),(GE,150),(SG,103),(AR,150)],[]),
('t6',1,'TAŞ',K7,[(ST,100),(VN,2),(ST,108)],[(NM,2),(NM,4),(NM,3)]),
('t6',2,'DERİ',K7,[(MD,100),(DB,109),(DB,104),(MD,105)],[]),
('t6',3,'TRİKO',K7,[(SG,103),(SG,102),(SG,104),(HY,100)],[]),
('t6',4,'DOKU',K7,[(DK,120),(CR,120),(CE,104),('dokulu-cizgili-kisa',100)],[]),
('t6',5,'MONT',K7,[(OK,100),(OK,102),(OK,103)],[(DY,100),(KD,100)]),
('u6',0,'KOMBİN 1',K7,[(NZ,102),(FL,4),(ST,100),(DNE,150)],[]),
('u6',1,'KOMBİN 2',K7,[(SG,103),(DG,4),(DY,100),(FL,6)],[]),
('u6',2,'KOMBİN 3',K7,[(OK,103),(AR,150),(SG,104),(FL,4)],[]),
('u6',3,'KOMBİN 4',K7,[(CE,104),(F4,5),(CA,120),(F4,4)],[]),
('u6',4,'KOMBİN 5',K7,[(MD,100),(GE,150),(DB,109),(F4,0)],[]),
('u6',5,'KOMBİN 6',K7,[(VN,2),(AL,150),(OK,100),(DG,7)],[])]
if __name__=='__main__':
    from multiprocessing import Pool
    def g(a):return foy(*a)
    with Pool(4) as p:p.map(g,A)
    O=Image.new('RGB',(5*560,3*400))
    for i,a in enumerate(A):O.paste(Image.open(f'tex/{a[0]}{a[1]}.png').convert('RGB').resize((555,392),3),(i%5*560,i//5*400))
    O.save('boy3_k.jpg')
