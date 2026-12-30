import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='flame-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti';rng=np.random.default_rng(39)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=3420,1700;z=Kagit(W,H,seed=431)
for i,cx,y0 in((0,410,500),(5,1060,500),(6,1710,500),(4,2360,500),(7,3010,500)):
    a=al(S,i);n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(cv2.GaussianBlur(a,(0,0),.6).min(2)>236),connectivity=4);k=np.ones(a.shape[:2],'u1')
    for q in range(1,n):
        if st[q,4]>60:k[l==q]=0
    n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());ys,xs=np.where(k);e=14;c=slice(ys.min()-e,ys.max()+e),slice(xs.min()-e,xs.max()+e);a=a[c];k=k[c];f=985/a.shape[0]
    a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);m=cv2.resize(k.astype('f4'),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA);m=np.clip(m*1.6-.6,0,1);h,w=m.shape;px,py=int(cx-w/2),y0;z.F[py:py+h,px:px+w]=np.where((m>z.F[py:py+h,px:px+w,3])[...,None],np.dstack([a/255.,m]),z.F[py:py+h,px:px+w]);print(h,w)
    Y,X=np.mgrid[:h,:w].astype('f4');kn=cv2.GaussianBlur(cv2.morphologyEx(np.uint8(m>.5),cv2.MORPH_GRADIENT,np.ones((3,3),'u1')).astype('f4'),(0,0),.9);j=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),40);j/=j.std();K=np.maximum(cv2.remap(kn,X+j*3+5,Y+j*2+2,1),cv2.remap(kn,X-j*2-4,Y-3,1)*.7);z.koy(np.clip(K,0,1),None,px,py)
z.yazi('kibrit',140,95,235,rot=2,kal=700,koyu=1);z.cizgi([(150,380),(360,369),(640,351)],6,.95,tek=2);z.logo(lg,2830,165,420)
A,F_=z.bas();Image.fromarray(A).save('tex/k43.png');Image.fromarray(F_).save('tex/k43f.png')

from scipy import ndimage as nd
import pickle
a=al(S,5);e=a[545:675,870:975].astype('f4');q=14;v=cv2.resize(e.max(2),None,fx=q,fy=q,interpolation=cv2.INTER_CUBIC);k=np.uint8(cv2.GaussianBlur(v,(0,0),8)>125);n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==1+st[1:,4].argmax());ys,xs=np.where(k);k=k[ys.min()-30:ys.max()+30,xs.min()-30:xs.max()+30];n,l,st,_=cv2.connectedComponentsWithStats(np.uint8(k==0))
for i in range(1,n):
    if st[i,4]<2500:k[l==i]=1
hh,ww=k.shape;print('alev',ww,hh)
# baş çapı 3.1 mm; alev yüksekliği .235 m
m=.262/hh;D=.0038/m;d=cv2.distanceTransform(k,cv2.DIST_L2,5);C=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0];P=[]
# kenardan içe halka halka diz, sonra boşlukları doldur
from scipy.spatial import cKDTree
occ=[]
lv=np.uint8(d>=D*.50);cs=cv2.findContours(lv,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0]
for c_ in cs:
    c_=c_[:,0].astype('f4');s_=np.r_[0,np.cumsum(np.hypot(*np.diff(c_,axis=0).T))];adt=max(1,round(s_[-1]/(D*1.02)))
    for t in np.linspace(0,s_[-1],adt,endpoint=False):
        p_=c_[min(np.searchsorted(s_,t),len(c_)-1)]
        if not occ or np.min(np.hypot(*(np.array(occ)-p_).T))>D*.90:occ.append(tuple(p_))
S0=np.array(occ);yy,xx=np.where(d>D*.5);px=np.c_[xx,yy][::3].astype('f4');di=cKDTree(S0).query(px)[0];n_=int((di>D*.55).sum()*3/(D*D*.90));I=px[rng.choice(np.where(di>D*.8)[0],n_,replace=False)]
for it in range(160):
    T_=np.r_[S0,I];ix=cKDTree(T_).query(px)[1]-len(S0);ok=ix>=0;cn=np.bincount(ix[ok],minlength=n_);sx=np.bincount(ix[ok],px[ok,0],n_);sy=np.bincount(ix[ok],px[ok,1],n_);h_=cn>0;I[h_]=np.c_[sx[h_]/cn[h_],sy[h_]/cn[h_]]
    if it>90:
        for _ in range(3):
            T_=np.r_[S0,I]
            for i,j_ in cKDTree(T_).query_pairs(D*.99):
                v_=T_[i]-T_[j_];L_=np.hypot(*v_)+1e-6;u_=v_/L_*(D-L_)
                if i>=len(S0) and j_>=len(S0):I[i-len(S0)]+=u_/2;I[j_-len(S0)]-=u_/2
                elif j_>=len(S0):I[j_-len(S0)]-=u_
I=I[[0<=int(p[1])<hh and 0<=int(p[0])<ww and d[int(p[1]),int(p[0])]>D*.4 for p in I]];g_=cKDTree(np.r_[S0,I]).query(I,k=2)[0][:,1];I=I[g_>D*.80];occ=[tuple(p) for p in np.r_[S0,I]]
occ=np.array(occ);dd=d[occ[:,1].astype(int),occ[:,0].astype(int)];print(len(occ));pickle.dump(dict(p=np.c_[(occ[:,0]-ww/2)*m,(hh/2-occ[:,1])*m],d=dd*m,h=(hh-occ[:,1])/hh),open('tex/k43.pkl','wb'))
# --- kibrit kutusu yüzü
def FF(n,s,w):
    f=ImageFont.truetype('fonts/'+n,s)
    try:f.set_variation_by_axes([w])
    except Exception:pass
    return f
bw,bh=1590,1080;im=np.full((bh,bw,3),(238,230,210),'f4')+cv2.GaussianBlur(rng.normal(0,1,(bh,bw)).astype('f4'),(0,0),1.5)[...,None]*7;im=Image.fromarray(np.uint8(im.clip(0,255)));dr=ImageDraw.Draw(im);R_=(152,24,34);dr.rectangle((36,36,bw-36,bh-36),outline=R_,width=12);dr.rectangle((62,62,bw-62,bh-62),outline=R_,width=4)
fk=Image.fromarray(k*255).resize((int(640*ww/hh),640),Image.LANCZOS);im.paste(R_,(170,220),fk)
q_=lg.resize((640,int(640*lg.height/lg.width)));im.paste((28,26,28),(790,330),q_.point(lambda v:255-v));dr.text((790,560),'KİBRİT',font=FF('Jost.ttf',150,700),fill=R_);dr.text((792,735),'5 RENK / 40 ÇÖP',font=FF('Jost.ttf',62,500),fill=(28,26,28));im.save('tex/k43q.png')
O=Image.new('RGB',(2000,1100),(90,90,90));O.paste(Image.fromarray(A).resize((1250,621)),(0,0));O.paste(im.resize((560,380)),(0,725));dr=ImageDraw.Draw(O);sc_=1060/hh
for (x,y) in occ:x*=sc_;y*=sc_;r=D*sc_/2;dr.ellipse((1300+x-r,20+y-r,1300+x+r,20+y+r),fill=(200,60,40),outline=(20,20,20))
O.save('t6.jpg')
