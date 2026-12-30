from masa import *
random.seed(459);R=random.Random(59);rng=np.random.default_rng(59)
duvar(os.environ.get('DV','rough_linen'),1.0,(.1,.3),.12,.82,.7,kab=.05)
PW=.440;PH=PW*1650/3800;e=kagit('k59',.002,.197,PW,PH,-1.0,.0010,(.006,.0,.0,.0),.0005)
def gen(n,V,F,m,sm=True):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in V],[],[tuple(f) for f in F]);me.materials.append(m);me.polygons.foreach_set('use_smooth',[sm]*len(F));me.update();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
# --- desen: ürünün madalyonu, ızgaraya oturtulmuş
NC,NR=60,48;yy,xx=np.mgrid[:NR,:NC];x=(xx-29.5)/29.5;y=(yy-23.5)/23.5;r=np.hypot(x,y);ax,ay=abs(x),abs(y);dt=(xx+yy)%2==0
M=(r>.925)&(r<1.02)
yil=(ax/.90)**.66+(ay/.92)**.66<1.0
al_=(r<.83)&~yil;M|=al_
def uc(px,py,P):
    s=[]
    for i in range(3):(a,b),(c,d)=P[i],P[(i+1)%3];s.append((c-a)*(py-b)-(d-b)*(px-a))
    s=np.array(s);return (s>0).all(0)|(s<0).all(0)
M&=~uc(ax,ay,[(.27,.66),(.47,.60),(.33,.42)]);M&=~uc(ax,ay,[(.52,.44),(.71,.32),(.54,.24)])
M&=~((r>.72)&(r<.83)&~dt)
# --- kartlar
pit=.00325;KW=.236;KH=8*pit+.0016;AR=.0022;NK=8;kc,nt,b=mat('kart');g=noisen(nt,420,6,1,1,.6);g2=noisen(nt,16,4);nt.links.new(mixc(nt,ramp(nt,g,.3,.72,0,.8),mixc(nt,g2,(.40,.275,.150),(.50,.350,.200)),(.30,.195,.10)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.8;b.inputs['Specular IOR Level'].default_value=.25;bumps(nt,b,[(g,.3,.0003)])
delik=.00118;bas=set(sc.objects)
def kart(del_,y0,egri=0.):
    # del_: 8 satır x NX sütun bool; her hücre kare içinde yuvarlak delik
    nx=del_.shape[1];X0=-nx*pit/2;Y0=-4*pit;V=[];F=[];ix={};
    def v(px,py):
        k=(round(px*1e6),round(py*1e6))
        if k not in ix:ix[k]=len(V);V.append((px,py,0))
        return ix[k]
    mar=(KW-nx*pit)/2;mh=(KH-8*pit)/2;n=16
    for i in range(8):
        for j in range(nx):
            x0,y1=X0+j*pit,-Y0-i*pit;x1,y0_=x0+pit,y1-pit;h=pit/2
            kose=[v(x1,y1-h),v(x1,y1),v(x0+h,y1),v(x0,y1),v(x0,y1-h),v(x0,y0_),v(x0+h,y0_),v(x1,y0_)]
            if del_[i,j]:
                cx,cy=x0+h,y1-h;D=[v(cx+delik*math.cos(2*math.pi*k/n),cy+delik*math.sin(2*math.pi*k/n)) for k in range(n)]
                for k in range(8):
                    a,b_=kose[k],kose[(k+1)%8];d0,d1,d2=D[2*k],D[2*k+1],D[(2*k+2)%n];F.append((a,b_,d2,d1,d0))
            else:F.append(tuple(kose))
    # kenar payları: peg ve bağ delikleri
    xs=[X0-mar,X0]
    for s in(-1,1):
        a,b_=(X0-mar,X0) if s<0 else (-X0,-X0+mar);ys=[-Y0-i*pit/2 for i in range(17)];cx=(a+b_)/2;R0=.0031;m=32
        # büyük kılavuz deliği: çerçeveyi 32 kenarlı halkaya bağla
        K=[]
        for k in range(m):
            t=2*math.pi*k/m;K.append(v(cx+R0*math.cos(t),R0*math.sin(t)))
        cer=[(b_,y) for y in ys[::-1]] if s<0 else [(b_,-Y0),] and [(b_,y) for y in (ys[::-1] if False else [ys[-1],ys[0]])]
        if s<0:P=[(b_,y) for y in ys[::-1]]+[(a,-Y0),(a,Y0)]
        else:P=[(b_,Y0),(b_,-Y0)]+[(a,y) for y in ys]
        idx=[v(*p) for p in P];q=len(P);an=[math.atan2(p[1],p[0]-cx) for p in P]
        ni=[int(round(((t/(2*math.pi))%1)*m))%m for t in an]
        for k in range(q):
            i0,i1=ni[k],ni[(k+1)%q];seq=[i0]
            while seq[-1]!=i1:seq.append((seq[-1]+1)%m)
            F.append(tuple([idx[k],idx[(k+1)%q]]+[K[z] for z in seq[::-1]]))
    # üst ve alt pay
    for s in(-1,1):
        yy0=s*(-Y0);yk=yy0+s*mh;P=[v(X0+j*pit/2,yy0) for j in range(2*nx+1)];u=[v(X0-mar,yy0)]+P+[v(-X0+mar,yy0)];c0,c1=v(X0-mar,yk),v(-X0+mar,yk);F.append(tuple((u+[c1,c0]) if s<0 else (u[::-1]+[c0,c1])))
    V=np.array(V);V[:,2]=.0006+egri*(V[:,1]/KH*2)**2+.00025*np.sin(V[:,0]*23+y0*90)
    o=gen('kart',V,F,kc,False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.00062;q.offset=0;return o
nx=62;TT=np.zeros((NK*8,nx),bool);TT[8:8+NR,1:61]=M
# üst kart: kenar deseni, alt kart boş (çizili)
for j in range(nx):
    TT[2,j]=j%2==0;TT[3,j]=j%2==1;TT[5,j]=j%4<2
kalem=np.zeros_like(TT);sinir=int(nx*.50)
kalem[48:56,sinir:]=TT[48:56,sinir:];TT[48:56,sinir:]=False
TT[56:]=False
siyah=simple('zemin',(.006,.006,.007),.9)
YK=[]
for k in range(NK):
    y0=.108-k*(KH+AR);rot=R.gauss(0,.18);o=kart(TT[k*8:k*8+8],y0,.0006 if k<6 else .0012);o.location=(0,0,0);bpy.context.view_layer.update();yerles([o],R.gauss(0,.0003),y0,.0010,rot);YK.append(y0)
# kart altı siyah karton: delikler net okunsun
o=box(-KW/2-.007,KW/2+.007,YK[-1]-KH/2-.007,YK[0]+KH/2+.007,.0,.0011,simple('altlik',(.010,.010,.011),.85),.0003)
# --- kurşun kalemle işaretli delikler
kal=simple('kursun',(.035,.033,.032),.7);L=[]
for i,j in zip(*np.where(kalem)):
    cx,cy=(-nx/2+j+.5)*pit,YK[i//8]+(4-(i%8)-.5)*pit;rr=delik*R.uniform(.88,1.0);f=R.uniform(0,6);cu=[(cx+rr*math.cos(f+t)+R.gauss(0,.00004),cy+rr*math.sin(f+t)*R.uniform(.96,1.02),.00198+.0012*(((4-(i%8)-.5)*pit)/KH*2)**2+.00025*math.sin(cx*23+YK[i//8]*90)) for t in np.linspace(0,6.6,14)];strand(cu,.00010,kal)
# --- bağ ipleri
ipm,nt,b=mat('bagip');nt.links.new(mixc(nt,noisen(nt,900,3),(.55,.50,.42),(.80,.76,.68)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9
for xs in(-KW/2+.0045,-.0400,.0400,KW/2-.0045):
    if abs(xs)<.05:continue
    for sg in(-1,1):
        P=[]
        for k in range(NK):
            yt,yb=YK[k]+KH/2,YK[k]-KH/2;s=sg*(1 if k%2 else -1);z=.0025;zz=.0010
            P+=[(xs+.0013*s,yt+AR*.5,.0026),(xs+.0010*s,yt-.004,z+.0002),(xs-.0008*s,YK[k]+.0062,z+.0002)]
            P+=[(xs-.0008*s,YK[k]-.0062,z+.0002),(xs+.0010*s,yb+.004,z+.0002)]
        P=[(xs+R.uniform(-.006,.006),YK[0]+KH/2+.016,.0012)]+P+[(xs+R.uniform(-.004,.004),YK[-1]-KH/2-.013,.0012),(xs+.006*sg,YK[-1]-KH/2-.022,.0010)];strand(P,.00052,ipm)
bpy.context.view_layer.update();TX,TY,TR=-.072,-.080,1.3;yerles([o for o in sc.objects if o not in bas],TX,TY,.0006,TR)
def dun(p):
    a=math.radians(TR);return(TX+p[0]*math.cos(a)-p[1]*math.sin(a),TY+p[0]*math.sin(a)+p[1]*math.cos(a))
# --- zımba, tokmak
ce,nt,b=mat('celik');b.inputs['Metallic'].default_value=1;nt.links.new(mixc(nt,noisen(nt,60,5),(.36,.36,.37),(.60,.60,.61)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.28
def zimba(x,y,rot,L=.105,r=.0050):
    o=boru([(0,.0002),(.0004,r*1.02),(.0025,r*1.10),(.006,r)]+[(.012+i*.0014,r*(1.0 if i%2 else .93)) for i in range(24)]+[(.052,r),(L*.68,r),(L*.86,.0021),(L*.985,.00145),(L,.00125),(L,.00095),(L-.006,.0009)],ce,48);yerles([o],x,y,r*1.1+.0006,rot)
zimba(.126,-.118,-104);zimba(.150,-.112,-98,.098,.0043)
ah,nt,b=mat('gurgen');g=noisen(nt,46,8,.2,4);nt.links.new(mixc(nt,ramp(nt,g,.3,.7,0,1),(.40,.23,.11),(.60,.40,.22)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45;b.inputs['Coat Weight'].default_value=.15;bumps(nt,b,[(g,.2,.0005)])
def tokmak(x,y,rot):
    s=boru([(0,.0002),(.001,.0062),(.006,.0076),(.030,.0070),(.070,.0058),(.112,.0062)],ah,48);k=boru([(-.030,.0002),(-.0295,.0150),(-.027,.0170),(-.012,.0178),(.012,.0178),(.027,.0170),(.0295,.0150),(.030,.0002)],ah,64)
    from mathutils import Matrix
    k.matrix_world=Matrix.Translation((.122,0,.0100))@Matrix.Rotation(math.pi/2,4,'Z');yerles([s,k],x,y,.0080,rot)
tokmak(.200,-.262,97)
# --- iplik konileri (yatık)
def koni(x,y,rot,c0,c1,L=.076,r0=.0240,r1=.0135):
    m,nt,b=mat('koni%f'%x);w=nt.nodes.new('ShaderNodeTexWave');w.bands_direction='X';w.inputs['Scale'].default_value=260;w.inputs['Distortion'].default_value=1.2;c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],w.inputs['Vector']);nt.links.new(mixc(nt,noisen(nt,500,4),c0,c1),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;b.inputs['Sheen Weight'].default_value=.3
    bas=set(sc.objects);kt=simple('konik%f'%x,(.42,.30,.17),.8);boru([(-.005,.0002),(-.005,r0*.62),(0,r0*.60),(L,r1*.62),(L+.010,r1*.50),(L+.010,r1*.40),(L*.9,r1*.40)],kt,48);boru([(0,r0*.6),(.0005,r0*.93)]+[(.004+(L-.008)*i/30,(r0+(r1-r0)*i/30)*(1+.012*math.sin(i*1.7))) for i in range(31)]+[(L-.0005,r1*.93),(L,r1*.6)],m,80)
    # çapraz sarılmış iplik
    P=[];tr=74;n=tr*26
    for i in range(n+1):
        t=i/n;u=t*17%2;u=u if u<1 else 2-u;a=2*math.pi*tr*t;rr=(r0+(r1-r0)*u)*1.006+.0003;P.append((.003+(L-.006)*u,rr*math.cos(a),rr*math.sin(a)))
    cu=bpy.data.curves.new('sar','CURVE');cu.dimensions='3D';cu.bevel_depth=.00048;cu.bevel_resolution=2;sp=cu.splines.new('POLY');sp.points.add(n);sp.points.foreach_set('co',np.c_[np.array(P),np.ones(n+1)].astype('f4').ravel());cu.materials.append(m);sc.collection.objects.link(bpy.data.objects.new('sar',cu))
    bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],x,y,r0+.001,rot);return m
m1=koni(.112,.030,-22,(.010,.010,.011),(.028,.028,.030));m2=koni(.118,-.040,-14,(.130,.130,.135),(.230,.230,.235))
strand([(.186,-.058,.012),(.200,-.064,.004),(.214,-.080,.0014),(.206,-.100,.0014),(.186,-.104,.0014),(.176,-.118,.0014),(.184,-.132,.0014)],.00055,m2)
# --- delikten düşen karton pulları
n=150
for i in range(n):
    u=R.random()
    if u<.6:x,y=R.gauss(.108,.016),R.gauss(-.222,.016)
    else:x,y=R.uniform(.075,.18),R.uniform(-.262,-.14)
    if x<.066:continue
    o=boru([(0,.0001),(0,delik*.97),(.00055,delik*.97),(.00055,.0001)],kc,16);o.matrix_world=__import__('mathutils').Matrix.Rotation(-math.pi/2+R.gauss(0,.12),4,'Y');yerles([o],x,y,.0012+.0005*R.random(),R.uniform(0,360))
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.4,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k59f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.06')),f=10)
