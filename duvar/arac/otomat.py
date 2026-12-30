import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
R=random.Random(9);rng=np.random.default_rng(9);SL='star-premium-beanie'
UR=['star-premium-beanie','premium-snapback-cap','union-jack-desenli-premium-beanie','zs-tasli-oversize-double-zip-hoodie','cherry-kiss-tasli-oversize-tisort','dis-desenli-premium-beanie','blade-star-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti','777-premium-baggy-ayarlanabilir-paca-esofman-alti','basic-ayarlanabilir-paca-baggy-esofman-alti']
CW,CH=.205,.275
def kart(sl):
    f=urun(sl,0);q=np.array(f).astype('i2');ys,xs=np.nonzero(q.min(2)<225);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();w,h=x1-x0,y1-y0;s=max(w/CW,h/CH)*1.16;W,H=int(s*CW),int(s*CH);A=Image.new('RGB',(W,H),tuple(int(v) for v in np.median(q[:30].reshape(-1,3),0)));A.paste(f,(int(W/2-(x0+x1)/2),int(H/2-(y0+y1)/2)));return A
# duvar ve zemin
m=kaplama('duvar','plastered_wall_04',2.6,(.2,.1),0,1.,.8,.15);nt=m.node_tree;b=nt.nodes['Principled BSDF'];l0=b.inputs['Base Color'].links[0].from_socket;g=nt.nodes.new('ShaderNodeRGBToBW');nt.links.new(l0,g.inputs[0]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.60,.285,.030,1);mx.inputs[7].default_value=(.83,.45,.065,1);nt.links.new(ramp(nt,g.outputs[0],.15,.75),mx.inputs[0]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85
yuzey((-5,0,0),(5,0,0),(5,0,5),(-5,0,5),m,10,5)
z_=kaplama('zemin','concrete_floor_worn_001',2.6,(.3,.2),.8,1.25,.8,.2);yuzey((-6,-9,0),(6,-9,0),(6,0,0),(-6,0,0),z_,12,9);kutu(-5,5,-.035,0,0,.11,simple('supurgelik',(.50,.22,.03),.7),.006)
# otomat gövdesi
kz=simple('kirmizi',(.52,.012,.014),.20);kz.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.5;sy=simple('siyah',(.012,.012,.013),.3);kr=simple('krom',(.76,.76,.77),.14,1);ck=simple('celik',(.45,.46,.47),.32,1);bey=simple('beyaz',(.80,.79,.76),.35);las=simple('lastik',(.02,.02,.02),.6)
W2,D0,D1,Z0,Z1=.60,-.92,-.10,.07,2.06
wx0,wx1,wz0,wz1=-.50,.245,.60,1.72
yf=D0
kutu(-W2,-W2+.03,D0+.02,D1,Z0,Z1,kz,.012);kutu(W2-.03,W2,D0+.02,D1,Z0,Z1,kz,.012);kutu(-W2,W2,D0+.02,D1,Z1-.03,Z1,kz,.012);kutu(-W2,W2,D1-.03,D1,Z0,Z1,kz,.004);kutu(-W2+.01,W2-.01,D0+.05,D1,Z0,wz0-.03,kz,0);kutu(wx1+.02,W2-.02,D0+.05,D1-.02,Z0,Z1-.02,kz,0)
# kapı: pencere etrafında çerçeve parçaları
for q in((-W2,wx0,Z0,Z1),(wx1,W2,Z0,Z1),(wx0,wx1,wz1,Z1),(wx0,wx1,Z0,wz0)):kutu(q[0]-(0 if q[0]==-W2 else .001),q[1]+(0 if q[1]==W2 else .001),yf,yf+.045,q[2],q[3],kz,.0)
for q in((wx0-.014,wx1+.014,wz0-.014,wz0),(wx0-.014,wx1+.014,wz1,wz1+.014),(wx0-.014,wx0,wz0,wz1),(wx1,wx1+.014,wz0,wz1)):kutu(q[0],q[1],yf-.007,yf+.02,q[2],q[3],kr,.003)
for sx in(-1,1):
    for y in(D0+.12,D1-.10):tel([(sx*.5,y,0),(sx*.5,y,Z0+.01)],.028,las)
# başlık: beyaz logo kabartma
PL,o_=logo_cizgi(SL);lw=.62;lx=(wx0+wx1)/2
def harf(cx,z,lw,m,ext=.004,y=None):
    for P in PL:
        c=bpy.data.curves.new('h','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=ext;c.bevel_depth=.0006;q=c.splines.new('POLY');q.points.add(len(P)-1);[setattr(a,'co',(-lw/2+u*lw,o_*lw/2-v*lw,0,1)) for a,(u,v) in zip(q.points,P)];q.use_cyclic_u=True;c.materials.append(m);o=bpy.data.objects.new('h',c);o.location=(cx,(yf if y is None else y)-ext,z);o.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(o)
harf(lx,(wz1+Z1)/2+.005,lw,bey)
# iç: beyaz, LED'li
ic=simple('ic',(.86,.86,.84),.5);yuzey((wx0,D0+.52,wz0-.02),(wx1,D0+.52,wz0-.02),(wx1,D0+.52,wz1+.02),(wx0,D0+.52,wz1+.02),ic,1,1)
for x in(wx0-.002,wx1+.002):yuzey((x,D0+.04,wz0-.02),(x,D0+.52,wz0-.02),(x,D0+.52,wz1+.02),(x,D0+.04,wz1+.02),ic,1,1)
yuzey((wx0,D0+.04,wz0-.018),(wx1,D0+.04,wz0-.018),(wx1,D0+.52,wz0-.018),(wx0,D0+.52,wz0-.018),ic,1,1);yuzey((wx0,D0+.04,wz1+.018),(wx1,D0+.04,wz1+.018),(wx1,D0+.52,wz1+.018),(wx0,D0+.52,wz1+.018),ic,1,1)
led=isikli('led',(1,.97,.92),9)
for x in(wx0+.006,wx1-.006):tel([(x,D0+.055,wz0),(x,D0+.055,wz1)],.005,led)
rz=[wz0+.05+i*.365 for i in range(3)][::-1];cx_=[wx0+(wx1-wx0)*(i+.5)/3 for i in range(3)];EK=[];k=0
et=simple('etiket',(.85,.84,.80),.4);sr=simple('fiyat',(.75,.50,.02),.4)
seg={'A':'abcefg','B':'cdefg','C':'adef','1':'bc','2':'abged','3':'abgcd'}
def rakam(ch,gx,gz,y,s,m):
    w,h=s*.62,s*.5;r=s*.07
    S={'a':(gx,gx+w,gz+h-r,gz+h+r),'g':(gx,gx+w,gz-r,gz+r),'d':(gx,gx+w,gz-h-r,gz-h+r),'f':(gx-r,gx+r,gz,gz+h),'b':(gx+w-r,gx+w+r,gz,gz+h),'e':(gx-r,gx+r,gz-h,gz),'c':(gx+w-r,gx+w+r,gz-h,gz)}
    for q in seg[ch]:a=S[q];kutu(a[0],a[1],y-.0006,y,a[2],a[3],m,0)
for r,z in enumerate(rz):
    kutu(wx0,wx1,D0+.085,D0+.52,z-.012,z,ck,.001);kutu(wx0,wx1,D0+.080,D0+.086,z-.034,z+.002,et,.001)
    for c,x in enumerate(cx_):
        im=kart(UR[k]);k+=1
        # sarmal
        t=np.linspace(0,2*np.pi*7,240);tel([(x+.078*math.sin(a),D0+.105+.36*a/(14*np.pi),z+.084-.078*math.cos(a)) for a in t],.0022,kr)
        yc=D0+.150;fn=f'tex/ot{k}.png';im.save(fn);m,nt,b=mat('ot%d'%k);tt=nt.nodes.new('ShaderNodeTexImage');tt.image=bpy.data.images.load(K+fn);nt.links.new(tt.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.4
        for n in range(3):kutu(x-CW/2,x+CW/2,yc+n*.075,yc+n*.075+.030,z+.004,z+.004+CH,bey,.002)
        yuzey((x-CW/2+.001,yc-.0005,z+.005),(x+CW/2-.001,yc-.0005,z+.005),(x+CW/2-.001,yc-.0005,z+.003+CH),(x-CW/2+.001,yc-.0005,z+.003+CH),m,1,1);EK.append(([(x-CW/2,yc-.0005,z+.004+CH),(x+CW/2,yc-.0005,z+.004+CH),(x+CW/2,yc-.0005,z+.004),(x-CW/2,yc-.0005,z+.004)],im))
        kutu(x-.036,x+.036,D0+.0785,D0+.081,z-.030,z-.002,sr,.001);rakam('ABC'[r],x-.017,z-.016,D0+.0785,.016,sy);rakam('123'[c],x+.006,z-.016,D0+.0785,.016,sy)
alan(((wx0+wx1)/2,D0+.10,wz1+.012),((wx0+wx1)/2,D0+.2,wz0),.70,.08,5,(1,.98,.95));alan(((wx0+wx1)/2,D0+.05,1.16),((wx0+wx1)/2,D0+.5,1.16),.7,1.05,3.2,(1,.98,.95)).visible_glossy=False
# cam
m=bpy.data.materials.new('cam');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();oo=nt.nodes.new('ShaderNodeOutputMaterial');mx=nt.nodes.new('ShaderNodeMixShader');fr=nt.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.35;tr=nt.nodes.new('ShaderNodeBsdfTransparent');gl=nt.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.01;nt.links.new(fr.outputs[0],mx.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(gl.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],oo.inputs[0]);yuzey((wx0,yf+.010,wz0),(wx1,yf+.010,wz0),(wx1,yf+.010,wz1),(wx0,yf+.010,wz1),m,1,1)
# sağ panel: ekran, tuş takımı, kart okuyucu, jeton
px=(wx1+W2)/2+.005;kutu(px-.105,px+.105,yf-.008,yf+.01,.98,1.66,sy,.008);am=isikli('ekran',(.25,1,.55),2.2);kutu(px-.080,px+.080,yf-.0095,yf-.007,1.54,1.62,simple('lcd',(.01,.03,.02),.1),.002);rakam('B',px-.032,1.58,yf-.0095,.046,am);rakam('2',px+.010,1.58,yf-.0095,.046,am)
for i in range(4):
    for j in range(3):kutu(px-.066+j*.048,px-.066+j*.048+.036,yf-.016,yf-.006,1.46-i*.048,1.46-i*.048+.034,ck if (i,j)!=(3,2) else simple('yesil',(.03,.35,.10),.35),.004)
kutu(px-.070,px+.070,yf-.026,yf-.004,1.13,1.255,simple('kart',(.03,.032,.036),.25),.010);kutu(px-.05,px+.05,yf-.028,yf-.025,1.185,1.190,isikli('kl',(.2,.5,1),3),0);kutu(px-.045,px+.045,yf-.020,yf-.006,1.02,1.09,ck,.005);kutu(px-.003,px+.003,yf-.022,yf-.018,1.035,1.075,sy,0)
kutu(px-.055,px+.055,yf-.006,yf+.01,.78,.90,ck,.005);kutu(px-.040,px+.040,yf-.008,yf-.004,.795,.855,sy,.004);harf(px,1.84,.17,bey,.003)
# ürün alma kapağı
kutu(wx0,wx1,yf-.006,yf+.02,.20,.47,sy,.010);kutu(wx0+.03,wx1-.03,yf-.016,yf-.004,.225,.445,simple('kapak',(.045,.045,.05),.18),.008);kutu(wx0+.20,wx1-.20,yf-.024,yf-.014,.405,.425,kr,.004)
kutu(-W2+.03,W2-.03,yf+.02,yf+.05,0.02,Z0+.01,las,0)
# yanda küçük saksı ve tabure
def cev(x,y,prof,m,k=64):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('cv',np.concatenate([np.c_[x+r*np.cos(t),y+r*np.sin(t),np.full(k,z)] for r,z in prof]),[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(prof)-1) for i in range(k)],m)
sx_,sy_=-1.12,-.52;tk=simple('toprakkap',(.70,.69,.65),.6);cev(sx_,sy_,[(.001,.002),(.115,.002),(.125,.012),(.165,.30),(.166,.315),(.152,.315),(.148,.27),(.001,.27)],tk);cev(sx_,sy_,[(.15,.272),(.001,.285)],simple('toprak',(.05,.03,.02),.95))
kk=simple('kaktus',(.055,.16,.055),.6);dk=simple('diken',(.65,.60,.45),.6)
def kaktus(P,r):
    P=[np.array(p) for p in egri(P,10)];n=len(P);nr=12;ks=nr*6;V=[]
    for i,p in enumerate(P):
        t=P[min(i+1,n-1)]-P[max(i-1,0)];t/=np.linalg.norm(t);u=np.cross(t,(0,1,0));u/=np.linalg.norm(u);v=np.cross(t,u);e=(n-1-i)/(n-1)*np.linalg.norm(P[-1]-P[0]);rr=r*math.sqrt(max(0,1-max(0,1-e/r)**2)) if e<r else r
        for j in range(ks):a=j/ks*2*math.pi;V.append(p+(u*math.cos(a)+v*math.sin(a))*rr*(1+.10*math.cos(a*nr)))
        if i%2==0 and rr>r*.3:
            for j in range(nr):
                a=j/nr*2*math.pi;d=u*math.cos(a)+v*math.sin(a);q=p+d*rr*1.09
                for _ in range(3):tel([tuple(q),tuple(q+(d+rng.normal(0,.6,3))*.013)],.0005,dk)
    gen('kaktus',V,[(i*ks+j,i*ks+(j+1)%ks,(i+1)*ks+(j+1)%ks,(i+1)*ks+j) for i in range(n-1) for j in range(ks)],kk)
kaktus([(sx_,sy_,.26),(sx_+.004,sy_,.6),(sx_-.004,sy_,.95),(sx_,sy_,1.24)],.072);kaktus([(sx_+.05,sy_,.62),(sx_+.15,sy_,.64),(sx_+.185,sy_,.76),(sx_+.185,sy_,.98)],.044);kaktus([(sx_-.05,sy_,.78),(sx_-.13,sy_,.80),(sx_-.16,sy_,.90),(sx_-.16,sy_,1.06)],.038)
# palmiye gölgesi (kadraj dışında)
pm=simple('palm',(.05,.12,.03),.6);V=[];Fc=[]
G=Vector((-.60,-.52,.60)).normalized()
def dal(c,ang,L_):
    c=np.array(c);d=np.array((math.cos(ang),0,math.sin(ang)));n=np.array((-d[2],0,d[0]))
    for i in range(19):
        u=i/18;p=c+d*L_*u+np.array((0,0,-.35*L_*u*u))
        for s in(-1,1):
            ln=L_*.42*math.sin(math.pi*(.12+.85*u))**.7;e=p+(n*s*.82+d*(.35+.75*u))*ln+np.array((0,0,-.10*ln));b_=len(V);w=d*.032;V.extend([p-w,p+w,e]);Fc.append((b_,b_+1,b_+2))
for tgt,ang,L_ in(((-2.15,0,2.62),-.02,1.75),((-1.95,0,1.98),-.55,1.25),((1.95,0,2.75),3.75,1.35)):
    c=Vector(tgt)+G*2.6;dal(tuple(c),ang,L_)
gen('palmiye',V,Fc,pm,None,False)
dunya((.62,.76,1),.75);l=bpy.data.lights.new('g','SUN');l.energy=5.2;l.angle=math.radians(.55);l.color=(1,.90,.74);o=bpy.data.objects.new('g',l);o.rotation_euler=(-G).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cek((.62,-4.9,1.30),(-.16,-.5,1.12),31.5,float(os.environ.get('EX','-.45')),9,4.2)
D=oku()
for ks,im in EK:D,_=yapistir(D,ks,im,OUT)
yaz(D)
