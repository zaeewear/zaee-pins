import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
from mathutils import Matrix
R=random.Random(31);SL='ozel-seri-aion-nakisli-oversize-zipp-hoodie';FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def ahsap(ad,c1,c2,eks,r=.3):
    m,nt,b=mat(ad);s=[13,13,13];s[eks]=.7;L=nt.links;n=noise(nt,2.4,9,s);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*c1,1);mx.inputs[7].default_value=(*c2,1);L.new(ramp(nt,n,.33,.68),mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;return m
C1,C2=(.10,.040,.014),(.27,.125,.050);wx=ahsap('wx',C1,C2,0);wz=ahsap('wz',C1,C2,2)
sy=simple('siyah',(.018,.018,.020),.45);sy2=simple('siyah2',(.035,.036,.040),.38);cel=simple('celik',(.55,.55,.57),.28,1);alt=simple('altin',(.80,.54,.21),.22,1);bey=simple('beyaz',(.75,.74,.70),.4);kon=simple('konsol',(.055,.057,.064),.42)
def torna_v(pr_,k):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return [(r*math.cos(a),r*math.sin(a),h) for r,h in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)]
def torna(M,pr_,m,k=48):V,F=torna_v(pr_,k);o=gen('tn',V,F,m);o.matrix_world=M;return o
def kop(me,M):o=bpy.data.objects.new('i',me);o.matrix_world=M;sc.collection.objects.link(o);return o
def T_(x,y,z):return Matrix.Translation((x,y,z))
# ---------- konsol (yerel: x, s ileri, h yukarı)
MK=T_(0,-.62,.80)@Matrix.Rotation(math.radians(13),4,'X');L_=1.24;W2=1.75
def kk(*a,m=None,bv=.0):o=kutu(*a,m,bv);o.matrix_world=MK;return o
kk(-W2,W2,0,L_,-.06,0,m=kon);kk(-W2,W2,-.10,0,-.07,.012,m=wx,bv=.012)
for s in(-1,1):kk(*sorted((s*W2,s*(W2+.045))),-.10,L_+.02,-.10,.05,m=wx,bv=.01)
DUG={}
for ad,c in(('gri',(.20,.21,.22)),('kir',(.50,.025,.02)),('mav',(.02,.10,.42)),('yes',(.03,.26,.10)),('sar',(.62,.36,.03)),('krm',(.62,.58,.50))):
    m=simple('d_'+ad,c,.35);V,F=torna_v([(.0105,0),(.0105,.003),(.0082,.004),(.0074,.017),(.0066,.0185),(.0001,.0185)],20);o=gen('dg_'+ad,V,F,m);DUG[ad]=o.data;bpy.data.objects.remove(o)
V=[(-.0009,.001,.0187),(.0009,.001,.0187),(.0009,.0072,.0187),(-.0009,.0072,.0187)];o=gen('cz',V,[(0,1,2,3)],bey,None,False);CZ=o.data;bpy.data.objects.remove(o)
def fad(c,ad):
    m=simple('f_'+ad,c,.4);V=[(-.008,-.015,0),(.008,-.015,0),(.008,.015,0),(-.008,.015,0),(-.007,-.013,.011),(.007,-.013,.011),(.007,-.003,.008),(-.007,-.003,.008),(.007,.003,.008),(-.007,.003,.008),(.007,.013,.011),(-.007,.013,.011)]
    o=gen('fd_'+ad,V,[(0,1,5,4),(4,5,6,7),(7,6,8,9),(9,8,10,11),(3,11,10,2),(0,4,7,9,11,3),(1,2,10,8,6,5)],m,None,False);d=o.data;bpy.data.objects.remove(o);return d
FD=[fad(c,a) for c,a in(((.62,.60,.56),'b'),((.55,.03,.025),'k'),((.05,.05,.055),'s'))]
LED=[isikli('led%d'%i,c,s) for i,(c,s) in enumerate((((.05,1,.18),5),((1,.55,.05),6),((1,.05,.03),7),((.08,.35,1),6)))]
def tab(x,y,w,h,m,z=.0015):o=gen('q',[(x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z)],[(0,1,2,3)],m,None,False);o.matrix_world=MK
P=.0565;N=60;koyu=simple('yuva',(.004,.004,.005),.6);cizg=simple('cizg',(.22,.23,.25),.5)
ROW=[(.47,'krm'),(.53,'gri'),(.60,'yes'),(.655,'yes'),(.725,'mav'),(.78,'mav'),(.85,'kir'),(.92,'sar'),(.98,'gri'),(1.05,'gri'),(1.11,'krm')]
for c in range(N):
    x=(c-(N-1)/2)*P
    if abs(x)>W2-.03:continue
    tab(x+P/2,L_/2,.0010,L_-.04,cizg,.0006)
    if (c//10)%2==0:tab(x,L_/2,P-.002,L_-.06,simple('ser',(.075,.078,.088),.42) if 'ser' not in bpy.data.materials else bpy.data.materials['ser'],.0004)
    tab(x,.17,.0035,.215,koyu,.001)
    for k in range(9):tab(x-.0125,.075+k*.024,.006,.0009,cizg,.0011)
    kop(FD[1 if c%10==9 else 0 if c%2 else 2 if c%7==3 else 0],MK@T_(x,.09+.17*max(0,min(1,.55+.28*math.sin(c*.55)+R.uniform(-.22,.22))),.002))
    lv=R.randint(4,14)
    for k in range(14):tab(x+.0165,.075+k*.0145,.0042,.0085,LED[0 if k<9 else 1 if k<12 else 2] if k<lv else koyu,.0012)
    for q,mm in((.325,2),(.355,1),(.385,0),(.415,3)):
        kk(x-.0085,x+.0085,q-.0085,q+.0085,.0,.0055,m=LED[mm] if R.random()<(.13 if mm!=0 else .42) else sy2,bv=.0008)
    for q,a in ROW:
        M=MK@T_(x,q,.0)@Matrix.Rotation(R.uniform(-2.2,2.2) if R.random()<.6 else 0,4,'Z');kop(DUG[a],M);kop(CZ,M)
# ---------- ibre köprüsü
BY,BZ=.60,1.125;kutu(-W2-.045,W2+.045,BY-.02,BY+.22,BZ-.12,BZ+.20,kon,.012);kutu(-W2-.05,W2+.05,BY-.03,BY+.24,BZ+.20,BZ+.225,wx,.008)
def vu(i,a):
    T=Image.new('RGB',(600,420),(255,206,128));D=ImageDraw.Draw(T);g=ImageFont.truetype(FB,40);cx,cy=300,470;r=330
    D.arc((cx-r,cy-r,cx+r,cy+r),220,293,fill=(20,16,12),width=7);D.arc((cx-r,cy-r,cx+r,cy+r),293,320,fill=(190,20,14),width=16)
    for k,t in enumerate(('20','10','7','5','3','0','3')):
        an=math.radians(222+k*16);p=lambda q:(cx+q*math.cos(an),cy+q*math.sin(an));D.line([p(r),p(r+26)],fill=(20,16,12) if k<5 else (190,20,14),width=6);D.text(p(r+58),t,font=g,fill=(20,16,12) if k<5 else (190,20,14),anchor='mm')
    D.text((300,300),'VU',font=ImageFont.truetype(FB,64),fill=(20,16,12),anchor='mm');an=math.radians(a);D.line([(cx,cy),(cx+345*math.cos(an),cy+345*math.sin(an))],fill=(15,10,8),width=8);fn='tex/vu%d.png'%i;T.save(fn);return isikli('vu%d'%i,K+fn,1.15)
VM=[vu(i,R.uniform(238,300)) for i in range(7)]
for i in range(12):
    x=(i-5.5)*.262
    if i in(5,6):continue
    kutu(x-.098,x+.098,BY-.028,BY-.018,BZ-.045,BZ+.115,sy,.004);yuzey((x-.086,BY-.0285,BZ-.028),(x+.086,BY-.0285,BZ-.028),(x+.086,BY-.0285,BZ+.092),(x-.086,BY-.0285,BZ+.092),VM[i%7],1,1);kutu(x+.072,x+.082,BY-.03,BY-.022,BZ+.099,BZ+.107,LED[2 if i%3==0 else 0],0)
T=Image.new('RGB',(1500,420),(8,8,10));c,al=logo(SL,1150,(255,240,220));T.paste(c,((1500-c.width)//2,(420-c.height)//2),al);T.save('tex/ky2.png');yuzey((-.215,BY-.022,BZ-.02),(.215,BY-.022,BZ-.02),(.215,BY-.022,BZ+.10),(-.215,BY-.022,BZ+.10),isikli('kl',K+'tex/ky2.png',2.2),1,1)
# ---------- monitör hoparlörler
def hop(x,yaw):
    once=set(sc.collection.objects);w,h,d=.27,.43,.26;kutu(-w/2,w/2,0,d,0,h,simple('hk',(.020,.020,.022),.35),.012);RX=Matrix.Rotation(math.pi/2,4,'X')
    torna(T_(0,-.001,.155)@RX,[(.118,0),(.118,.006),(.106,.009),(.100,.004),(.093,.003)],sy2);torna(T_(0,-.001,.155)@RX,[(.093,.004),(.086,.010),(.078,.003)],sy);torna(T_(0,-.001,.155)@RX,[(.078,.003),(.036,-.024)],simple('koni',(.72,.66,.50),.7));torna(T_(0,-.001,.155)@RX,[(.036,-.024),(.026,-.010),(.0001,-.006)],sy)
    torna(T_(0,-.001,.345)@RX,[(.050,0),(.050,.005),(.030,-.006),(.016,-.010)],sy2);torna(T_(0,-.001,.345)@RX,[(.016,-.010),(.011,-.001),(.0001,.003)],alt);kutu(.09,.098,-.003,.002,.40,.404,LED[3],0)
    M=T_(x,BY-.01,BZ+.227)@Matrix.Rotation(math.radians(yaw),4,'Z')
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
hop(-.92,16);hop(.98,-16)
# ---------- cam duvarı
Y=1.10;X2=1.52;Z0,Z1=1.34,2.62;kp=simple('duvar',(.030,.032,.040),.85)
for q in((-4,-X2,0,4),(X2,4,0,4),(-X2,X2,0,Z0),(-X2,X2,Z1,4)):kutu(q[0],q[1],Y,Y+.22,q[2],q[3],kp,0)
for x in np.arange(-3.6,3.7,.115):
    if abs(x)>X2+.10:kutu(x-.028,x+.028,Y-.032,Y,1.0,4,wz,.003)
    else:kutu(x-.028,x+.028,Y-.032,Y,Z1+.10,4,wz,.003)
for q in((-X2-.07,-X2+.02,Z0-.07,Z1+.07),(X2-.02,X2+.07,Z0-.07,Z1+.07)):kutu(q[0],q[1],Y-.05,Y+.24,q[2],q[3],wz,.008)
for q in((-X2,X2,Z0-.07,Z0+.02),(-X2,X2,Z1-.02,Z1+.07)):kutu(q[0],q[1],Y-.05,Y+.24,q[2],q[3],wx,.008)
cm,nt,b=mat('cm');b.inputs['Base Color'].default_value=(.8,.9,1,1);b.inputs['Roughness'].default_value=.0;b.inputs['Alpha'].default_value=.05;yuzey((-X2,Y+.12,Z0),(X2,Y+.12,Z0),(X2,Y+.12,Z1),(-X2,Y+.12,Z1),cm,1,1)
# KAYITTA levhası
kutu(-.27,.27,Y-.12,Y-.03,2.745,2.905,sy,.012);T=Image.new('RGB',(1000,280),(60,2,2));D=ImageDraw.Draw(T);g=ImageFont.truetype(FB,158);t='KAYITTA';w=sum(D.textlength(ch,font=g)+18 for ch in t)-18;x=(1000-w)/2
for ch in t:D.text((x,140),ch,font=g,fill=(255,70,44),anchor='lm');x+=D.textlength(ch,font=g)+18
T.save('tex/kyt.png');yuzey((-.25,Y-.1215,2.757),(.25,Y-.1215,2.757),(.25,Y-.1215,2.893),(-.25,Y-.1215,2.893),isikli('kyt',K+'tex/kyt.png',5),1,1)
# ---------- kabin: akustik sünger duvar
YA=3.55;sn=simple('sunger',(.075,.075,.085),.95);g_=.20;V=[];F=[]
nx,nz=30,19;x0=-nx*g_/2
for i in range(nx):
    for j in range(nz):
        a,b_=x0+i*g_,-.1+j*g_;yat=(i+j)%2
        for k in range(4):
            s0,s1=k*g_/4,(k+1)*g_/4;sm=(s0+s1)/2;n=len(V)
            if yat:V+=[(a+u,YA-h,b_+v) for u,v,h in((0,s0,0),(g_,s0,0),(g_,sm,.05),(0,sm,.05),(g_,s1,0),(0,s1,0))]
            else:V+=[(a+u,YA-h,b_+v) for u,v,h in((s0,0,0),(s0,g_,0),(sm,g_,.05),(sm,0,.05),(s1,g_,0),(s1,0,0))]
            F+=[(n,n+1,n+2,n+3),(n+3,n+2,n+4,n+5)]
gen('sun',V,F,sn,None,False)
for s in(-1,1):yuzey((s*2.9,Y+.2,0),(s*2.9,YA,0),(s*2.9,YA,4),(s*2.9,Y+.2,4),sn,1,1)
yuzey((-3,Y,0),(3,Y,0),(3,YA,0),(-3,YA,0),wx,1,1);yuzey((-3,Y,3.65),(3,Y,3.65),(3,YA,3.65),(-3,YA,3.65),kp,1,1)
# ürün
f=urun(SL,0);bh=int(f.width*.12);A=Image.new('RGB',(f.width,f.height+bh),(18,18,22));A.paste(f,(0,0));c,al=logo(SL,int(f.width*.28),(245,240,232));A.paste(c,((A.width-c.width)//2,f.height+(bh-c.height)//2),al);A.save('tex/kyaf.png')
w=1.34;h=w*A.height/A.width;zb=1.02;yp=YA-.12;KS=[(-w/2,yp,zb+h),(w/2,yp,zb+h),(w/2,yp,zb),(-w/2,yp,zb)];kutu(-w/2-.03,w/2+.03,yp+.004,yp+.05,zb-.03,zb+h+.03,sy,.006);yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/kyaf.png',.8),1,1)
# renkli tüpler
mg=isikli('mg',(1,.045,.38),9);cy=isikli('cy',(.06,.22,1),11)
for x,m,c in((-1.42,mg,(1,.05,.38)),(1.52,cy,(.07,.22,1))):
    tel([(x,YA-.16,.3),(x,YA-.16,3.2)],.020,m);alan((x*1.0,YA-.75,1.8),(x*.9,YA,1.8),1.2,2.6,75,c).visible_glossy=False
alan((-2.4,2.0,3.2),(-1,3.4,1.6),.8,.8,40,(1,.05,.42)).visible_glossy=False;alan((2.4,2.0,3.2),(1.2,3.4,1.6),.8,.8,40,(.08,.25,1)).visible_glossy=False
# mikrofon
mx,my,mz=.86,1.95,1.80;kf=simple('kafes',(.62,.62,.64),.38,1)
torna(T_(mx,my,mz-.10),[(.0001,0),(.024,.001),(.026,.006),(.026,.095),(.027,.098)],cel);torna(T_(mx,my,mz),[(.028,0),(.029,.004),(.029,.055),(.027,.070),(.020,.083),(.010,.089),(.0001,.090)],kf)
for z in(.004,.030,.055):tel([(mx+.0295*math.cos(a),my+.0295*math.sin(a),mz+z) for a in np.linspace(0,6.28,48,endpoint=False)],.0016,cel,True)
for i in range(18):a=i/18*6.283;tel([(mx+.0293*math.cos(a),my+.0293*math.sin(a),mz+.004),(mx+.0293*math.cos(a),my+.0293*math.sin(a),mz+.055)],.0005,sy)
for z in(-.085,.015):tel([(mx+.062*math.cos(a),my+.062*math.sin(a),mz+z) for a in np.linspace(0,6.28,60,endpoint=False)],.0032,sy,True)
for i in range(8):a=i/8*6.283;b_=a+math.pi/8;tel([(mx+.062*math.cos(a),my+.062*math.sin(a),mz-.085),(mx+.030*math.cos(b_),my+.030*math.sin(b_),mz-.035),(mx+.062*math.cos(a+math.pi/4),my+.062*math.sin(a+math.pi/4),mz+.015)],.0010,sy)
tel([(mx+.062,my,mz-.09),(mx+.10,my,mz-.05),(mx+.62,my+.15,mz+.10)],.009,cel);tel([(mx+.44,my+.10,0),(mx+.44,my+.10,mz+.05)],.012,cel)
px,py=mx-.03,my-.17;tel([(px+.075*math.cos(a),py,mz+.03+.075*math.sin(a)) for a in np.linspace(0,6.28,60,endpoint=False)],.0045,sy,True);pm,nt,b=mat('pop');b.inputs['Base Color'].default_value=(.01,.01,.01,1);b.inputs['Alpha'].default_value=.45;gen('pop',[(px+.075*math.cos(a),py,mz+.03+.075*math.sin(a)) for a in np.linspace(0,6.28,48,endpoint=False)],[tuple(range(48))],pm,None,False);tel(egri([(px+.07,py,mz+.0),(px+.16,py+.05,mz-.12),(mx+.30,my+.03,mz-.03),(mx+.44,my+.10,mz-.04)],8),.004,sy)
alan((.35,1.45,2.45),(mx,my,mz),.3,.3,7,(1,.82,.62)).visible_glossy=False;alan((1.45,1.5,2.0),(mx,my,mz),.25,.5,5,(1,.85,.7))
# ---------- kontrol odası ışığı
alan((0,.05,2.95),(0,.1,.9),2.6,.35,15,(1,.76,.50)).visible_glossy=False;alan((-2.6,-.6,1.9),(0,.2,.95),.6,1.0,14,(1,.10,.45));alan((2.6,-.6,1.9),(0,.2,.95),.6,1.0,14,(.12,.30,1))
dunya((.4,.45,.7),.03)
cek((.22,-2.10,1.90),(.0,1.1,1.655),42.5,float(os.environ.get('EX','.35')),5,4.2)
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
