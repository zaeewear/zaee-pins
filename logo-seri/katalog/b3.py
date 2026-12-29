from m import *
from b2 import multi,U
def path(P,w,cl=False):return ln(P,w,cl)
def iso(x,y,z,s,cx,cy):return (cx+(x-y)*s*.866,cy+(x+y)*s*.5-z*s)
@L(41,'ZAEEKUFİ','Kare kûfi kurgu, kabartma baskı','Kum rengi polar','Kûfi yazı mimarların yazısıdır, duvara tuğla gibi örülür. Z, A, E, E bir avlunun dört duvarı gibi içe doğru dönüyor.','Hoodie sırtı')
def f41():
    im=ground('fleece','#D3BE9A',41);G=["ZZZZZZZZZZZZZZZZZ","................Z","EEEEEEEEEEEEE...Z","E...........E...Z","E.EEEEEEEEE.E.ZZZ"]
    n=17;I=np.zeros((n,n),int);
    def seg(*p):
        for (a,b),(c,d) in zip(p,p[1:]):I[min(b,d):max(b,d)+1,min(a,c):max(a,c)+1]=1
    seg((0,0),(16,0),(16,2),(0,2)) if 0 else None
    q=np.zeros((8,8),int);L={'Z':["1111111","0000001","1111111","1000000","1011111","1000001","1111111"],'A':["1111111","1000001","1011101","1010101","1011101","1000001","1011101"],'E':["1111111","1000000","1011111","1000001","1011111","1000000","1111111"]};L['Z']=["1111111","0000001","0111101","0100001","0101111","0100000","0111111"];L['Z']=["1111111","0000001","1111111","1000000","1000000","1000000","1111111"];L['Z']=["1111111","0000001","0000001","1111111","1000000","1000000","1111111"];L['A']=["1111111","1000001","1000001","1111111","1000001","1000001","1000001"];L['E']=["1111111","1000000","1000000","1111111","1000000","1000000","1111111"]
    for k,c in enumerate('ZAEE'):
        b=np.array([[int(v) for v in r] for r in L[c]]);b=np.rot90(b,[0,-1,-2,-3][k]) ;y,x=[(1,1),(1,9),(9,9),(9,1)][k];I[y:y+7,x:x+7]=b
    J=np.ones((19,19),int);J[1:18,1:18]=0;J[2:17,2:17]=0;J[1:18,1:18]=I;s=62;m=np.zeros((M,N));B=np.repeat(np.repeat(J,s,0),s,1);o=(N-19*s)//2;p=(M-19*s)//2;m[p:p+19*s,o:o+19*s]=B;m=rotm(m.astype('f4'),45,s=.84);return puff(im,aa(sdf(m)-3),'#7B2D26',14,.6,.03,.8)
@L(42,'ZAEEMAZE','Labirent, tek renk baskı','Limon sarısı penye','Labirentin çıkışını arayanlar ismimizi okumadan geçemiyor. Harfler duvarın aralığı daraldığı yerde ortaya çıkıyor.','Tişört, çocuk koleksiyonu')
def f42():
    im=ground('jersey','#F2D750',42);h,w=64,52;r=rng(42);R=np.zeros((h,w),int);R[8:32,4:48][gtx('ZA','dela-gothic-one',44,24)]=1;R[34:58,4:48][gtx('EE','dela-gothic-one',44,24)]=1;V=np.ones((h,w+1),bool);H=np.ones((h+1,w),bool);seen=np.zeros((h,w),bool)
    for y0 in range(h):
        for x0 in range(w):
            if seen[y0,x0]:continue
            st=[(y0,x0)];seen[y0,x0]=1
            while st:
                y,x=st[-1];nb=[(y+a,x+b) for a,b in((0,1),(0,-1),(1,0),(-1,0)) if 0<=y+a<h and 0<=x+b<w and not seen[y+a,x+b] and R[y+a,x+b]==R[y,x]]
                if not nb:st.pop();continue
                a,b=nb[r.integers(len(nb))];seen[a,b]=1
                if a==y:V[y,max(x,b)]=0
                else:H[max(y,a),x]=0
                st.append((a,b))
    c=27;ox,oy=(N-w*c)//2,(M-h*c)//2;t=np.zeros((M,N),'u1');T2=np.zeros((M,N),'u1')
    for y in range(h):
        for x in range(w+1):
            if V[y,x]:
                k=R[y,min(x,w-1)] or R[y,max(x-1,0)];cv2.line(T2 if k else t,(ox+x*c,oy+y*c),(ox+x*c,oy+y*c+c),255,15 if k else 5,cv2.LINE_AA)
    for y in range(h+1):
        for x in range(w):
            if H[y,x]:
                k=R[min(y,h-1),x] or R[max(y-1,0),x];cv2.line(T2 if k else t,(ox+x*c,oy+y*c),(ox+x*c+c,oy+y*c),255,15 if k else 5,cv2.LINE_AA)
    im=ink(im,t/255.,'#1D2B53');return ink(im,wear(T2/255.,2,.12),'#1D2B53')
@L(43,'ZAEEBLOK','İzometrik kurgu, üç ton','Pudra pembe penye','Brütalist bir bloğun balkonları gibi. Üç ton aynı rengin gölgesi; ışık hep soldan geldiği için harfler betonmuş gibi oturuyor.','Tişört sırtı, poster')
def f43():
    im=ground('jersey','#E9B9B0',43);L={'Z':["11111","00010","00100","01000","11111"],'A':["01110","10001","11111","10001","10001"],'E':["11111","10000","11110","10000","11111"]};s=84;V=[]
    for k,c in enumerate('ZAEE'):
        for j,r in enumerate(L[c]):
            for i,v in enumerate(r):
                if v=='1':
                    for d in range(2):V.append((i+(k%2)*6.4,d,(4-j)+(1-k//2)*6.6))
    S=set(V);fT,fL,fR=[np.zeros((M,N),'u1') for _ in range(3)];cx,cy=440,1330;im2=np.zeros((M,N,3),'u1');A=np.zeros((M,N),'u1')
    for x,y,z in sorted(V,key=lambda v:(-v[1]*-1,v[0]*1+v[1]+v[2])):
        p=lambda a,b,c:[int(16*q) for q in iso(x+a,y+b,z+c,s,cx,cy)]
        for F,c in(([p(0,0,1),p(1,0,1),p(1,1,1),p(0,1,1)],(247,226,196)),([p(0,1,0),p(1,1,0),p(1,1,1),p(0,1,1)],(201,64,52)),([p(1,0,0),p(1,1,0),p(1,1,1),p(1,0,1)],(74,24,46))):cv2.fillPoly(im2,[np.array(F)],c,cv2.LINE_AA,4);cv2.fillPoly(A,[np.array(F)],255,cv2.LINE_AA,4)
    im2=im2.astype('f4')/255;return ink(im,wear(aa(sdf(A/255.)-1.5),3,.15),im2)
@L(44,'ZAEEFORM','Geometrik parçalar, düz serigrafi','Kemik rengi penye','Üçgen, daire, dikdörtgen: başka hiçbir şey yok. Her harf en az parçayla kuruldu, sayı azaldıkça karakter arttı.','Tişört, ambalaj, mağaza tabelası')
def f44():
    im=ground('jersey','#EDE6D6',44);R,B,Y_,K='#D93A2B','#1F4FA3','#EDB021','#1C1C1F';A=[]
    x,y,s=170,310,600;A+=[(pg([(x,y),(x+s,y),(x,y+s)]),Y_),(pg([(x+s,y+70),(x+s,y+s),(x+70,y+s)]),R)]
    x=830;A+=[(pg([(x+s/2,y),(x+s,y+s),(x,y+s)]),B),(disk(x+s/2,y+s*.68,s*.13),'#EDE6D6'),(rect(x,y+s-0,x+s,y+s),B)]
    x,y=170,1050;A+=[(rect(x,y,x+190,y+s),K)]+[(rect(x+230,y+i*225,x+s,y+i*225+150),c) for i,c in enumerate((R,Y_,B))]
    x=830;A+=[(disk(x+s/2,y+s/2,s/2)*(X<x+s/2),R),(rect(x+s/2+40,y,x+s,y+150),K),(disk(x+s/2+115,y+s/2,75),Y_),(rect(x+s/2+40,y+s-150,x+s,y+s),K)]
    for i,(m,c) in enumerate(A):im=ink(im,wear(m,i,.18),c)
    return im
@L(45,'Z KESİK','Silikon arma, negatif alan','Antrasit gabardin','Bir kareden iki üçgen eksildi, geriye Z kaldı. Serinin en az çizgili logosu; bu yüzden en küçük boyda da kaybolmuyor.','Göğüs arması, düğme, fermuar ucu')
def f45():
    im=ground('twill','#3A3D42',45);c=lambda a:800+a;m=rect(430,630,1170,1370,46)*(1-pg([(430-60,840),(940,840),(430-60,1370)]))*(1-pg([(1170+60,1160),(660,1160),(1170+60,630)]));m=gf(m,5)>.5;d=sdf(m*1.);h=np.sqrt(np.clip(1-(1-np.clip(d/18,0,1))**2,0,1))*17;im=lay(im,shade(hx('#E8542F')*np.ones((M,N,3)),h+noise(2,1,1)*.12,1,.34,.86,.16,24),aa(d),.95,14);i=band(m*1.,34,42);return im*(1-.35*i)[...,None]
@L(46,'ZAEEHEX','Gofre kabartma, ton üstü ton','Bebek mavisi kalın penye','Z ile E bir altıgenin içinde aynı çizgiyi paylaşıyor. Renk kullanılmadı; kumaş kalıpta bastırıldı ve gölge kendi işini yaptı.','Sweatshirt göğsü')
def f46():
    C='#A9C3DB';im=ground('fleece',C,46);cx,cy,R=800,1000,520;P=lambda r,o=0:[(cx+r*np.sin(np.radians(60*i+o)),cy-r*np.cos(np.radians(60*i+o))) for i in range(6)];w=46;m=ln(P(R),w,True);h=[P(R*.72),P(R*.72)];v=P(R*.74);m=np.maximum.reduce([m,ln([v[5],v[1],v[4],v[2]],w),ln([(cx,cy-R*.36),(cx,cy-R*.98)],0+w)*0,ln([v[5],v[4]],w),ln([v[1],v[2]],w)*0,ln([(v[5][0],cy),(cx-60,cy)],w)]);d=gf(sdf(m),1.5);h=np.clip(d/9,-1,1)*9;l,_=light(gf(h,2.4),-42,46);im=im*(.30+.98*l)[...,None];t=tx('ZAEE','michroma',560,1660,1040,1740,.2);l2,_=light(gf(np.clip(sdf(t)/5,-1,1)*5,1.5));return np.clip(im*(.30+.98*l2)[...,None]*1.06,0,1)
@L(47,'ZAEETAG','Keçeli kalem el yazısı','Ham bez çanta kanvası','Yazı dönerken kalem hızlanır, mürekkep incelir. Tek seferde yazıldı ve düzeltilmedi; el titremesi de imzaya dahil.','Bez çanta, tişört göğsü')
def f47():
    im=ground('canvas','#E5DBC4',47);w=30;a=np.radians(35)
    def nib(P):
        P=np.array(P,float);from scipy.interpolate import CubicSpline as CS
        t=np.linspace(0,len(P)-1,90*len(P));c=CS(np.arange(len(P)),P)(t);m=np.zeros((M,N),'u1');v=np.array([np.cos(a),-np.sin(a)])*w
        for p,q in zip(c,c[1:]):cv2.fillConvexPoly(m,cv2.convexHull(np.round(np.array([p-v,p+v,q+v,q-v,p-v+4,q+v+4])*16).astype(np.int32)),255,cv2.LINE_AA,4)
        return m/255.
    S=[[(210,640),(400,600),(600,640)],[(600,640),(430,900),(230,1190)],[(180,1200),(420,1130),(690,1170),(760,1080)],[(610,1210),(720,930),(860,560)],[(860,560),(900,900),(960,1240)],[(640,1010),(850,960),(1050,985)],[(1190,650),(1060,640),(1040,790),(1180,840)],[(1180,840),(1020,880),(1010,1110),(1200,1080)],[(1440,600),(1310,600),(1290,750),(1420,800)],[(1420,800),(1270,850),(1270,1060),(1500,980)],[(1500,1010),(1100,1290),(500,1390),(300,1490),(700,1480),(1130,1420)]];m=np.zeros((M,N))
    for s in S:
        q=nib(s);im=im*(1-q[...,None]*(1-hx('#1F2AA8')*1.0)*(.90-.10*noise(9,3,2)[...,None]*0));m=np.maximum(m,q)
    sp=[(1250,1350,15),(1290,1385,9),(1330,1340,6)]
    for x,y,r in sp:im=mix(im,'#1F2AA8',disk(x,y,r))
    return im
@L(48,'ZAEEFIRÇA','Kuru fırça, tek hamle','Pirinç kâğıdı tonunda penye','Fırça boyaya bir kez batırıldı. Z\'nin başı doygun, sonu kuru; boyanın tükendiği yer tasarımın bittiği yer oldu.','Tişört sırtı, poster')
def f48():
    im=ground('jersey','#EFE8DA',48);from scipy.interpolate import CubicSpline as CS
    P=np.array([(260,560),(620,500),(1010,520),(1270,560),(1130,800),(820,1090),(520,1360),(420,1500),(760,1480),(1130,1420),(1420,1450)],float);t=np.linspace(0,len(P)-1,2600);c=CS(np.arange(len(P)),P)(t);dv=np.gradient(c,axis=0);dv/=np.linalg.norm(dv,axis=1)[:,None];nn=np.c_[-dv[:,1],dv[:,0]];r=rng(8);W=np.interp(t,[0,.5,3,4.5,7,8,10],[70,112,118,98,92,104,60]);m=np.zeros((M,N),'u1');u=np.linspace(0,1,len(t))
    for b in range(230):
        o=r.uniform(-1,1);load=r.uniform(.35,1.35)*(1.15-.35*abs(o));wd=r.uniform(2,6);n=gf(r.normal(0,1,len(t)),45)*9
        on=(u*1.02<load)&(gf(r.normal(0,1,len(t)),26)*7+(1.35-u*1.5)*1.6>0);q=c+nn*(o*W)[:,None]+n[:,None]*.35*nn;a=0
        ix=np.where(np.diff(np.r_[0,on.astype(int),0]))[0]
        for i,j in zip(ix[::2],ix[1::2]):
            if j-i>6:cv2.polylines(m,[np.round(q[i:j:4]*16).astype(np.int32)],False,255,int(wd)+1,cv2.LINE_AA,4)
    sp=r.normal(0,1,(70,2))*[190,60]+[1330,1440]
    for x,y in sp:cv2.circle(m,(int(x*8),int(y*8)),int(r.exponential(2.5)*8+6),255,-1,cv2.LINE_AA,3)
    im=ink(im,m/255.,'#B3261E');im=ink(im,rect(1180,1620,1300,1740,8),'#1D1B1C');return ink(im,tx('ZAEE','anton',1198,1640,1282,1720),'#EFE8DA')
@L(49,'ZAEESCOUT','Kurdele katlaması, iki yüz','Orman yeşili keçe','Uzun bir grogren kurdele hiç kesilmeden dört harfe katlandı. Koyu yüz kurdelenin arkası; nerede döndüğü oradan okunuyor.','İzci gömleği, atkı')
def f49():
    im=ground('felt','#24463A',49);w=118;F,Bk='#F0C04A','#B5472E'
    def rb(P,c,im):
        q=np.array(P,float);m=np.zeros((M,N),'u1');a,b=q;d=(b-a)/np.linalg.norm(b-a);n=np.array([-d[1],d[0]])*w/2;poly(m,[a+n,b+n,b-n,a-n]);m=m/255.;u=(X-a[0])*n[0]*2/w+(Y-a[1])*n[1]*2/w;v=(X-a[0])*d[0]+(Y-a[1])*d[1];t=(.80+.17*np.sin(np.pi*((v/7.)%1))**.7)*(1-.16*(np.abs(np.abs(u)-w*.38)<5));L_=np.linalg.norm(b-a);t=t*(.72+.30*np.clip(np.minimum(v,L_-v)/70,0,1));return lay(im,np.clip(hx(c)*t[...,None]*1.08,0,1),m,.75,9)
    def Z(x,y,h,im):W=h*.8;im=rb([(x,y+w/2),(x+W,y+w/2)],F,im);im=rb([(x+W-w*.55,y+w*.3),(x+w*.55,y+h-w*.3)],Bk,im);return rb([(x,y+h-w/2),(x+W,y+h-w/2)],F,im)
    def A(x,y,h,im):W=h*.84;im=rb([(x+W*.5-6,y+w*.1),(x+w*.45,y+h)],Bk,im);im=rb([(x+W*.16,y+h*.68),(x+W*.84,y+h*.68)],Bk,im);return rb([(x+W*.5-24,y),(x+W-w*.35,y+h)],F,im)
    def E(x,y,h,im):W=h*.74;im=rb([(x+w/2,y),(x+w/2,y+h)],Bk,im);im=rb([(x,y+w/2),(x+W,y+w/2)],F,im);im=rb([(x+w*.0,y+h/2),(x+W*.86,y+h/2)],F,im);return rb([(x,y+h-w/2),(x+W,y+h-w/2)],F,im)
    im=Z(190,320,620,im);im=A(860,320,620,im);im=E(210,1060,620,im);return E(900,1060,620,im)
@L(50,'ZAEETAPE','Kumaş bant, elle yırtılmış','Gri melanj polar','Taşınırken kolilere yazılan yazı. Bantlar makasla değil elle koparıldı, uçlarındaki iplikler o yüzden dağınık.','Hoodie, koli bandı, paket')
def f50():
    im=ground('fleece','#9A9CA0',50);r=rng(5);w=92
    def tp(a,b,c,im,k):
        a,b=np.array(a,float),np.array(b,float);L_=np.linalg.norm(b-a);d=(b-a)/L_;n=np.array([-d[1],d[0]]);v=(X-a[0])*d[0]+(Y-a[1])*d[1];u=(X-a[0])*n[0]+(Y-a[1])*n[1];e=6*noise(9,k,2)+5*np.sin(u*.9+k);m=aa(w/2-np.abs(u)+.5*noise(30,k+1,1))*aa(v+e)*aa(L_-v+5*noise(9,k+3,2)-4*np.sin(u*.8));cr=noise(60,k+5,3)*1.1+noise(14,k+6,2)*.35;l,_=light(gf(cr,1.4)*2.2);t=(.94+.06*np.sin(v*2*np.pi/5)*np.sin(u*2*np.pi/5));return lay(im,np.clip(hx(c)*(t*(.40+.84*l))[...,None],0,1),m,.7,5)
    S=[((180,420),(690,400)),((660,430),(230,930)),((190,950),(720,925)),((900,960),(1110,380)),((1080,390),(1370,960)),((940,770),(1300,755)),((260,1080),(250,1640)),((220,1110),(700,1090)),((230,1350),(640,1345)),((210,1610),(710,1590)),((960,1070),(970,1640)),((930,1105),(1400,1100)),((940,1360),(1330,1340)),((930,1600),(1410,1615))]
    for k,(a,b) in enumerate(S):im=tp(a,b,'#F3EFE4' if k in(1,4,6,12) else '#E9632C',im,k)
    return im
@L(51,'ZAEEVADİ','Kat kat kesilmiş kâğıt','Gün batımı renkli karton','Dokuz renk karton üst üste kondu, her katman biraz daha derin kesildi. Harfe bakarken bir vadiye bakıyorsun.','Poster, vitrin, kutu kapağı')
def f51():
    m=tx('Z','bowlbyone',430,620,1170,1380,0,False);d=gf(sdf(m),8)+noise(330,5,2)*26+gf(noise(110,6,2),4)*7;P=['#F6E6C8','#F5C98B','#F0A15E','#E5744A','#C94D4A','#983A55','#64315B','#3A2852','#1F1D3E'];im=ground('paper',P[0],1)
    for k in range(1,9):
        a=aa(d+330-k*47);im=im*1.;sh=shadow(1-a,int(13),int(20),13)*.55+shadow(1-a,3,5,3)*.35;c=ground('paper',P[k],k+2)*(1-sh[...,None]);im=mix(im,c,a)
        e=band(a,-3,0);im=im+e[...,None]*.10
    return np.clip(im,0,1)
@L(52,'ZAEEHALAT','Burgulu ip aplike','Lacivert kanvas','İskelede bağlanan halat kendi yazısını yazar. Tek ip dört harfi dolaşıyor, sonunda çözülüp püsküle dönüyor.','Bez çanta, balıkçı montu')
def f52():
    im=ground('canvas','#1F3352',52);from scipy.interpolate import CubicSpline as CS
    P=np.array([(120,820),(300,700),(490,720),(420,900),(230,1140),(330,1190),(540,1160),(640,1000),(740,760),(810,700),(850,850),(880,1110),(800,1010),(700,990),(850,960),(960,1060),(1090,1000),(1150,900),(1090,830),(1000,890),(985,1040),(1080,1140),(1200,1080),(1290,990),(1350,890),(1290,825),(1205,890),(1190,1040),(1290,1140),(1460,1060)],float);c=CS(np.arange(len(P)),P)(np.linspace(0,len(P)-1,5000));s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))];R=25
    for i0 in range(0,5000,40):
        q=c[i0:i0+52:2];x0,y0=(q.min(0)-R-24).astype(int).clip(0);x1,y1=(q.max(0)+R+24).astype(int);sl=np.s_[y0:min(y1,M),x0:min(x1,N)];D,I=cKDTree(q).query(np.c_[X[sl].ravel(),Y[sl].ravel()]);sh=X[sl].shape;D,I=D.reshape(sh),I.reshape(sh);k=i0+I*2;k=k.clip(0,4998);t=c[k+1]-c[k];t/=np.linalg.norm(t,axis=-1,keepdims=True)+1e-9;v=(X[sl]-c[k][...,0])*-t[...,1]+(Y[sl]-c[k][...,1])*t[...,0];al=(X[sl]-c[k][...,0])*t[...,0]+(Y[sl]-c[k][...,1])*t[...,1];z=np.sqrt(np.clip(1-(v/R)**2,0,1));tw=((s[k]+al)/27+v/R*.62)%1;st=np.sin(np.pi*tw)**.55;nx=v/R*-t[...,1];ny=v/R*t[...,0];l=np.clip(-nx*.48-ny*.52+z*.72,0,1);fb=.93+.09*np.sin((tw*7+v*.2)*6.28)
        inside=(np.abs(al)<9);col=hx('#EBDDB8')*((.24+.86*l)*(.42+.62*st)*fb)[...,None];a=aa(R-D)*inside;im[sl]*=(1-.045*np.clip(1-np.hypot(np.roll(D,(9,6),(0,1)),0)/(R+14),0,1)*(1-a))[...,None];im[sl]=im[sl]*(1-a[...,None])+col*a[...,None]
    c2,a2=satin3(tx('HALAT','bowlbyonesc',560,1330,1040,1440,.12),'#EBDDB8',0,4.2);return lay(im,c2,a2,.5,4)
@L(53,'ZAEEANAHTAR','Tek çizgi amblem, metalik baskı','Koyu zeytin penye','Dükkânın anahtarını her sabah biz açıyoruz. Dişlerine dikkatli bakınca iki E, halkasında bir Z saklı.','Anahtarlık, göğüs amblemi')
def f53():
    im=ground('jersey','#353A26',53);m=np.maximum.reduce([band(disk(800,560,270),0,52),rect(774,820,826,1640),rect(826,1330,980,1376),rect(826,1420,940,1464)*0,rect(740,860,860,900),rect(740,925,860,950)]);
    for y in(1230,1450):m=np.maximum.reduce([m,rect(826,y,1010,y+38),rect(826,y+66,980,y+104),rect(826,y+132,1010,y+170),rect(826,y,870,y+170)])
    m=m*(1-rect(826,1410,1100,1440)*(X>830));z=tx('Z','bowlbyone',690,455,910,665);m=np.maximum(m,z)*1.;im=lay(im,'#1A1D11',m,.6,5);im=foil(im,m,'#A97B2F','#F6DE9C',5,.5);d=sdf(m);e=band(m,0,5);l,_=light(np.sqrt(np.clip(d/7,0,1))*7);im=im*(1-m[...,None]*(1-(.45+.75*l))[...,None]);return np.clip(im,0,1)
@L(54,'ZAEEGÖZ','Çizgi iğne nakış, simetrik','Gri mavi keten','Göz bebeği yerine A harfi duruyor. Kirpikler ışın gibi açılıyor; nazardan korur mu bilmeyiz ama bakışı üzerinize çeker.','Gömlek göğsü, bere')
def f54():
    im=ground('canvas','#8FA3AE',54);cx,cy=800,1000;t=np.linspace(-1,1,90);up=np.c_[cx+t*560,cy-300*(1-np.abs(t)**2.1)];dn=np.c_[cx+t*560,cy+250*(1-np.abs(t)**2.1)];e=pg(np.r_[up,dn[::-1]]);c,a=tatami(e,'#F4EEE0',0,4.4,40);im=lay(im,c,a,.7,7);r=np.hypot(X-cx,Y-cy);g=e
    for R,co,k in((235,'#1D3B6B',1),(205,'#2F77A8',2),(128,'#14203F',3)):
        c,a=satin2(disk(cx,cy,R)*(1-disk(cx,cy,R*.55 if k==2 else 1))*g if k==2 else disk(cx,cy,R)*g,co,4.4,60 if k!=2 else 40,8,k);im=lay(im,c,a,.4,4)
    c,a=satin3(tx('A','bowlbyone',738,928,862,1062),'#F2C14E',0,4.2);im=lay(im,c,a,.5,3);c,a=satin2(np.maximum(band(e,-26,0),0),'#14203F',4.4,13,8);im=lay(im,c,a,.5,4);L_=np.zeros((M,N))
    for i in range(-6,7):
        u=i/6.6;x=cx+u*540;y=cy-300*(1-abs(u)**2.1)-34;an=-np.pi/2+u*1.05;l=230-90*abs(u) if i%2==0 else 140-50*abs(u);L_=np.maximum(L_,pg(petal(x,y-14,l,an,13)));y2=cy+250*(1-abs(u)**2.1)+34;L_=np.maximum(L_,pg(petal(x,y2+14,l*.55,-an,10)))
    c,a=satin2(L_,'#C4412F',4.2,10,8);return lay(im,c,a,.6,4)
@L(55,'Z İĞNE','Metal iplik nakış','Kırık beyaz penye','Çengelli iğne ucuz, dayanıklı ve herkesin cebinde. Bir kez Z şeklinde büktük, bir daha düzeltmedik.','Tişört göğsü, yaka')
def f55():
    im=ground('jersey','#EEE9DE',55);b=stroke([(450,650),(760,640),(1120,655),(1180,690),(1130,760)],24);b=np.maximum(ln(bez([(1130,740),(860,1000),(560,1290)],60),24),np.maximum(ln([(440,650),(1110,650)],24),band(disk(1118,716,76),0,24)*(X>1090)));b=np.maximum.reduce([b,ln([(1165,775),(560,1330)],24),0*b]);b=np.maximum.reduce([ln([(430,640),(1110,640)],24),band(disk(1110,712,84),0,24)*aa(X-1105),ln([(1112,784),(540,1300)],24),band(disk(545,1376,88),0,24)*aa(550-X),ln([(545,1452),(1080,1452)],24)]);tip=pg([(1075,1440),(1210,1452),(1075,1464)]);hd=pg([(330,560),(440,560),(470,600),(470,690),(440,730),(330,730),(300,690),(300,600)]);b=np.maximum(b,tip);c,a=satin2(b,'#8E949C',3.8,9,9,1,.75);im=lay(im,c,a,.75,6);c,a=satin3(hd,'#D8362F',90,4.4,seed=2);im=lay(im,c,a,.7,6);cl=band(disk(1110,712,40),0,14);c,a=satin2(cl,'#8E949C',3.8,7,6,3,.7);im=lay(im,c,a,.6,4);return im
@L(56,'ZAEEKİBRİT','Kibrit kutusu etiketi, litografi görünümü','Hardal karton','Bakkal rafındaki kibrit kutuları küçücük alanda büyük afiş yapardı. Aynı disiplini kullandık: az renk, bir nesne, bir isim.','Etiket, çakmak, tişört göğsü')
def f56():
    im=ground('paper','#33231D',56);p=rect(260,260,1340,1740,18);im=lay(im,ground('paper','#EDC15C',2),p,.9,12);W=lambda m,s:wear(m,s,.28,3)*p;R,K,C='#C8322B','#231F20','#F7EBCF';I=rect(300,300,1300,1700);im=mix(im,R,W(band(I,0,16),1));a=np.arctan2(Y-820,X-800);q=np.hypot(X-800,Y-820);J=rect(340,440,1260,1290);im=mix(im,R,W(J,1));im=mix(im,'#E9A23B',W(J*aa((.25-np.abs(a*30/6.283%1-.5))*40)*aa(q-190),2));im=mix(im,C,W(disk(800,820,270),3));m_=rotm(rect(778,800,822,1270),0);im=mix(im,K,W(rect(770,800,830,1290),4));im=mix(im,'#E9C98F',W(rect(778,800,822,1290),4));fl=np.r_[bez([(800,530),(900,640),(950,760),(890,850)],40),bez([(890,850),(840,910),(760,910),(710,850)],40),bez([(710,850),(650,760),(770,690),(800,530)],40)];f=pg(fl);im=mix(im,K,W(grow(f,9),5));im=mix(im,R,W(f,5));f2=pg((fl-[800,850])*.55+[800,858]);im=mix(im,'#EDC15C',W(f2,5));im=mix(im,K,W(disk(800,850,34,46),6))
    im=mix(im,K,W(tx('EMNİYETLİ','bungee' if 0 else 'leaguegothic',440,335,1160,425,.16),6));im=mix(im,K,W(drop(tx('ZAEE','holtwoodonesc',360,1335,1240,1545,.0),10,10),7));im=mix(im,C,W(tx('ZAEE','holtwoodonesc',360,1335,1240,1545,.0),7));return mix(im,R,W(tx('ANKARA KİBRİTİ','leaguegothic',460,1585,1140,1665,.14),8))
@L(57,'ZAEEÇAY','Dolgu nakış arma','Kahverengi fitilli kadife','Ankara soğuğunda dükkâna girene ilk çay söylenir. İnce belli bardağın buharı yükselirken adımızı yazıyor.','Overshirt cebi, şapka')
def f57():
    im=ground('cord','#5A3622',57);p=disk(800,1000,600);im=patch(im,p,'#F1E4C8',30,'#B5322B',1,z=14);prof=lambda s:np.r_[bez([(0,0),(8,120),(-44,190),(-46,250)],40),bez([(-46,250),(-50,330),(10,370),(-14,430)],40)];pr=np.r_[bez([(150,900),(140,1010),(82,1060),(88,1130)],40),bez([(88,1130),(96,1210),(140,1230),(118,1330)],40)];G=np.r_[np.c_[800-pr[:,0],pr[:,1]],np.c_[800+pr[::-1,0],pr[::-1,1]]];g=pg(G);c,a=tatami(g,'#C9DAD8',0,4.2,36,2);im=lay(im,c,a,.6,5);t=g*aa(Y-965)*aa(sdf(g)-9);c,a=satin3(t,'#B4371E',90,4.2,60,6,3);im=mix(im,c,a);c,a=satin3(pg([(745,980),(765,980),(735,1100),(742,1290),(722,1290),(718,1100)])*g,'#F2A07A',90,4,seed=4);im=mix(im,c,a*.9);s=np.maximum(disk(800,1352,235,44),0);c,a=satin2(s,'#B5322B',4.2,30,7,5);im=lay(im,c,a,.6,5);c,a=satin2(disk(800,1344,150,20),'#F1E4C8',4,16,5,6);im=mix(im,c,a);b=np.maximum(g*aa(8-np.abs(sdf(g)-3)),0);c,a=satin2(b,'#5E8A8C',4,5,5,7);im=mix(im,c,a)
    m=tx('Zaee','oleoscript',540,530,1060,840,None,rot=9);st=stroke([(800,880),(840,850),(780,830),(790,800)],lambda u:14-6*u);c,a=satin2(grow(np.maximum(m,st*0),3),'#5A3622',4.2,14,9,8);im=lay(im,c,a,.5,4);return im
@L(58,'ZAEESİMİT','Susamlı halka, kabarık baskı','Gökyüzü mavisi penye','Sabahın ilk sokak yemeği aynı zamanda kusursuz bir daire. Yazı halkanın boşluğuna yerleşti, susam taneleri tek tek yön aldı.','Tişört, bez çanta')
def f58():
    im=ground('jersey','#8CC3E0',58);cx,cy=800,1000;q=np.hypot(X-cx,Y-cy);a=np.arctan2(Y-cy,X-cx);w1=np.sin(a*9+.0);R=455;u=(q-R)/118;tw=(a*9/6.283*2+u*.55)%1;h=np.sqrt(np.clip(1-u**2,0,1))*70*(.72+.30*np.sin(np.pi*tw)**.6);m=aa((1-np.abs(u)-.05*(1-np.sin(np.pi*tw)))*118);bk=np.clip(.5+.35*noise(80,2,3)*.4+.3*np.sin(np.pi*tw),0,1)[...,None];C=hx('#8A4318')*(1-bk)+hx('#D98A3A')*bk;im=lay(im,shade(C,gf(h,2)+noise(6,4,2)*.5,1,.30,.86,.10,20),m,.75,14);r=rng(58);S=np.zeros((M,N),'u1');V=np.zeros((M,N),'u1')
    Q=[]
    for _ in range(9000):
        t=r.uniform(0,6.283);p=R+r.normal(0,1)*58;x,y=cx+p*np.cos(t),cy+p*np.sin(t)
        if abs(p-R)>96 or any((x-q[0])**2+(y-q[1])**2<21**2 for q in Q):continue
        Q.append((x,y));k=r.uniform(.85,1.15);an=r.uniform(0,6.28);u=np.linspace(0,2*np.pi,18);X0=13*k*np.cos(u);Y0=6.4*k*np.sin(u)*(1-.32*np.cos(u));P=np.c_[x+X0*np.cos(an)-Y0*np.sin(an),y+X0*np.sin(an)+Y0*np.cos(an)];cv2.fillPoly(S,[np.round(P*16).astype(np.int32)],255,cv2.LINE_AA,4)
    s=S/255.*m;ds=sdf(s);im=lay(im,shade('#F6E2B0',np.sqrt(np.clip(ds/6,0,1))*6,1,.40,.80,.05),aa(ds),.7,3);m=tx('ZAEE','knewave',560,850,1040,1090,.0);im=ink(im,wear(m,2,.15),'#17325C');return ink(im,tx('SOKAK','bowlbyonesc',640,1110,960,1180,.12),'#D3452D')
@L(59,'ZAEEKEDİ','Keçe aplike, tel sarma göz','Bordo yün keçe','Ankara kedisinin bir gözü mavi, öteki kehribar olabilir. Logonun bütün hikâyesi bu iki göz; geri kalanı sakin bıraktık.','Bere, sweatshirt göğsü')
def f59():
    im=ground('felt','#6A1B2C',59);def_=lambda P:np.r_[np.c_[800-np.array(P)[:,0],np.array(P)[:,1]],np.c_[800+np.array(P)[::-1,0],np.array(P)[::-1,1]]];P=np.r_[bez([(0,690),(110,665),(200,690),(230,700)],30),bez([(230,700),(300,560),(390,430),(440,420)],30),bez([(440,420),(490,560),(480,760),(462,870)],30),bez([(462,870),(560,1010),(500,1210),(330,1330)],40),bez([(330,1330),(220,1410),(90,1440),(0,1440)],30)];f=pg(def_(P));c,a=felt(f,'#F6F0E4',9,2);im=lay(im,c,a,.9,14);im=run_(im,f,16,'#D9CDB8',18,9,4);
    for s in(1,-1):e=pg(np.array([(800+s*280,720),(800+s*410,505),(800+s*430,760)]));c,a=felt(gf(e,4),'#EBA9A9',5,3);im=lay(im,c,a,.4,4)
    for s,co in((-1,'#3E9BD1'),(1,'#E8A02E')):
        cx=800+s*215;t=np.linspace(-1,1,40);E=np.r_[np.c_[cx+t*118,975-s*0-86*(1-np.abs(t)**2)+s*t*-0],np.c_[cx+t[::-1]*118,975+70*(1-np.abs(t[::-1])**2)]];E=rotm(pg(E),-s*10,cx,975);im=lay(im,'#2A1A1E',grow(E,9),.3,3);c,a=satin2(E,co,4,40,9,5);im=mix(im,c,a);im=mix(im,'#17131A',disk(cx,975,20,64)*E);im=mix(im,'#FFFFFF',disk(cx+26,945,12))
    n=pg([(752,1120),(848,1120),(800,1172)]);c,a=satin3(aa(gf(sdf(n),4)+4),'#E0777F',0,4);im=lay(im,c,a,.5,4);w=np.maximum.reduce([ln(bez([(800,1172),(800,1240),(720,1260),(690,1220)],30),8),ln(bez([(800,1172),(800,1240),(880,1260),(910,1220)],30),8)]);im=mix(im,'#6A1B2C',w);W=np.zeros((M,N))
    for s in(1,-1):
        for k in(-1,0,1):W=np.maximum(W,stroke([(800+s*330,1150+k*34),(800+s*500,1120+k*58),(800+s*680,1130+k*92)],lambda u:9*(1-u*.6)))
    c,a=satin2(W,'#F2C14E',3.6,5,5,7);im=lay(im,c,a,.6,4);c,a=satin3(tx('ZAEE','knewave' if 0 else 'graduate',600,1560,1000,1700,.16),'#F6F0E4',0,4.4);return lay(im,c,a,.6,4)
@L(60,'ZAEETİFTİK','Linol baskı görünümü','Tiftik beyazı kalın penye','Tiftik keçisinin boynuzu kendi etrafında döner, tıpkı eski harf kuyrukları gibi. Oyma izleri silinmedi, elin yönü okunuyor.','Triko etiketi, sweatshirt')
def f60():
    im=ground('fleece','#EEE7DA',60);S=np.zeros((M,N),'f4');hr=np.zeros((M,N),'f4')
    for s in(1,-1):
        t=np.linspace(0,1,200);an=-1.9+t*8.6;R=250*(1-t)**.75+34;cx=0;x=800+s*(330+R*np.cos(an)*1.0);y=640+R*np.sin(an)*1.0;w=(1-t)**.8*92+16;m=np.zeros((M,N),'u1')
        for i in range(200):cv2.circle(m,(int(x[i]*8),int(y[i]*8)),int(w[i]*4),255,-1,cv2.LINE_AA,3)
        g=np.zeros((M,N),'u1')
        for i in range(0,196,4):
            nx,ny=np.cos(an[i])*s,np.sin(an[i]);cv2.line(g,(int(x[i]-nx*w[i]*.42),int(y[i]-ny*w[i]*.42)),(int(x[i]+nx*w[i]*.34),int(y[i]+ny*w[i]*.34)),255,4,cv2.LINE_AA)
        g2=np.zeros((M,N),'u1');cv2.polylines(g2,[np.round(np.c_[x+np.cos(an)*s*w*.5,y+np.sin(an)*w*.5]*8).astype(np.int32)],False,255,7,cv2.LINE_AA,3);hr=np.maximum(hr,m/255.*(1-g/255.)*(1-0*g2/255.))
    P=np.r_[bez([(0,600),(120,590),(190,650),(200,740)],30),bez([(200,740),(330,730),(470,800),(500,880)],30),bez([(500,880),(400,900),(280,880),(205,850)],30),bez([(205,850),(190,1000),(130,1150),(96,1240)],30),bez([(96,1240),(80,1300),(40,1310),(0,1310)],20)];Q=np.array(P);f=pg(np.r_[np.c_[800-Q[:,0],Q[:,1]],np.c_[800+Q[::-1,0],Q[::-1,1]]]);cut=np.zeros((M,N),'u1');r=rng(6)
    for s in(1,-1):
        for i in range(60):
            y=r.uniform(680,1180);x=r.uniform(20,185*(1-(y-680)/1000));poly(cut,petal(800+s*x,y,r.uniform(40,86),np.pi/2-s*.18+r.normal(0,.1),r.uniform(3,5.5)))
        cut=np.maximum(cut,(pg(petal(800+s*78,850,100,(0 if s>0 else np.pi)-s*.25,24))*255).astype('u1'));poly(cut,petal(800+s*230,805,210,(0 if s>0 else np.pi)+s*.18,15));poly(cut,petal(800+s*22,1230,40,-np.pi/2+s*.6,9))
    e=np.maximum(disk(728,846,13),disk(872,846,13))*0;b=np.zeros((M,N),'u1')
    for i in range(46):x=r.normal(0,46);poly(b,petal(800+x,1290,r.uniform(150,300)*(1-abs(x)/190),np.pi/2+x/420,10))
    m=np.maximum(f*(1-cut/255.),b/255.);m=np.maximum(m,e);k=aa(-sdf(f)-9);m=np.maximum(m,hr*k);g=(noise(3,4,2)>1.7)*(gf(np.maximum(f,hr),20)>.02)*0;im=ink(im,wear(m,3,.32,3),'#1E3A34');return ink(im,wear(tx('ZAEE TİFTİK','alfaslabone',480,1660,1120,1760,.06),5,.25,3),'#B4492A')
@L(61,'ZAEEDOLMUŞ','Fırça tabela yazısı','Güneş solmuş sarı saten','Ön camdaki güzergâh tabelaları şehrin en okunaklı grafikleridir. Gölgesi elle atılır, harfin kavisi ustanın bileğine göre değişir.','Tişört sırtı, araç kokusu')
def f61():
    im=ground('twill','#F0BE2E',61);b=rect(150,560,1450,1440,40);im=ink(im,wear(b,1,.12),'#1E2E6E');im=ink(im,band(b,16,26),'#F6EFD9');m=arch(each('ZAEE','lobster' if 0 else 'spicyrice',10,330,520),230,1370,lambda u:660+30*np.sin(u*3.14),lambda u:1110-30*np.sin(u*3.14));im=ink(im,drop(m,20,22),'#D5302A');im=ink(im,grow(m,5),'#1E2E6E');im=ink(im,m,'#F6EFD9');hl=band(m,8,15)*(np.roll(m,(10,10),(0,1))<.5)*0;t=np.clip((Y-700)/380,0,1);im=ink(im,m*aa(Y-900+14*np.sin(X/60)),'#F7CE55');t2=tx('KIZILAY','bowlbyonesc',240,1200,730,1350,.02);t3=tx('ULUS','bowlbyonesc',930,1200,1360,1350,.02);im=ink(im,np.maximum(t2,t3),'#F6EFD9');im=ink(im,np.maximum(ln([(765,1275),(895,1275)],14),np.maximum(pg([(870,1240),(905,1275),(870,1310)]),pg([(790,1240),(755,1275),(790,1310)]))),'#D5302A');return im
@L(62,'ZAEETAVLA','Tavla tahtası, ahşap kakma renkleri','Ceviz tonlu twill','Kahvede ilk öğrenilen oyun, son bırakılan. Yirmi dört hane yerinde duruyor, pullar harf olmuş.','Gömlek, oyun kutusu, poster')
def f62():
    im=ground('twill','#4A2B1B',62);im=ink(im,rect(130,190,1470,1810,16),'#2A160D');wd=lambda c,s:np.clip(hx(c)*(1+.10*np.sin(Y/3.1+6*noise(300,s,3))+.06*noise(40,s+1,3))[...,None],0,1);fl=np.maximum(rect(170,230,785,1770),rect(815,230,1430,1770));im=mix(im,wd('#D9B07A',2),fl);w=615/6
    for h in range(2):
        for i in range(6):
            x=[170,815][h]+i*w
            for up in(0,1):
                k=(i+up+h)%2;P=[(x+4,230),(x+w-4,230),(x+w/2,880)] if up else [(x+4,1770),(x+w-4,1770),(x+w/2,1120)];im=mix(im,wd('#7A2A1E' if k else '#22473F',3+k),pg(P));im=mix(im,'#EBD6AE',band(pg(P),0,4))
    for i,(c,x,y,k) in enumerate((('Z',170+w*.5,1770-54,0),('Z',170+w*.5,1770-158,0),('A',170+w*4.5,230+54,1),('E',815+w*1.5,230+54,0),('E',815+w*1.5,230+158,0),('E',815+w*1.5,230+262,0),('Z',815+w*5.5,1770-54,1),('A',815+w*5.5,1770-158,1),('Z',815+w*2.5,1770-54,0),('Z',400,1000,0),('A',1050,985,1),('E',630,1010,0),('E',1300,1000,1))):
        R=49;d=disk(x,y,R);q=np.hypot(X-x,Y-y);h_=np.sqrt(np.clip((R-q)/9,0,1))*8-4*np.exp(-((q-R*.72)/4)**2);cc=wd('#EFE0C0' if k==0 else '#33201A',7+k);im=lay(im,shade(cc,h_,1,.36,.84,.05),d,.85,8);im=mix(im,'#33201A' if k==0 else '#EFE0C0',tx(c,'ultra',x-22,y-22,x+22,y+22))
    return im
@L(63,'ZAEEVALE','Aynalı iskambil kurgusu','Fildişi karton','Kâğıdı hangi yönden açarsan aç aynı isim çıkar. Kupa, maça, karo yerine kendi işaretimiz var: ortadan kırılmış bir kare.','Oyun kartı, tişört göğsü')
def f63():
    im=ground('felt','#1E4B3C',63);p=rect(300,260,1300,1740,56);im=lay(im,ground('paper','#F5EFDF',3),p,.95,16);R,K='#C62F35','#1B2340';u=lambda x,y,s:pg([(x-s,y-s),(x+s,y-s),(x+s,y-s*.42),(x-s*.10,y+s*.42),(x+s,y+s*.42),(x+s,y+s),(x-s,y+s),(x-s,y+s*.42),(x+s*.10,y-s*.42),(x-s,y-s*.42)]);h=np.zeros((M,N));h2=np.zeros((M,N));h=np.maximum(tx('Z','playfairdisplaysc',345,300,425,395),u(385,445,30));fr=rect(470,340,1130,1660);im=mix(im,K,band(fr,0,5));im=mix(im,K,band(fr,12,14))
    hf=np.zeros((M,N));a=np.arctan2(Y-1000,X-800);q=np.hypot(X-800,Y-1000);I=rect(490,360,1110,1000);g=tx('ZAEE','abrilfatface',500,560,1100,800,.0,False);ray=aa((.22-np.abs(a*36/6.283%1-.5))*30)*aa(q-150)*I*aa(-sdf(g)-16);bow=np.maximum(aa(10-np.abs(q-140))*I,aa(4-np.abs(q-118))*I);sm=lambda f:np.maximum(f,f[::-1,::-1]);im=mix(im,R,sm(ray)*(X>0));im=mix(im,K,sm(g));im=mix(im,'#E0A83A',disk(800,1000,112));im=mix(im,K,sm(bow));z=u(800,1000,58);im=mix(im,K,z);im=mix(im,R,sm(h));dm=np.zeros((M,N))
    for x in(560,680,920,1040):dm=np.maximum(dm,u(x,430,20))
    return mix(im,K,sm(dm))
@L(64,'ZAEEKASET','Teknik çizim, iki renk baskı','Buz yeşili penye','Kaseti kurşun kalemle sarmayı bilenler için. İki makaranın dişlisi Z ve E, bant ikisinin arasında akıyor.','Oversize tişört')
def f64():
    im=ground('jersey','#BFE0CF',64);K,R='#1D3A4A','#EF5A3C';b=rect(190,560,1410,1370,46);im=ink(im,wear(b,1,.12),K);lb=rect(260,630,1340,1140,24);im=ink(im,lb,'#F4EEDD')
    for i,c in enumerate((R,'#F3A62F','#2F8F83')):im=ink(im,rect(260,960+i*46,1340,1000+i*46)*lb,c)
    im=ink(im,tx('Zaee Mix','yellowtail',330,660,900,850,None),K);im=ink(im,np.maximum(rect(330,868,1270,873),0),K);im=ink(im,tx('A','bowlbyone',1190,670,1270,760),R);w=rect(430,890,1170,1110,110);im=ink(im,w,K);im=ink(im,band(w,0,8),'#F4EEDD')
    for x,c,rr in((560,'Z',150),(1040,'E',95)):
        im=ink(im,disk(x,1000,rr)*rect(438,898,1162,1102,102),'#5B3A2E');im=ink(im,disk(x,1000,76),'#F4EEDD');a=np.arctan2(Y-1000,X-x);q=np.hypot(X-x,Y-1000);im=ink(im,aa((q<62)*(q>50)*(np.abs(a*6/6.283%1-.5)<.16)*4.-1),K);im=ink(im,tx(c,'bowlbyone',x-28,970,x+28,1030),R)
    tr=pg([(420,1370),(480,1200),(1120,1200),(1180,1370)]);im=ink(im,band(tr,0,7),'#F4EEDD')
    for x in(560,700,900,1040):im=ink(im,disk(x,1310,20),'#F4EEDD')
    for x,y in((225,595),(1375,595),(225,1335),(1375,1335)):im=ink(im,disk(x,y,13),'#F4EEDD')
    t=stroke([(470,1372),(420,1480),(560,1560),(700,1450),(860,1530),(1000,1640),(1160,1540),(1290,1620)],9);return ink(im,t,'#5B3A2E')
@L(65,'ZAEE PARİZYEN','İnce didone, mat yaldız','Fildişi ipek dimi','Bağırmayan bir logo gerekiyordu. Kalın ile incenin farkı kalem ucuna kadar açıldı, geri kalan her şey sessizlik.','İpek etiket, davet kartı, kutu')
def f65():
    im=ground('twill','#EDE4D4',65);m=tx('ZAEE','bodonimodasc',180,840,1420,1110,.16);m=grow(m,.8);im=foil(im,m,'#8B6A3A','#DDBF8A',4,.4);l=np.maximum(rect(700,1200,900,1203),0);im=mix(im,'#8B6A3A',l);return mix(im,'#8B6A3A',tx('ANKARA','federo',660,1245,940,1280,.55))
@L(66,'ZAEEMORS','Düğüm nakış, mors alfabesi','Tuğla kırmızısı penye','İki uzun iki kısa, bir kısa bir uzun, bir kısa, bir kısa. Bilmeyen süs sanıyor, bilen adımızı okuyor.','Göğüs nakışı, kol ağzı')
def f66():
    im=ground('jersey','#A93E2C',66);m=np.zeros((M,N));y=700
    for r in('--..','.-','.','.'):
        w=sum(230 if c=='-' else 92 for c in r)+64*(len(r)-1);x=480
        for c in r:
            L_=230 if c=='-' else 92;m=np.maximum(m,rect(x,y,x+L_,y+92,46));x+=L_+64
        y+=170
    c,a=satin3(m,'#F5E6CB',90,5,60,14);im=lay(im,c,a,.8,8);return im
@L(67,'ZAEEGÖL','Su yansıması, çizgi baskı','Petrol mavisi penye','Üst yarısı duruyor, alt yarısı hep hareket ediyor. Yansıma aynı kelime ama hiçbir satırı diğerine benzemiyor.','Uzun kollu, plaj gömleği')
def f67():
    im=ground('jersey','#0E4A5C',67);g=tx('ZAEE','abrilfatface',170,520,1430,960,.0,False);im=ink(im,wear(g,1,.12),'#F6E3C0');d=(Y-985);y2=975-d*.86;am=np.clip(d,0,900)*.11;x2=X+am*np.sin(d/(12+d.clip(0)*.05)+1.5*np.sin(X/260))+.35*am*np.sin(d/9.);r=remap(g,x2,y2)*(Y>985);p=16+d.clip(0)*.03;l=aa((.40-.20*np.clip(d/520,0,1)-np.abs((d/26)%1-.5))*26+3*np.sin(X/70+d/20));im=ink(im,r*l,'#F2946B');s=aa(1.8-np.abs(Y-985))*aa(700-np.abs(X-800));im=ink(im,s,'#F6E3C0');su=disk(1130,470,96)*(1-g);return ink(im,su*0,'#F2946B')
@L(68,'ZAEEMUARE','Halka girişimi','Krem penye üstüne tek renk','İki halka seti üst üste gelince gözün kendi deseni doğar. Harfler, halkaların yarım adım kaydığı yer.','Tişört, poster')
def f68():
    im=ground('jersey','#F0E8D8',68);g=np.maximum(tx('ZA','anton',400,330,1200,980,.03,False),tx('EE','anton',400,1020,1200,1670,.03,False))>.5;q=np.hypot(X-800,Y-1000);p=23.;t=q/p+np.where(g,.5,0);w=np.where(g,.30,.17);l=aa((w-np.abs(t%1-.5))*p);l=l*aa(sdf(rect(130,190,1470,1810)));return ink(im,l,'#5A1E5C')
@L(69,'ZAEEDAĞ','Topografya çizgileri','Kum taşı ripstop','Haritadaki her çizgi aynı yüksekliği gösterir. En dik yamaçlar harflerin kenarında, zirveler tam ortasında.','Outdoor mont astarı, bandana')
def f69():
    im=ground('nylon','#C98F5E',69);g=np.maximum(tx('ZA','bowlbyone',170,360,1430,960,.0,False),tx('EE','bowlbyone',170,1040,1430,1640,.0,False));z=gf(g,24)*3.4+gf(noise(330,5,2),10)*.55+gf(noise(130,6,2),8)*.10;k=z*3.3;gy,gx=np.gradient(k);s=np.hypot(gx,gy)+1e-5;d=np.abs(k-np.round(k))/s;mj=(np.round(k)%4==0);l=aa(np.where(mj,2.9,1.5)-d);im=ink(im,l,'#3A2418');pk=[(330,520),(1090,600),(470,1330),(1130,1330)];return im
@L(70,'ZAEEKUTUP','Şişme dikiş, kapitone','Buz beyazı naylon','Montun içindeki hava harfleri de şişirdi. Hiçbir yere renk değmedi; dikiş nereyi tuttuysa harf orada bitti.','Şişme mont sırtı')
def f70():
    m=np.maximum(tx('ZA','rubikmonoone',180,380,1420,970,.0,False),tx('EE','rubikmonoone',180,1030,1420,1620,.0,False));d=sdf(m);w=78.;hin=np.sqrt(np.clip(1-(1-np.clip(d/w,0,1))**2,0,1))*70;D=np.abs((Y+0)%230-115);out_=np.minimum(115-D,np.where(d<0,-d,0));hout=np.sqrt(np.clip(1-(1-np.clip(out_/100,0,1))**2,0,1))*62;h=np.where(d>0,hin,hout);e=np.where(d>0,d,out_);an=noise(30,3,1)*np.exp(-(e/34)**2)*1.0+noise(300,4,1)*3;h=gf(h,4)+gf(an,5);im=shade(hx('#DCE8EE')*np.ones((M,N,3)),h,1,.30,.82,.22,18);im=np.where((d>0)[...,None],im*hx('#F0673C')*1.12/hx('#DCE8EE')*.92,im);im=np.clip(im*(1-.45*np.exp(-(e/4)**2))[...,None],0,1);return np.clip(im*(1+.02*np.sin(X*1.6)*np.sin(Y*1.6))[...,None],0,1)
if __name__=='__main__':go(D)
