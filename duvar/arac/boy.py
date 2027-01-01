# Eski pano sayfaları: gerçek giysi boyuna göre (alt parça üstün 1,42 katı)
import sys,re;sys.argv=sys.argv[:1]
s=open('n6u.py').read();exec(s[:s.index("def foy")]);KF=s[s.index("    q=Image.fromarray"):s.index("foy('ZIP")]
exec(open('n6x.py').read().split('\n')[2]);exec(open('n6x.py').read().split('\n')[3])
import ps5
for _k,_v in vars(ps5).items():
    if _k.isupper() or (len(_k)<=3 and _k[0].isupper()):
        if _k!='SC':globals().setdefault(_k,_v)

ALT=('flame','ghost','777','444','95-nak','dumbbell','dragon-nakisli','dino-nakisli','blade-star','tribal-star','eye-of-horus','creation')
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
Z='star-nakisli-premium-oversize-cropped-zipper';E,V,Zz=ZE,'vnm-nakisli-premium',Z
DRB='dragon-nakisli-ayarlanabilir-paca-baggy';DRP='dragon-nakisli-ayarlanabilir-paca-premium';KT_='kamuflaj-desenli-oversize-zip-hoodie-ve-bol';DI='dis-desenli-oversize-triko-kazak'
A=[
('n6',4,'ZIP HOODIE',K7,[('angel-pullu-oversize-zip',3),(M2,3),('yikamali-script',3),('zs-sirt-baskili',0),('zaee-camo-nakisli-oversize-double',2)],[('ghost-nakisli',0),('777-premium',4),(FL,4),('dumbbell',0),(DRB,4)]),
('n6',0,'HOODIE',K7,[('tiger-nakisli-limited',3),('tiger-nakisli-limited',2),('samuray-nakisli-oversize-d',3),('nmt-cltive-nakisli-oversize',3),('nmt-cltive-nakisli-oversize',4),('zs-tasli-oversize-double',0)],[('blade-star',4),(DRB,4),('blade-star',6),('blade-star',7),('dino-nakisli',4),('dino-nakisli',0)]),
('n6',1,'CROPPED ZIP',K7,[(Z,0),(Z,2),(Z,4),(Z,5),(Z,6),(Z,7)],[('tribal-star',4),('tribal-star',0),('blade-star',5),('blade-star',6),('blade-star',7),('blade-star',0)]),
('a6',0,'CROPPED ZIP',K7,[(E,0),(V,4),(Z,7),(V,0),(E,4)],[('444-nakisli',0),('95-nakisli',4),('tribal-star',0),(EY,4),('creation-premium',0)]),
('a6',2,'KAMUFLAJ',K7,[('zaee-camo-nakisli-oversize-premium',0),('on-siparis-kamuflaj-uzun',0),('zaee-camo-nakisli-oversize-double',2),('zaee-camo-nakisli-oversize-double',4),('on-siparis-kirmizi-nakis',3)],[(KT_,0),('kamuflaj-serit',0),(KT_,2)]),
('e6',3,'KIRMIZI',K7,[('cherry-tasli',0),('tribal-heart',0),('hrdstudios',2),(X,4)],[(FL,6),(EY,6)]),
('e6',4,'GRİ',K7,[(X,0),('desert-soul-premium-d',2),('yikamali-script',3)],[('ghost-nakisli',4),(FL,4),('dumbbell',4),('dino-nakisli',0)]),
('e6',5,'SİYAH',K7,[('zs-tasli-oversize-double',0),('graffiti-desenli',0),(M2,2)],[('777-premium',0),(EY,4),(DRP,0),('ghost-nakisli',0)]),
('i6',1,'PEMBE',K7,[(YD,5),('cherry-kiss',0),(M2,6)],[('zstudio-premium-beanie',3),(FL,7),('tribal-star',0)]),
('i6',3,'LACİVERT',K7,[(SC,5),(X,6)],[(FL,5),(EY,5),('dino-nakisli',5),(RD,5)]),
('i6',4,'KAHVE',K7,[(RB,6),(BZ,7)],[(X,5),(KU,0),(RD,4)]),
('i6',5,'BORDO',K7,[(RB,7),(DI,3),(X,4)],[(FL,6),('dino-nakisli',6),(EY,6)]),
('l6',1,'GRİ',K6,[(KS,102),(ps5.SC,105)],[(FH,4),(S7,4),(DR,4)]),
('l6',2,'BORDO',K6,[(SH,108),(ps5.SC,106),(ST,106)],[(DP,105),(SG,103),(S7,6)]),
('l6',3,'LACİVERT',K6,[(AC,107),(ps5.SC,107),(SG,104),(DP,106)],[(F4,5)]),
]
if __name__=='__main__':
    from multiprocessing import Pool
    def g(a):return foy(*a)
    with Pool(4) as p:p.map(g,A)
    O=Image.new('RGB',(5*560,3*400))
    for i,a in enumerate(A):O.paste(Image.open(f'tex/{a[0]}{a[1]}.png').convert('RGB').resize((555,392),3),(i%5*560,i//5*400))
    O.save('boy_k.jpg')
