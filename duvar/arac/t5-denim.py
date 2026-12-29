from masa import *
random.seed(85)
duvar('concrete_floor_worn_001',1.6,(.2,.1),.55,.9,.5,kab=.08)
PW=.360;PH=PW*3750/2900;e=kagit('k5',-.075,.052,PW,PH,-1.8,.0010,(.004,.010,.012,0))
# denim numuneleri: gerçek ürün yıkaması, çapraz dokuma, saçaklı kenar
def denim(k,x,y,w,rot,z):
    N=1300;a=np.array(Image.open(f'tex/k5n{k}.png').resize((N,N),Image.LANCZOS)).astype('f4');r=np.random.default_rng(k+3);yy,xx=np.mgrid[:N,:N].astype('f4');p=N/ (w*1000)*.62
    tw=np.clip(np.sin((xx+yy)*2*np.pi/(p*2.0)+cv2.GaussianBlur(r.normal(0,1,(N,N)).astype('f4'),(0,0),6)*6),-1,1);sl=cv2.GaussianBlur(r.normal(0,1,(N,N)).astype('f4'),(0,0),sigmaX=1.3,sigmaY=16)*5;a=a*(1+.10*tw+.07*sl)[...,None]+tw[...,None].clip(0,1)*5
    e_=34;m=np.zeros((N,N),np.uint8);m[e_:-e_,e_:-e_]=255;im=Image.fromarray(m);d=ImageDraw.Draw(im);yar=a.copy();ip=np.zeros((N,N),np.uint8);I2=Image.fromarray(ip);d2=ImageDraw.Draw(I2)
    for s in range(4):
        for t in range(e_,N-e_,5):
            l=r.uniform(6,e_-2);q=r.normal(0,5);P=[(t,e_,t+q,e_-l),(t,N-e_,t+q,N-e_+l),(e_,t,e_-l,t+q),(N-e_,t,N-e_+l,t+q)][s]
            d.line(P,fill=int(r.uniform(170,255)),width=2);d2.line(P,fill=255,width=2)
    i2=np.array(I2).astype('f4')[...,None]/255*(1-m[...,None]/255.);a=a*(1-i2*.6)+np.array([214,214,208])*i2*.6
    fn=ON+f'dn{k}';o=Image.fromarray(np.uint8(a.clip(0,255)));o.putalpha(im);o.save(f'tex/{fn}.png');cloth(fn,x,y,w,w,rot,z,.0035,60)
w=.098;Y0=.262
for k,(x,y,r_) in enumerate([(.198,.300,-7),(.206,.212,5),(.196,.124,-4),(.208,.036,8),(.198,-.052,-6),(.204,-.140,4),(.118,-.262,-9),(.020,-.284,6)]):denim(k,x,y,w,r_,.0008+.0068*(k%2))
# düğme, perçin, iplik, tebeşir, mezura
bk=simple('bakir',(.62,.33,.17),.30,1);an=simple('eskipr',(.70,.52,.26),.30,1)
def dugme(x,y,m,z=0,r=.0085):
    lathe([(0,.0016),(r*.30,.0016),(r*.36,.0030),(r*.62,.0036),(r*.70,.0026),(r*.80,.0034),(r*.92,.0040),(r,.0032),(r*.98,.0010),(r*.5,0)],x,y,z,m,72)
def percin(x,y,m,z=0):lathe([(0,.0046),(.0022,.0040),(.0030,.0022),(.0056,.0020),(.0066,.0008),(.0064,0)],x,y,z,m,48)
for x,y in((-.232,-.262),(-.205,-.283),(-.236,-.300)):dugme(x,y,bk)
for x,y in((-.172,-.262),(-.182,-.303),(-.160,-.288),(-.146,-.312),(-.205,-.318)):percin(x,y,an)
OR=(.62,.24,.035)
makara(-.112,-.262,OR,24,True,z=0);makara(-.262,.318,OR,z=0) if 0 else None
tr=simple('turip',OR,.5,0,Sheen_Weight=.4);strand([Vector(p) for p in((-.088,-.262,.014),(-.062,-.258,.002),(-.040,-.285,.0008),(-.070,-.318,.0008),(-.110,-.310,.0008),(-.128,-.338,.0008),(-.095,-.356,.0008),(-.050,-.345,.0008))],.00045,tr)
tebesir(.258,-.330,64,(.86,.85,.82),0)
area((-.95,.70,.55),(0,0,0),.40,.6,21,(1,.94,.86),False);isik('photo_studio_loft_hall',.36,1.0)
cek2(e,'k5f',(.0,-.23,1.12),(.0,-.012,0),33.0,roll=0,exp=float(os.environ.get('EX','0')),f=10)
