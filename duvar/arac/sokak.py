import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
R=random.Random(1)
# --- pano görseli: fotoğraf olduğu gibi, altta ince beyaz şerit
f=urun('amore-nakisli-oversize-premium-triko-kazak',0);w,h=f.size;bh=int(w*.13);A=Image.new('RGB',(w,h+bh),(246,245,242));A.paste(f,(0,0));lg=Image.fromarray(__import__('kagit').al('amore-nakisli-oversize-premium-triko-kazak',1)).convert('L');q=np.array(lg);ys,xs=np.nonzero(q<110);lg=lg.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1));lw=int(w*.24);lg=lg.resize((lw,int(lw*lg.height/lg.width)),Image.LANCZOS);A.paste(Image.merge('RGB',(lg.point(lambda v:min(246,v+18)),)*3),((w-lw)//2,h+(bh-lg.height)//2));A.save('tex/sokak.png')
PW=1.42;PH=PW*A.height/A.width;x0,z0=-.30,.62;x1,z1=x0+PW,z0+PH;yp=-.165
# --- duvar, kaldırım, asfalt
tu=kaplama('tugla','brick_wall_001',1.75,(.1,.05),.6,.62,1.1,0);yuzey((-6,0,0),(6,0,0),(6,0,7),(-6,0,7),tu,12,7)
ka=kaplama('kaldirim','concrete_floor_worn_001',2.4,(.2,.4),.5,.75,.9,.25,(1.5,.50,.60));yuzey((-6,-1.55,.0),(6,-1.55,0),(6,.0,0),(-6,0,0),ka,12,1.55)
bor=kaplama('bordur','concrete_floor_worn_001',1.,(.2,.4),.4,.55,1,.4)
for i in range(13):X0,X1=-6+i*.95+.004,-6+(i+1)*.95-.004;yuzey((X0,-1.70,-.2),(X1,-1.70,-.2),(X1,-1.70,-.008),(X0,-1.70,-.008),bor,.95,.19);yuzey((X0,-1.70,-.008),(X1,-1.70,-.008),(X1,-1.688,.004),(X0,-1.688,.004),bor,.95,.02);yuzey((X0,-1.688,.004),(X1,-1.688,.004),(X1,-1.55,.004),(X0,-1.55,.004),bor,.95,.14);kutu(X0-.008,X0,-1.695,-1.55,-.2,.0,simple('dr',(.01,.01,.01),.8),0)
asf=kaplama('asfalt','asphalt_02',2.0,(.3,.1),.5,.55,1.2,.5,(.95,.36,.50));yuzey((-7,-9,-.125),(7,-9,-.125),(7,-1.7,-.125),(-7,-1.7,-.125),asf,14,7.3)
# kaldırım derzleri
dz=simple('derz',(.01,.01,.01),.8)
for i in range(16):kutu(-6+i*.78-.004,-6+i*.78+.004,-1.55,0,-.01,.0008,dz,0)
kutu(-6,6,-.784,-.776,-.01,.0008,dz,0)
# --- ışıklı pano
al=simple('alu',(.035,.036,.038),.32,.9);kn=.055
kutu(x0-kn,x1+kn,-.15,-.005,z0-kn,z1+kn,al,.008)
for a in((x0-kn,x0,z0-kn,z1+kn),(x1,x1+kn,z0-kn,z1+kn),(x0,x1,z0-kn,z0),(x0,x1,z1,z1+kn)):kutu(a[0],a[1],-.185,-.14,a[2],a[3],al,.006)
yuzey((x0,yp,z0),(x1,yp,z0),(x1,yp,z1),(x0,yp,z1),isikli('pano',K+'tex/sokak.png',float(os.environ.get('PI','3.2'))),1,1)
gen('uv',[(0,0,-9)]*3,[(0,1,2)],al)
# --- kepenk (solda), üstünde boya logo
kx0,kx1=-3.35,-.88;n=900;zz=np.linspace(0.02,2.55,n);yy=-.075-.016*np.abs(np.sin(zz*math.pi/.083))**.6;V=[];uv=[]
for x in(kx0,kx1):
    V+=[(x,y,z) for y,z in zip(yy,zz)];uv+=[((x-kx0)/(kx1-kx0),z/2.55) for z in zz]
Wd,Hd=2470,2550;rng=np.random.default_rng(4);nz=lambda k,s=4:cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(Hd//s+1,Wd//s+1)).astype('f4'),(0,0),k),(Wd,Hd))*k*3.5
C=np.array((74,80,82),'f4')*(1+.05*nz(30)[...,None]);pas=np.clip(nz(9)*.8-1.25+np.linspace(-.1,.55,Hd)[:,None],0,1)[...,None];C=C*(1-pas)+np.array((60,43,32),'f4')*pas
lm=lg.resize((1500,int(1500*lg.height/lg.width)),Image.LANCZOS);lm=1-np.array(lm).astype('f4')/255;L_=np.zeros((Hd,Wd),'f4');L_[1000:1000+lm.shape[0],480:1980]=lm;L_=np.clip(cv2.GaussianBlur(L_,(0,0),5)*1.15,0,1)
for i in range(22):
    x=R.randint(500,1960);c=np.nonzero(L_[:,x]>.9)[0]
    if len(c):y=c.max();b=R.randint(60,340);cv2.line(L_,(x,y),(x,y+b),.85,R.choice((4,6,8)),cv2.LINE_AA)
L_*=0;L_*=1-.55*np.clip(nz(3)-1.2,0,1);C=C*(1-L_[...,None])+np.array((222,220,214),'f4')*L_[...,None];Image.fromarray(np.uint8(np.clip(C,0,255))).save('tex/kepenk.png')
m,nt,b=mat('kepenk');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/kepenk.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Metallic'].default_value=.35;b.inputs['Roughness'].default_value=.36
gen('kepenk',V,[(i,n+i,n+i+1,i+1) for i in range(n-1)],m,uv);kutu(kx0-.09,kx0,-.11,0,0,2.62,al);kutu(kx1,kx1+.09,-.11,0,0,2.62,al);kutu(kx0-.12,kx1+.12,-.30,0,2.55,2.92,simple('kasa',(.10,.105,.11),.4,.5),.02);kutu(kx0,kx1,-.10,-.05,0,.07,al)
# --- yağmur borusu, kablo, sayaç kutusu
bo=simple('boru',(.045,.047,.05),.38,.6);bx=1.62;tel([(bx,-.09,.30),(bx,-.09,7)],.052,bo);tel(egri([(bx,-.09,.34),(bx,-.10,.18),(bx,-.17,.10),(bx,-.27,.07)]),.052,bo)
for z in(.75,2.2,3.6):tel([(bx,-.09,z-.025),(bx,-.09,z+.025)],.060,bo);kutu(bx-.085,bx+.085,-.05,0,z-.018,z+.018,bo)
ks=simple('kablo',(.012,.012,.012),.5);tel(egri([(x0+.35,-.02,z1+kn),(x0+.36,-.02,z1+.35),(x0+.30,-.02,z1+.9),(x0+.33,-.02,z1+2.5)]),.009,ks)
kutu(1.98,2.38,-.16,0,1.05,1.62,simple('sayac',(.13,.14,.14),.42,.4),.012);tel([(2.18,-.05,1.62),(2.18,-.05,7)],.016,bo)
# --- dubalar
db=simple('duba',(.012,.012,.013),.28,.3);sari=simple('reflektor',(.75,.72,.66),.35)
for x in(-1.45,2.62):
    tel([(x,-1.36,0),(x,-1.36,.80)],.045,db);tel([(x,-1.36,.79),(x,-1.36,.835)],.054,db);tel([(x,-1.36,.62),(x,-1.36,.69)],.0462,sari);tel([(x,-1.36,0),(x,-1.36,.02)],.075,db)
# --- mazgal
for i in range(9):kutu(.15+i*.05,.172+i*.05,-1.98,-1.76,-.13,-.118,db,.003)
kutu(.11,.15,-2.0,-1.74,-.13,-.116,db);kutu(.595,.635,-2.0,-1.74,-.13,-.116,db)
# --- birkaç yaprak ve izmarit yerine: ıslak kâğıt/yaprak
yp_=simple('yaprak',(.22,.085,.02),.35)
for i in range(26):
    x,y=R.uniform(-2.2,2.2),R.choice((R.uniform(-1.5,-.1),R.uniform(-1.95,-1.75),R.uniform(-4,-1.8)));s=R.uniform(.02,.04);a=R.uniform(0,6);z=.004 if y>-1.55 else -.120;P=[(1,0),(.5,.35),(-.3,.42),(-.9,0),(-.3,-.42),(.5,-.35)];gen('yp',[(x+s*(u*math.cos(a)-v*math.sin(a)),y+s*(u*math.sin(a)+v*math.cos(a)),z+R.uniform(0,.008)) for u,v in P],[(0,1,2,3,4,5)],yp_,smooth=False)
# --- ışık: soldan sıcak sokak lambası, sağdan uzakta kırmızı tabela, hafif mavi gece
dunya((.10,.16,.30),.10);alan((-3.4,-3.2,5.2),(-1.6,-.6,.6),.35,.35,300,(1,.60,.28));alan((5.2,-2.6,2.2),(1.5,-1.2,.2),.25,1.6,70,(1,.07,.06),True);alan((-6.5,-7,2.5),(-1,-2,0),1.5,.5,60,(.35,.6,1))
cek((-1.05,-6.1,.30),(.08,0,.62),41,float(os.environ.get('EX','.6')),8)
D=oku();D,m=yapistir(D,[(x0,yp,z1),(x1,yp,z1),(x1,yp,z0),(x0,yp,z0)],A,OUT)
# ışığın çevreye hafif taşması (fotoğrafın üstüne değil)
g=D*m;k=W0/2880;G=cv2.GaussianBlur(g,(0,0),45*k)*.16+cv2.GaussianBlur(g,(0,0),200*k)*.16;D=D*m+(1-(1-D)*(1-np.clip(G,0,1)))*(1-m)
yaz(D)
