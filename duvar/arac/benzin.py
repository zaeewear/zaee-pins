import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
from mathutils import Matrix, noise as mn
R=random.Random(9);UR=['heaven-nakisli-oversize-premium-sweatshirt','keep-it-real-nakisli-oversize-premium-sweatshirt'];SL=UR[0]
F_='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def boya(ad,c,r=.25):m=simple(ad,c,r);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Coat Weight'].default_value=.8;b.inputs['Coat Roughness'].default_value=.05;return m
nane=boya('nane',(.19,.52,.42));krem=boya('krem',(.80,.74,.62));mercan=boya('mercan',(.80,.15,.075));sy=simple('siyah',(.016,.016,.018),.45);kr=simple('krom',(.78,.78,.78),.1,1);bey=simple('beyaz',(.80,.79,.75),.5);cam=simple('cam',(.015,.022,.026),.03)
def res(ad,im,q,r=.4):
    fn='tex/bz_%s.png'%ad;im.save(fn);m,nt,b=mat(ad);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r
    if im.mode=='RGBA':nt.links.new(t.outputs[1],b.inputs['Alpha'])
    return yuzey(q[3],q[2],q[1],q[0],m,1,1)
def yk(cx,cy,w,d,z0,z1,M_,n=6,k=64,sivri=.05):
    V=[];lev=[(z0,.97),(z0+sivri*.4,1),(z1-sivri,1),(z1-sivri*.3,.975),(z1,.90)]
    for z,s in lev:
        for j in range(k):a=2*math.pi*j/k;c,q=math.cos(a),math.sin(a);r=(abs(c)**n+abs(q)**n)**(-1/n);V.append((cx+w/2*r*c*s,cy+d/2*r*q*s,z))
    return gen('yk',V,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(lev)-1) for j in range(k)]+[tuple(range((len(lev)-1)*k,len(lev)*k))],M_)
def halka(cx,cy,w,d,z,r,M_,n=6,k=80):
    P=[]
    for j in range(k):a=2*math.pi*j/k;c,q=math.cos(a),math.sin(a);s=(abs(c)**n+abs(q)**n)**(-1/n);P.append((cx+w/2*s*c,cy+d/2*s*q,z))
    tel(P,r,M_,True)
EK=[]
def pompa(x,sl,ana,no,yon):
    d=.52;w=.80;y0=0;on=-d/2
    yk(x,y0,w*.92,d*.92,.15,.30,sy);yk(x,y0,w,d,.28,1.86,ana,sivri=.10);halka(x,y0,w*1.005,d*1.005,.31,.012,kr)
    # ürün afişi
    f=urun(sl,0);W=f.width;H=min(f.height,int(W*1.20));A=f.crop((0,0,W,H));pw=.65;ph=pw*H/W;zb=.385;yy=on-.012;kutu(x-pw/2-.022,x+pw/2+.022,on-.011,on+.05,zb-.022,zb+ph+.022,kr,.006);q=[(x-pw/2,yy,zb+ph),(x+pw/2,yy,zb+ph),(x+pw/2,yy,zb),(x-pw/2,yy,zb)];res('af%d'%no,A,q);EK.append((q,A))
    # sayaç penceresi
    z0,z1=1.235,1.68;kutu(x-.29,x+.29,on-.016,on+.05,z0,z1,kr,.012);kutu(x-.268,x+.268,on-.018,on+.0,z0+.022,z1-.022,bey,.004)
    T=Image.new('RGB',(1400,1050),(238,231,214));D=ImageDraw.Draw(T);c,al=logo(SL,620,(26,26,28));T.paste(c,((1400-c.width)//2,95),al);g=ImageFont.truetype(F_,170)
    for i,(t,ya) in enumerate((('0034','LİTRE'),('2027','TL'))):
        Y=360+i*330;D.rounded_rectangle((170,Y,930,Y+235),18,fill=(20,21,23))
        for j,ch in enumerate(t):X=195+j*183;D.rounded_rectangle((X,Y+22,X+160,Y+213),10,fill=(44,45,48));wd=D.textlength(ch,font=g);D.text((X+80-wd/2,Y+14),ch,font=g,fill=(244,240,228));D.line((X,Y+117,X+160,Y+117),fill=(16,16,18),width=4)
        D.text((975,Y+68),ya,font=ImageFont.truetype(F_,92),fill=(26,26,28))
    a,b_=.262,.196;zc=(z0+z1)/2;yq=on-.0186;res('say%d'%no,T,[(x-a,yq,zc+b_),(x+a,yq,zc+b_),(x+a,yq,zc-b_),(x-a,yq,zc-b_)],.3)
    # küre tabela
    tel([(x,y0,1.84),(x,y0,1.93)],.075,kr);t=np.linspace(0,2*np.pi,96,endpoint=False);rr=.262;cz=1.93+rr-.01
    kat=((.07,1),(.085,.93),(.092,.80));k=96
    for s in(-1,):
        V=[(x+rr*q_*math.cos(u),y0+s*h,cz+rr*q_*math.sin(u)) for h,q_ in((-.07,1),)+kat for u in t];gen('kur',V,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(3) for i in range(k)],bey);gen('kap',[(x+rr*.80*math.cos(u),-.092,cz+rr*.80*math.sin(u)) for u in t],[tuple(range(k))],bey,None,False)
    for h in(-.071,):tel([(x+(rr+.004)*math.cos(u),y0+h,cz+(rr+.004)*math.sin(u)) for u in t],.013,mercan if ana is nane else nane,True)
    T=Image.new('RGBA',(900,900),(0,0,0,0));c,al=logo(SL,680,(26,26,28));T.paste(c,((900-c.width)//2,(900-c.height)//2),al);u=rr*.80;res('ku%d'%no,T,[(x-u,-.0932,cz+u),(x+u,-.0932,cz+u),(x+u,-.0932,cz-u),(x-u,-.0932,cz-u)],.4)
    # hortum ve tabanca
    s=yon;xs=x+s*(w/2);kutu(*sorted((xs-s*.01,xs+s*.05)),-.07,.07,1.13,1.42,kr,.012)
    gx=xs+s*.095;kutu(gx-.022,gx+.022,-.035,.035,1.20,1.40,sy,.014);tel(egri([(gx,-.01,1.38),(gx+s*.015,-.05,1.45),(gx+s*.02,-.13,1.44),(gx+s*.02,-.21,1.36)]),.013,kr);tel(egri([(gx,.03,1.36),(gx+s*.0,.085,1.30),(gx,.075,1.20)]),.008,sy)
    tel(egri([(gx,.0,1.21),(gx+s*.02,-.01,1.02),(gx+s*.10,-.06,.55),(gx+s*.06,-.10,.255),(gx-s*.0,-.02,.26),(xs+s*.03,.05,.55),(xs+s*.02,.10,.80),(xs-s*.02,.10,.86)],16),.0165,sy);tel([(xs-s*.03,.10,.86),(xs+s*.012,.10,.86)],.03,kr)
pompa(-.66,UR[0],nane,0,-1);pompa(.66,UR[1],krem,1,1)
# --- ada, zemin
bt=kaplama('ada','concrete_floor_worn_001',2,(.1,.3),.5,1.35,.8,.2);kutu(-1.75,1.75,-.62,.62,0,.13,simple('bord',(.62,.60,.55),.8),.03);yuzey((-1.71,-.58,.1305),(1.71,-.58,.1305),(1.71,.58,.1305),(-1.71,.58,.1305),bt,3.4,1.2)
for i in range(18):
    a=-1.75+3.5*i/18
    if i%2==0:kutu(a,a+3.5/18,-.6235,-.60,.022,.108,mercan,0)
zm=kaplama('zemin','asphalt_02',3.2,(.2,.1),.4,1.55,.8,.3);yuzey((-40,-9,0),(40,-9,0),(40,60,0),(-40,60,0),zm,80,69)
# --- bina: beyaz seramik, nane kuşak
by=5.4;fy=by;ser,nt,b=mat('ser');uv=nt.nodes.new('ShaderNodeUVMap');br=nt.nodes.new('ShaderNodeTexBrick');br.offset=0;br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=.22;br.inputs['Row Height'].default_value=.22;br.inputs['Mortar Size'].default_value=.004;br.inputs['Color1'].default_value=(.80,.79,.74,1);br.inputs['Color2'].default_value=(.76,.75,.71,1);br.inputs['Mortar'].default_value=(.42,.41,.38,1);nt.links.new(uv.outputs[0],br.inputs[0]);nt.links.new(br.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.18;bu=nt.nodes.new('ShaderNodeBump');bu.invert=True;bu.inputs['Strength'].default_value=.4;bu.inputs['Distance'].default_value=.004;nt.links.new(br.outputs[1],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
BX0,BX1,BH=-3.6,3.9,3.45;yuzey((BX0,by,0),(BX1,by,0),(BX1,by,BH),(BX0,by,BH),ser,BX1-BX0,BH);kutu(BX0,BX1,by+.02,by+5,0,BH,bey,0)
kutu(BX0-.35,BX1+.35,by-.95,by+5.2,BH-.02,BH+.30,krem,.05);kutu(BX0-.352,BX1+.352,by-.955,by-.90,BH+.06,BH+.14,nane,.0);kutu(BX0-.352,BX1+.352,by-.955,by-.90,BH+.17,BH+.21,mercan,.0)
kutu(BX0-.004,BX1+.004,by-.012,by,.0,.50,nane,0)
def pen(x0,x1,z0,z1,nk):
    kutu(x0,x1,by-.03,by-.01,z0,z1,cam,0)
    for i in range(nk+1):x=x0+(x1-x0)*i/nk;kutu(x-.03,x+.03,by-.07,by,z0-.03,z1+.03,kr,.005)
    for z in(z0,z1):kutu(x0-.03,x1+.03,by-.07,by,z-.03,z+.03,kr,.005)
pen(-3.1,-.55,.95,2.75,3);pen(1.55,3.5,.95,2.75,2);pen(-.05,1.05,.03,2.75,1);tel([(.95,by-.12,1.0),(.95,by-.12,1.6)],.016,kr)
T=Image.new('RGB',(900,360),(204,62,38));D=ImageDraw.Draw(T);g=ImageFont.truetype(F_,190);D.rectangle((22,22,878,338),outline=(246,238,222),width=9);D.text(((900-D.textlength('AÇIK',font=g))/2,62),'AÇIK',font=g,fill=(246,238,222));res('acik',T,[(.22,by-.045,1.98),(.78,by-.045,1.98),(.78,by-.045,1.755),(.22,by-.045,1.755)])
# çatı harfleri
PL,o_=logo_cizgi(SL);lw=2.75;hz=BH+.66+o_*lw/2
for P in PL:
    c=bpy.data.curves.new('h','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.07;c.bevel_depth=.006;p=c.splines.new('POLY');p.points.add(len(P)-1);[setattr(a,'co',(-lw/2+u*lw,o_*lw/2-v*lw,0,1)) for a,(u,v) in zip(p.points,P)];p.use_cyclic_u=True;c.materials.append(mercan);o=bpy.data.objects.new('h',c);o.location=(.1,by-.62,hz);o.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(o)
for x in np.linspace(-1.1,1.3,7):tel([(x,by-.55,BH+.28),(x,by-.55,BH+.86)],.018,kr)
# --- lastik yığını, saksıda kaktüs
las=simple('lastik',(.022,.022,.023),.75)
def tor(x,y,z,R_,r):
    k,m_=72,20;V=[]
    for i in range(k):
        a=2*math.pi*i/k
        for j in range(m_):
            b_=2*math.pi*j/m_;c_,s_=math.cos(b_),math.sin(b_);f_=(abs(c_)**4+abs(s_)**4)**-.25;dis=.004*(1 if (i%3==0 and c_>.75) else 0);V.append((x+(R_+(r-dis)*c_*f_)*math.cos(a),y+(R_+(r-dis)*c_*f_)*math.sin(a),z+r*.95*s_*f_))
    gen('las',V,[(i*m_+j,((i+1)%k)*m_+j,((i+1)%k)*m_+(j+1)%m_,i*m_+(j+1)%m_) for i in range(k) for j in range(m_)],las)
for i in range(4):tor(2.35+R.uniform(-.02,.02),4.35+R.uniform(-.02,.02),.095+i*.19,.23,.098)
# --- gökyüzü, güneş
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];c=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,math.radians(float(os.environ.get('RZ','230'))));nt.links.new(c.outputs['Generated'],mp.inputs[0]);e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(K+'ph/kloofendal_48d_partly_cloudy_puresky.hdr');nt.links.new(mp.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.9
l=bpy.data.lights.new('g','SUN');l.energy=3.3;l.color=(1,.90,.76);l.angle=math.radians(.6);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-4.2,-6,4.6))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cek((-.42,-5.0,1.02),(.02,0,1.58),35.5,float(os.environ.get('EX','-.05')),11,4.75)
D=oku()
for q,im in EK:D,_=yapistir(D,q,im,OUT)
yaz(D)
