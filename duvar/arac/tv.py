import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from mathutils import Matrix
R=random.Random(3)
AM='amore-nakisli-oversize-premium-triko-kazak'
lg=urun(AM,1).convert('L');q=np.array(lg);ys,xs=np.nonzero(q<110);lg=lg.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
pl=Image.new('RGB',(lg.width+120,lg.height+120),(9,9,10));pl.paste((205,203,198),(60,60),lg.point(lambda v:255-v));pl.save('tex/plaka.png')
duv=kaplama('duvar','plastered_wall_04',2.4,(.3,.1),.55,.40,1,.3);yuzey((-4,0,0),(4,0,0),(4,0,4),(-4,0,4),duv,8,4)
yer=kaplama('yer','dark_wood',1.5,(.2,.3),.7,.8,1,.25);yuzey((-4,-6,0),(4,-6,0),(4,0,0),(-4,0,0),yer,8,6)
sup=simple('supurgelik',(.10,.095,.088),.45);kutu(-4,4,-.018,0,0,.11,sup,.004)
sy=simple('siyahp',(.012,.012,.013),.36);gr=simple('grip',(.075,.077,.08),.42);kr=simple('krem',(.52,.47,.37),.38,0,Coat_Weight=.2);kz=simple('kirmizi',(.32,.022,.016),.3,0,Coat_Weight=.4);cr=simple('krom',(.7,.7,.72),.18,1);koy=simple('koyu',(.004,.004,.005),.6)
ah,nt,b=mat('ahsap');v=noise(nt,5,7,(1,8,26));mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.055,.022,.009,1);mx.inputs[7].default_value=(.21,.10,.042,1);nt.links.new(ramp(nt,v,.32,.68),mx.inputs[0]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.3;b.inputs['Coat Weight'].default_value=.3
EK=[];N=176
def hal(cx,cz,hw,hh,n,y):
    # köşeler eşit dağılsın diye çevre boyunca örneklenmiş yuvarlatılmış dikdörtgen
    a=np.linspace(0,2*np.pi,N,endpoint=False)+.0001;a=a-.32*np.sin(4*a)/4;r=(np.abs(np.cos(a))**n+np.abs(np.sin(a))**n)**(-1/n);return np.c_[cx+hw*r*np.cos(a),np.full(N,y),cz+hh*r*np.sin(a)]
def loft(H,m,sm=True):
    V=np.concatenate(H);F=[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(len(H)-1) for i in range(N)];return gen('l',V,F,m,None,sm)
def sil(x,z,y0,y1,r,m,k=48):
    t=np.linspace(0,2*np.pi,k,endpoint=False);c=lambda y,q:np.c_[x+q*np.cos(t),np.full(k,y),z+q*np.sin(t)];H=[c(y1,r),c(y0+.002,r),c(y0,r-.002)];V=np.r_[np.concatenate(H),[[x,y0,z]]];F=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(2) for i in range(k)]+[(2*k+i,2*k+(i+1)%k,3*k) for i in range(k)];return gen('s',V,F,m)
def tv(x,z,w,h,d,sw,ox,oz,govde,yuz,slug,i,ust,rot,yon='sag',y=-.62):
    """x: merkez, z: alt; ekran merkezi (ox,oz) gövde merkezinden kayık"""
    once=set(sc.objects);hw,hh=w/2,h/2;sh=sw*.75;n=16
    loft([hal(0,hh,hw-.012,hh-.012,n,.0),hal(0,hh,hw-.004,hh-.004,n,.002),hal(0,hh,hw,hh,n,.009),hal(0,hh,hw,hh,n,d*.55),hal(0,hh,hw-.01,hh-.01,n,d*.62),hal(0,hh+.0,hw*.72,hh*.74,n,d)],govde)
    loft([hal(0,hh,hw*.72,hh*.74,n,d),hal(0,hh,.001,.001,n,d)],sy,False)
    # yüz: dış çerçeveden ekran yuvasına
    c=.026;loft([hal(ox,hh+oz,sw/2+c,sh/2+c,8,-.001),hal(0,hh,hw-.013,hh-.013,n,-.001)],yuz,False);loft([hal(0,hh,hw-.013,hh-.013,n,-.001),hal(0,hh,hw-.013,hh-.013,n,.004)],yuz,False)
    loft([hal(ox,hh+oz,sw/2,sh/2,7,.020),hal(ox,hh+oz,sw/2+c*.35,sh/2+c*.35,7.3,.014),hal(ox,hh+oz,sw/2+c*.8,sh/2+c*.8,7.8,.001),hal(ox,hh+oz,sw/2+c,sh/2+c,8,-.001)],sy if yuz is not sy else gr)
    f=urun(slug,i);W,H=f.size;ch=int(W*.75);y0=int(ust*H);f=f.crop((0,y0,W,y0+ch));al=np.zeros((ch,W),'u1');P=hal(0,0,W/2,ch/2,7,0);cv2.fillPoly(al,[np.int32(np.c_[P[:,0]+W/2,ch/2-P[:,2]]*16)],255,cv2.LINE_AA,4);fn=f'tex/tv{len(EK)}.png';f.save(fn)
    P=hal(ox,hh+oz,sw/2+.001,sh/2+.001,7,.0195);gen('ek',np.r_[P,[[ox,.0195,hh+oz]]],[(k,(k+1)%N,N) for k in range(N)],isikli('e%d'%len(EK),K+fn,2.3),np.r_[np.c_[(P[:,0]-ox)/sw+.5,(P[:,2]-hh-oz)/sh+.5],[[.5,.5]]],False)
    # düğmeler
    if yon=='sag':
        px=(ox+sw/2+c+hw-.013)/2;gen_=hw-.013-(ox+sw/2+c);r=min(.030,gen_*.36)
        for zz in(h*.80,h*.80-r*2.7):sil(px,zz,-.004,.0,r*1.18,cr);sil(px,zz,-.022,0,r,sy);kutu(px-.0018,px+.0018,-.0245,-.021,zz-r*.1,zz+r*.86,cr,.0004)
        for k in range(11):kutu(px-gen_*.34,px+gen_*.34,-.0022,.0,h*.14+k*.0125,h*.14+k*.0125+.0055,koy,0)
        bz=h*.49
    else:
        bz=(hh+oz-sh/2-c)/2+.004;px=-hw+.075
        for k in range(5):kutu(hw-.05-k*.028,hw-.032-k*.028,-.007,0,bz-.007,bz+.007,sy if yuz is not sy else gr,.0015)
        sil(hw-.05-5*.028-.008,bz,-.003,0,.004,isikli('led',(1,.05,.03),9),24)
    bw=.052 if yon!='sag' else min(.05,gen_*.7);bh=bw*pl.height/pl.width;t=mat('plaka');nt=t[1];im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(K+'tex/plaka.png');nt.links.new(im.outputs[0],t[2].inputs['Base Color']);t[2].inputs['Roughness'].default_value=.35;yuzey((px-bw/2,-.0022,bz-bh/2),(px+bw/2,-.0022,bz-bh/2),(px+bw/2,-.0022,bz+bh/2),(px-bw/2,-.0022,bz+bh/2),t[0],1,1)
    for s in(-1,1):kutu(s*(hw-.07)-.02,s*(hw-.07)+.02,.03,.07,-.012,.002,sy,.002);kutu(s*(hw-.07)-.02,s*(hw-.07)+.02,d*.45,d*.45+.04,-.012,.002,sy,.002)
    M=Matrix.Translation((x,y,z+.012))@Matrix.Rotation(math.radians(rot),4,'Z')
    for o in set(sc.objects)-once:o.matrix_world=M@o.matrix_world
    al=Image.fromarray(al);f=f.convert('RGBA');f.putalpha(al);EK.append(([tuple(M@Vector(p)) for p in((ox-sw/2,.0195,hh+oz+sh/2),(ox+sw/2,.0195,hh+oz+sh/2),(ox+sw/2,.0195,hh+oz-sh/2),(ox-sw/2,.0195,hh+oz-sh/2))],f));return M,h
# alt sıra
tv(-.30,.0,.80,.575,.46,.560,-.085,.005,ah,sy,'silence-suzene-nakisli-oversize-yunlu-kazak',0,.02,2)
kutu(.17,.70,-.60,-.24,.012,.105,gr,.005);kutu(.20,.46,-.603,-.598,.055,.090,koy,.001);kutu(.50,.62,-.6025,-.599,.060,.084,simple('saatc',(.004,.004,.004),.1),.001)
for k,sx in enumerate((.518,.538,.566,.586)):
    for a in((0,.012),(.010,.012)):kutu(sx+a[0],sx+a[0]+.0018,-.6035,-.6028,.066,.066+a[1],isikli('dj',(.05,1,.45),4),0)
for k in range(5):kutu(.50+k*.03,.522+k*.03,-.605,-.599,.030,.040,sy,.001)
tv(.435,.105,.60,.470,.42,.445,0,.030,sy,gr,'grafik-desenli-oversize-triko-kazak',6,.012,-3,'alt',-.60)
# orta sıra
tv(-.40,.587,.56,.445,.38,.392,-.058,.0,kr,kr,'orme-ekstra-kalin-desenli-premium-triko-kazak',4,.0,-3.5,'sag',-.59)
tv(.27,.587,.70,.52,.42,.520,0,.032,gr,sy,'clean-heart-oversize-premium-triko-kazak',0,.0,2.5,'alt',-.61)
# üst
M,h=tv(.20,1.119,.44,.350,.30,.305,-.045,0,kz,sy,AM,4,.0,-4,'sag',-.56)
for s in(-1,1):o=tel([(0,.12,h+.004),(s*.20,.13,h+.40)],.0022,cr);o.matrix_world=M;o=tel([(s*.20-.001*s,.13,h+.398),(s*.2025,.13,h+.405)],.0042,cr);o.matrix_world=M
o=tel([(-.03,.12,h+.004),(.03,.12,h+.004)],.016,sy);o.matrix_world=M
# kasetler: krem televizyonun üstünde
ks=[(.014,.014,.016),(.05,.05,.052),(.30,.03,.02),(.46,.42,.33),(.02,.05,.13)]
z=1.045
for k in range(6):
    c=R.choice(ks);a=R.uniform(-5,5);o1=kutu(-.094,.094,-.0515,.0515,0,.0245,simple('kas',c,.35),.002);o2=kutu(-.080,.080,-.0522,-.0512,.004,.0205,simple('et',(.62,.60,.54),.6),0);o3=kutu(-.074,-.074+R.uniform(.05,.12),-.0526,-.052,.010,.0135,simple('mur',(.02,.03,.12),.6),0)
    for o in(o1,o2,o3):o.matrix_world=Matrix.Translation((-.45+R.uniform(-.008,.008),-.52,z))@Matrix.Rotation(math.radians(a+3),4,'Z')
    z+=.0252
# yerde kaset, kumanda, kablolar
for x,y,a,c in((-.52,-1.02,24,ks[0]),(-.40,-1.13,-12,ks[2])):
    A=[kutu(-.094,.094,-.0515,.0515,0,.0245,simple('kas',c,.35),.002),kutu(-.060,.060,-.020,.030,.0245,.0249,simple('et',(.62,.60,.54),.6),0),kutu(-.045,.03,.004,.010,.0249,.0252,simple('mur',(.02,.03,.12),.6),0)]
    for o in A:o.matrix_world=Matrix.Translation((x,y,.001))@Matrix.Rotation(math.radians(a),4,'Z')
A=[kutu(-.024,.024,-.085,.085,0,.018,sy,.004)]+[kutu(-.017+i*.0125,-.008+i*.0125,-.06+j*.016,-.050+j*.016,.017,.0205,(gr if (i+j)%5 else kz),.001) for i in range(3) for j in range(8)]
for o in A:o.matrix_world=Matrix.Translation((.30,-1.06,.001))@Matrix.Rotation(math.radians(-38),4,'Z')
kb=simple('kablo',(.010,.010,.011),.45);kb2=simple('kablo2',(.42,.40,.35),.5)
tel(egri([(.72,-.40,.05),(.80,-.55,.006),(.74,-.82,.005),(.86,-1.0,.005),(1.02,-.80,.005),(.98,-.45,.005),(1.10,-.10,.006),(1.12,-.03,.03),(1.12,-.022,.25)]),.0042,kb)
tel(egri([(-.70,-.35,.06),(-.80,-.55,.005),(-.76,-.80,.005),(-.92,-.92,.005),(-1.02,-.62,.005),(-.94,-.25,.005),(-1.04,-.04,.03),(-1.04,-.022,.25)]),.0042,kb2)
tel(egri([(.60,-.30,.95),(.70,-.33,.80),(.755,-.36,.45),(.77,-.38,.12),(.72,-.45,.02)]),.0035,kb)
for x in(1.12,-1.04):kutu(x-.042,x+.042,-.012,0,.21,.294,kr,.003);sil(x,.252,-.036,-.01,.017,sy)
# ışık: ekranlar + solda loş soğuk pencere + sağda sıcak lamba
dunya((.10,.14,.24),.12);alan((-2.6,-2.4,2.3),(0,-.5,.7),.7,1.4,34,(.55,.72,1));alan((2.4,-1.5,2.2),(.4,-.3,.8),.3,.3,22,(1,.62,.32));alan((0,-4,3),(0,-.5,.6),2.5,1,16,(.85,.9,1))
cek((-.18,-4.0,.62),(.0,-.5,.735),float(os.environ.get('FOV','30.5')),float(os.environ.get('EX','.55')),6.3,3.42)
D=oku();T=np.zeros((H0,W0,1),'f4')
for kose,im in EK:
    B,_=yapistir(D,kose,im,OUT);al=Image.merge('RGB',(im.getchannel('A'),)*3);a,_=yapistir(np.zeros_like(D),kose,al,OUT);a=a[...,:1];D=D*(1-a)+B*a;T=np.maximum(T,a)
g=D*T;k=W0/2880;G=cv2.GaussianBlur(g,(0,0),30*k)*.13+cv2.GaussianBlur(g,(0,0),150*k)*.10;D=D*T+(1-(1-D)*(1-np.clip(G,0,1)))*(1-T);yaz(D)
