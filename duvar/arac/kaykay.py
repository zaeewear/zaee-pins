import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFilter
from mathutils import Matrix
R=random.Random(8);rng=np.random.default_rng(8);SL='motorsport-yikamali-oversize-hoodie'
cel=simple('celik',(.50,.51,.53),.28,1);sar=(238,170,28);bey=simple('beyaz',(.80,.78,.72),.45);sy=simple('siyah',(.015,.015,.017),.6);derz=simple('derz',(.10,.095,.09),.9)
bt=kaplama('zem','concrete_floor_worn_001',2.7,(.1,.3),.45,1.75,.8,.25);dvm=kaplama('dv','concrete_wall_006',2.8,(.0,.0),.45,2.6,.9,.3)
Q0,QR,QA=3.0,2.3,math.radians(61);prof=[(-14,0),(-4,0),(1,0),(2.5,0),(2.9,0),(Q0,0)]+[(Q0+QR*math.sin(a),QR*(1-math.cos(a))) for a in np.linspace(0,QA,30)[1:]];YT,ZT=prof[-1];YW=YT+.95
s_=[0];[s_.append(s_[-1]+math.dist(prof[i],prof[i+1])) for i in range(len(prof)-1)];n=len(prof);X0,X1=-11,11
gen('rampa',[(x,y,z) for x in(X0,X1) for y,z in prof],[(i,n+i,n+i+1,i+1) for i in range(n-1)],bt,[(x,s) for x in(X0,X1) for s in s_])
yuzey((X0,YT,ZT),(X1,YT,ZT),(X1,YW+.1,ZT),(X0,YW+.1,ZT),bt,22,1.05);tel([(X0,YT,ZT+.012),(X1,YT,ZT+.012)],.030,cel)
ks=lambda s:(np.interp(s,s_,[p[0] for p in prof]),np.interp(s,s_,[p[1] for p in prof]))
def serit(x0,x1,s0,s1,m,of=.003,k=40):
    V=[];uv=[]
    for i in range(k+1):
        s=s0+(s1-s0)*i/k;y,z=ks(s);a=0 if y<Q0 else math.asin(min(1,(y-Q0)/QR));N_=(-math.sin(a),math.cos(a))
        for x,u in((x0,0),(x1,1)):V.append((x,y+N_[0]*of,z+N_[1]*of));uv.append((u,i/k))
    return gen('sr',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(k)],m,uv)
sQ=14+Q0;sT=s_[-1]
for x in(-6.6,-3.35,-.1,3.15,6.4):serit(x-.005,x+.005,10,sT,derz,.001)
for s in(sQ-.02,sQ-3.3):serit(X0,X1,s-.005,s+.005,derz,.001,2)
# ---------- boya: aşınmış ZAEE rampada
def asin_(im,g=1.,olc=5):
    w,h=im.size;a=np.zeros((h,w),'f4')
    for k,c in((5,.22),(24,.24),(90,.27),(300,.27)):
        gx=max(2,int(k*w/max(w,h)));gy=max(2,int(k*h/max(w,h)));a+=c*cv2.resize(rng.random((gy+1,gx+1)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)
    for _ in range(int(60*g)):
        x=rng.uniform(0,w);y0=rng.uniform(-.2*h,h);L_=rng.uniform(.2,.9)*h;sl=rng.normal(0,.35);cv2.line(a,(int(x),int(y0)),(int(x+sl*L_),int(y0+L_)),float(rng.uniform(.70,1.0)),int(rng.integers(1,6)),cv2.LINE_AA)
    k=1-np.clip((a-.715)/.03,0,1)*.8
    q=np.array(im);q[...,3]=(q[...,3]*k).astype('u1');return Image.fromarray(q)
def cik(ad,im,r=.6):
    fn='tex/ky_%s.png'%ad;im.save(fn);m,nt,b=mat(ad);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=r;return m
lw=3.7;c,al=logo(SL,3000,(24,23,24));T=Image.new('RGBA',c.size,(24,23,24,0));T.putalpha(al);hh=lw*c.height/c.width
serit(-lw/2+.0,lw/2+.0,sQ+.42,sQ+.42+hh*1.45,cik('rlogo',asin_(T)),.0035)
# ---------- duvar: sarı daire + dev baskı
H=5.16;yuzey((X0,YW,ZT),(X1,YW,ZT),(X1,YW,H),(X0,YW,H),dvm,22,H-ZT);kutu(X0,X1,YW-.05,YW+.35,H,H+.10,simple('hrp',(.42,.41,.39),.8),.01);yuzey((X1,YW+.3,0),(X0,YW+.3,0),(X0,YW+.3,H),(X1,YW+.3,H),dvm,22,5)
P=3600;T=Image.new('RGBA',(P,P),(*sar,0));D=ImageDraw.Draw(T);D.ellipse((20,20,P-20,P-20),fill=(*sar,255));T=asin_(T,.0);cz=3.16;rd=1.86;cx0=.0;tz=cik('daire',T,.55);yuzey((cx0-rd,YW-.004,cz-rd),(cx0+rd,YW-.004,cz-rd),(cx0+rd,YW-.004,cz+rd),(cx0-rd,YW-.004,cz+rd),tz,1,1)
f=urun(SL,3-3);w=2.10;A=f;h=w*A.height/A.width;zb=cz-h/2-.0;A.save('tex/ky_af.png')
KS=[(cx0-w/2,YW-.03,zb+h),(cx0+w/2,YW-.03,zb+h),(cx0+w/2,YW-.03,zb),(cx0-w/2,YW-.03,zb)];kutu(cx0-w/2-.05,cx0+w/2+.05,YW-.028,YW-.002,zb-.05,zb+h+.05,bey,.002);yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/ky_af.png',.8),1,1)
# küçük duvar yazıları
c,al=logo(SL,1400,(24,23,24))
for x,wd,z in((2.42,.62,4.62),):
    T=Image.new('RGBA',c.size,(24,23,24,0));T.putalpha(al);hh=wd*c.height/c.width;yuzey((x-wd/2,YW-.004,z),(x+wd/2,YW-.004,z),(x+wd/2,YW-.004,z+hh),(x-wd/2,YW-.004,z+hh),cik('kl%d'%int(x*10+90),asin_(T,.0)),1,1)
# ---------- sağda kutu + ray, solda ray
kutu(2.05,2.75,-1.0,2.2,0,.40,bt,.0);bk=simple('kutub',(.46,.44,.41),.75);kutu(2.05,2.75,-1.0,2.2,.0,.40,bk,.01);
for x in(2.05,2.75):tel([(x,-1.0,.398),(x,2.2,.398)],.020,cel)
kutu(2.045,2.0505,-1.0,2.2,.0,.39,simple('sarb',(.80,.38,.02),.5),0)
rp=simple('ray',(.72,.32,.015),.35)
tel([(-2.35,2.3,0),(-2.35,2.3,.42),(-2.35,-.6,.42),(-2.35,-.6,0)],.024,rp)
for y in(2.3,-.6):kutu(-2.43,-2.27,y-.08,y+.08,0,.012,cel,.002)
# ---------- kaykay: yan duruyor, altı bize dönük
once=set(sc.collection.objects);L2,B2=.405,.104
def hw(x):a=abs(x);return B2 if a<.30 else B2*max(0,1-((a-.30)/(L2-.30))**2.3)**(1/2.3)
def dz(x,t):a=max(0,abs(x)-.235);return .42*a**1.25*(1 if a<.0 else 1)+ .009*t*t*(1-min(1,a/.12))
nx,ny=90,16;xs=L2*np.sin(np.linspace(-math.pi/2,math.pi/2,nx+1));V=[];uv=[]
for q in(0,.0112):
    for x in xs:
        for j in range(ny+1):t=-1+2*j/ny;V.append((x,hw(x)*t,dz(x,t)+q));uv.append(((x+L2)/(2*L2),(B2-hw(x)*t)/(2*B2)))
m=ny+1;ix=lambda q,i,j:q*(nx+1)*m+i*m+j
T=Image.new('RGB',(3600,int(3600*B2/L2)),sar);D=ImageDraw.Draw(T);W_,H_=T.size
for i in range(9):D.line([(W_*.0+i*60-200,H_),(W_*.0+i*60+H_*.6-200,0)],fill=(24,23,24),width=22);D.line([(W_-i*60+200-H_*.6,H_),(W_-i*60+200,0)],fill=(24,23,24),width=22)
c,al=logo(SL,1150,(24,23,24));T.paste(c,((W_-c.width)//2,(H_-c.height)//2),al)
q=np.array(T).astype('f4');
for _ in range(110):x=rng.normal(.5,.10)*W_;y0=rng.uniform(0,H_);cv2.line(q,(int(x),int(y0)),(int(x+rng.normal(0,40)),int(y0+rng.uniform(20,240))),(205,160,105),int(rng.integers(1,4)),cv2.LINE_AA)
Image.fromarray(q.astype('u1')).save('tex/ky_bord.png');bm,nt,b=mat('bord');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/ky_bord.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.25;b.inputs['Coat Weight'].default_value=.5
gen('alt',V,[(ix(0,i,j),ix(0,i,j+1),ix(0,i+1,j+1),ix(0,i+1,j)) for i in range(nx) for j in range(ny)],bm,uv);gen('ust',V,[(ix(1,i,j),ix(1,i+1,j),ix(1,i+1,j+1),ix(1,i,j+1)) for i in range(nx) for j in range(ny)],sy)
gen('ken',V,[(ix(0,i,j),ix(0,i+1,j),ix(1,i+1,j),ix(1,i,j)) for i in range(nx) for j in(0,ny)],simple('ahs',(.60,.36,.17),.6),None,False)
def silY(x,y0,y1,z,r,m,k=40):
    ds=((0,.0),(r*.72,.0),(r,.006),(r,1),(r,0));L_=y1-y0;P_=[(.0001,0),(r-.005,0),(r-.0015,.0015),(r,.005),(r,L_-.005),(r-.0015,L_-.0015),(r-.005,L_),(.0001,L_)];t=np.linspace(0,2*np.pi,k,endpoint=False)
    return gen('sl',[(x+a*math.cos(u),y0+h_,z+a*math.sin(u)) for a,h_ in P_ for u in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(P_)-1) for i in range(k)],m)
for s in(-1,1):
    x=s*.185;kutu(x-.040,x+.040,-.028,.028,-.010,.0,cel,.003);gen('hng',[(x+a,y,z) for a,y,z in((-.022,-.024,-.010),(.022,-.024,-.010),(.022,.024,-.010),(-.022,.024,-.010),(-.011,-.056,-.046),(.011,-.056,-.046),(.011,.056,-.046),(-.011,.056,-.046))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],cel,None,False);tel([(x,-.058,-.046),(x,.058,-.046)],.0125,cel);tel([(x,-.103,-.046),(x,.103,-.046)],.004,cel);tel([(x-s*.026,0,-.008),(x-s*.012,0,-.052)],.009,sy)
    for q_ in(-1,1):silY(x,*sorted((q_*.062,q_*.096)),-.046,.0265,bey);silY(x,*sorted((q_*.0955,q_*.0975)),-.046,.011,cel)
    for a in(-.027,.027):
        for y in(-.02,.02):silY(x+a,y-.003,y+.003,-.011,.003,sy,8)
M=Matrix.Translation((-.30,.70,.1035))@Matrix.Rotation(math.radians(13),4,'Z')@Matrix.Rotation(math.radians(-90),4,'X')
for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
# ---------- palmiyeler
gv=simple('govde',(.17,.12,.08),.9);yp=simple('yap',(.12,.24,.05),.45);yp.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.0
V=[];F=[]
for i in range(46):
    a=i*2.39996+R.uniform(-.2,.2);el=1.25-1.75*(i/45)+R.uniform(-.1,.1);L_=R.uniform(1.7,2.2);p=Vector((0,0,0));d=Vector((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)));prev=None
    for j in range(34):
        p=p+d*(L_/34);d=(d+Vector((0,0,-.048))).normalized();yan=d.cross(Vector((0,0,1)));yan=(yan if yan.length>.05 else Vector((1,0,0))).normalized();u=j/33
        if j>3:
            l=.55*math.sin(math.pi*min(1,u*.86+.13))**.7
            for s in(-1,1):
                for h_ in(0,.5):
                    e=(yan*s*.82+d*.55+Vector((0,0,-.25+R.uniform(-.1,.1)))).normalized()*l;b0=p+d*(L_/34)*h_;k=len(V);w_=d*.016;V+=[b0-w_,b0+w_,b0+e*.6+w_*.8,b0+e,b0+e*.6-w_*.8];F.append((k,k+1,k+2,k+3,k+4))
pm=gen('palm',V,F,yp,None,False).data;bpy.data.objects.remove(bpy.data.objects['palm'])
for x,y,z,s in((-3.3,9.5,7.0,1.15),(-1.75,12.5,8.2,1.2),(3.0,10.2,7.4,1.15),(1.4,16,9.6,1.35),(4.4,13.5,7.6,1.2)):
    P_=egri([(x+.5,y,0),(x+.32,y,z*.5),(x,y,z)],24);tel([tuple(q) for q in P_],.12*s,gv);o=bpy.data.objects.new('p',pm);o.location=(x,y,z);o.scale=(s,)*3;o.rotation_euler=(0,0,R.uniform(0,6));sc.collection.objects.link(o)
# ---------- gök + öğlen güneşi
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];c=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,math.radians(float(os.environ.get('RZ','200'))));nt.links.new(c.outputs['Generated'],mp.inputs[0]);e_=nt.nodes.new('ShaderNodeTexEnvironment');e_.image=bpy.data.images.load(K+'ph/kloofendal_48d_partly_cloudy_puresky.hdr');nt.links.new(mp.outputs[0],e_.inputs[0]);nt.links.new(e_.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.8
l=bpy.data.lights.new('g','SUN');l.energy=6.2;l.color=(1,.93,.82);l.angle=math.radians(.55);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-3.4,-4.2,4.6))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cek((.42,-2.75,.46),(-.02,YW,2.33),37.5,float(os.environ.get('EX','-.35')),8,6.5)
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
