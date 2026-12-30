import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
from mathutils import Matrix
R=random.Random(3);SL='vintage-oversize-parlak-deri-ceket'
sy=simple('siyah',(.016,.015,.016),.28);sy.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.6
pr=simple('pirinc',(.76,.50,.20),.2,1);kr=simple('krom',(.75,.75,.75),.1,1);bey=simple('beyaz',(.75,.71,.65),.35);
cv,nt,b=mat('ceviz');L=nt.links;n1=noise(nt,3.2,8,(1,16,16));n2=noise(nt,14,6,(.5,22,22));ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.45;L.new(n2,ad.inputs[0]);L.new(n1,ad.inputs[2]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.045,.018,.008,1);mx.inputs[7].default_value=(.27,.125,.052,1);L.new(ramp(nt,ad.outputs[0],.50,.95),mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.38
b=cv.node_tree.nodes['Principled BSDF'];b.inputs['Coat Weight'].default_value=.5;b.inputs['Coat Roughness'].default_value=.12
def cam_(ad,c,r=.02):m,nt,b=mat(ad);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.45;return m
# --- kadife perde
kd,nt,b=mat('kadife');b.inputs['Base Color'].default_value=(.010,.018,.070,1);b.inputs['Roughness'].default_value=.85;b.inputs['Sheen Weight'].default_value=1;b.inputs['Sheen Roughness'].default_value=.35;b.inputs['Sheen Tint'].default_value=(.30,.42,1,1);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.15;bu.inputs['Distance'].default_value=.002;nt.links.new(noise(nt,260,3),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
from mathutils import noise as mn
nx,nz=900,60;V=[]
for j in range(nz):
    z=-.02+3.5*j/(nz-1)
    for i in range(nx):
        x=-2.6+5.2*i/(nx-1);f=x*13+1.6*mn.noise((x*1.3,z*.12,0))+.25*mn.noise((x*3,z*.6,2));V.append((x+.018*math.sin(2*f),.42+.085*math.sin(f)+.018*math.sin(2.3*f+z*.3)+.02*mn.noise((x*4,z*.8,5)),z))
gen('perde',V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)],kd)
ze=kaplama('ze','dark_wood',1.6,(0,0),.7,.7,.6,.1);yuzey((-4,-4,-.02),(4,-4,-.02),(4,1,-.02),(-4,1,-.02),ze,8,5)
# --- makyaj masası (üst z=.78)
TZ=.78;kutu(-1.02,1.02,-.62,.10,TZ-.05,TZ,cv,.008);kutu(-.98,.98,-.58,.06,TZ-.24,TZ-.05,cv,.006)
for x0,x1 in((-.95,-.34),(-.31,.31),(.34,.95)):
    kutu(x0,x1,-.592,-.57,TZ-.225,TZ-.065,cv,.005);bpy.ops.mesh.primitive_uv_sphere_add(radius=.016,location=((x0+x1)/2,-.612,TZ-.145),segments=28,ring_count=16);o=bpy.context.object;o.data.materials.append(pr);[setattr(p,'use_smooth',True) for p in o.data.polygons];tel([((x0+x1)/2,-.60,TZ-.145),((x0+x1)/2,-.588,TZ-.145)],.007,pr)
for x in(-.93,.93):
    for y in(-.53,.0):tel([(x,y,TZ-.24),(x*1.0,y,0)],.022,pr)
# --- ampullü ayna; yansıma = ürün fotoğrafı
f=urun(SL,0);Wf=f.width;Hf=min(f.height,int(Wf*1.36));A=f.crop((0,0,Wf,Hf));PW=.98;PH=PW*Hf/Wf;MB=TZ+.10;A.save('tex/ku.png')
fr=.115;x1=PW/2+fr;zt=MB+PH+fr;zb=MB-fr+.03
for q in((-x1,-PW/2,zb,zt),(PW/2,x1,zb,zt),(-PW/2,PW/2,MB+PH,zt),(-PW/2,PW/2,zb,MB)):kutu(q[0],q[1],-.075,.0,q[2],q[3],sy,.007)
for a,b_ in(((-PW/2,MB),(-PW/2,MB+PH)),((PW/2,MB),(PW/2,MB+PH)),((-PW/2,MB+PH),(PW/2,MB+PH)),((-PW/2,MB),(PW/2,MB))):tel([(a[0],-.076,a[1]),(b_[0],-.076,b_[1])],.006,pr)
kutu(-x1,x1,-.02,.03,zb,zt,sy,.004)
yp=-.060;m=isikli('ayna',K+'tex/ku.png',.85);KS=[(-PW/2,yp,MB+PH),(PW/2,yp,MB+PH),(PW/2,yp,MB),(-PW/2,yp,MB)];yuzey(KS[3],KS[2],KS[1],KS[0],m,1,1)
kutu(-x1-.10,x1+.10,-.10,.06,TZ,zb,sy,.006)
amp=isikli('ampul',(1,.70,.40),10)
def ampul(x,z):
    tel([(x,-.076,z),(x,-.092,z)],.021,pr);tel([(x,-.09,z),(x,-.104,z)],.015,pr);bpy.ops.mesh.primitive_uv_sphere_add(radius=.031,location=(x,-.130,z),segments=32,ring_count=20);o=bpy.context.object;o.data.materials.append(amp);[setattr(p,'use_smooth',True) for p in o.data.polygons]
n=7
for i in range(n):
    z=MB+.06+(PH-.12+.06)*i/(n-1)
    for s in(-1,1):ampul(s*(PW/2+fr/2),z)
for i in range(5):ampul(-.36+.72*i/4,MB+PH+fr/2)
# ZAEE harfleri aynanın üstünde
PL,o_=logo_cizgi(SL);lw=.50
for P in PL:
    c=bpy.data.curves.new('h','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.012;c.bevel_depth=.0015;p=c.splines.new('POLY');p.points.add(len(P)-1);[setattr(a,'co',(-lw/2+u*lw,o_*lw/2-v*lw,0,1)) for a,(u,v) in zip(p.points,P)];p.use_cyclic_u=True;c.materials.append(pr);o=bpy.data.objects.new('h',c);o.location=(0,-.03,zt+.022+o_*lw/2);o.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(o)
# --- masa üstü
def torna(x,y,z,pr_,M_,k=56):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('tn',[(x+r*math.cos(a),y+r*math.sin(a),z+h) for r,h in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],M_)
# fırça kabı
fx,fy=-.76,-.30;torna(fx,fy,TZ,[(.001,.002),(.046,.002),(.048,.006),(.048,.125),(.045,.125),(.044,.01),(.001,.01)],pr)
kil=[simple('kil%d'%i,c,.9) for i,c in enumerate(((.05,.025,.015),(.40,.24,.13),(.02,.02,.022)))]
for i in range(8):
    a=i*.785+.2;rr=.030;bx,by=fx+rr*.4*math.cos(a),fy+rr*.4*math.sin(a);tx,ty=fx+(.05+R.uniform(0,.025))*math.cos(a),fy+(.05)*math.sin(a);L_=R.uniform(.19,.26);P=np.array;p0=P((bx,by,TZ+.012));p1=P((tx,ty,TZ+L_));d=(p1-p0)/np.linalg.norm(p1-p0);w=R.uniform(.007,.017)
    tel([tuple(p0),tuple(p1)],.0042,(sy,bey,cv)[i%3]);tel([tuple(p1-d*.03),tuple(p1+d*.004)],.0062,pr)
    # kıl ucu
    k=24;u_=np.cross(d,(0,1,0.01));u_/=np.linalg.norm(u_);v_=np.cross(d,u_);V=[]
    pf=((.45,0),(.85,.35),(1,.7),(.85,1.1),(.5,1.4),(.02,1.52))
    for r,h in pf:V+=[tuple(p1+d*h*.026+(u_*math.cos(q)+v_*math.sin(q))*w*r) for q in np.linspace(0,2*np.pi,k,endpoint=False)]
    gen('kl',V,[(j*k+q,j*k+(q+1)%k,(j+1)*k+(q+1)%k,(j+1)*k+q) for j in range(len(pf)-1) for q in range(k)],kil[i%3])
# parfüm şişeleri ve kavanozlar
ca=cam_('camb',(.95,.80,.55));cb=cam_('camk',(.80,.42,.14))
def sise(x,y,w,h,M_,kap):
    kutu(x-w/2,x+w/2,y-w*.32,y+w*.32,TZ+.001,TZ+h,M_,.010);tel([(x,y,TZ+h),(x,y,TZ+h+.016)],.012,pr);kutu(x-.018,x+.018,y-.018,y+.018,TZ+h+.014,TZ+h+.052,kap,.003)
    kutu(x-w*.30,x+w*.30,y-w*.32-.0008,y-w*.32,TZ+h*.34,TZ+h*.62,simple('etiket',(.72,.66,.54),.6),0)
sise(.60,-.30,.105,.135,cb,sy);sise(.755,-.36,.085,.100,ca,pr)
for x,y,r,h,M_ in((.47,-.44,.036,.034,bey),(.40,-.36,.028,.045,sy),(-.60,-.42,.040,.030,bey),(-.50,-.50,.030,.026,sy)):torna(x,y,TZ,[(.001,.001),(r*.96,.001),(r,.004),(r,h*.52)],M_);torna(x,y,TZ,[(r*1.03,h*.52),(r*1.03,h*.97),(r*.98,h),(.001,h)],pr if M_ is sy else kr)
# allık paleti
kutu(-.27,-.06,-.52,-.40,TZ,TZ+.010,sy,.003)
for i,c in enumerate(((.55,.18,.12),(.62,.34,.22),(.30,.09,.07),(.72,.50,.36),(.45,.22,.13),(.18,.07,.05))):
    x=-.232+(i%3)*.067;y=-.49+(i//3)*.055;torna(x,y,TZ+.0101,[(.001,.0012),(.021,.0012),(.024,.0004)],simple('al%d'%i,c,.7));tel([(x+.024*math.cos(a),y+.024*math.sin(a),TZ+.011) for a in np.linspace(0,2*np.pi,40,endpoint=False)],.0015,pr,True)
# kulis kartı: ayna köşesinden sarkan ip ve kart
kw,kh=.115,.17;T=Image.new('RGB',(690,1020),(232,170,48));D=ImageDraw.Draw(T);D.rectangle((0,0,690,250),fill=(18,18,22));c,al=logo(SL,430,(245,238,225));T.paste(c,((690-c.width)//2,(250-c.height)//2+10),al);F_='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
for t,y,s in(('KULİS',430,150),('GİRİŞ KARTI',610,66),('MART 2027',860,52)):ft=ImageFont.truetype(F_,s);D.text(((690-D.textlength(t,font=ft))/2,y),t,font=ft,fill=(18,18,22))
D.rectangle((90,740,600,748),fill=(18,18,22));T.save('tex/kart.png');m,nt,b=mat('kart');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/kart.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.18
kx=-x1-.115;kz=1.36;ky=-.05;a=math.radians(5);U=np.array((math.cos(a),0,math.sin(a)));Vv=np.array((-math.sin(a),0,math.cos(a)));O=np.array((kx,ky,kz));q=lambda u,v,y=0:tuple(O+U*u+Vv*v+np.array((0,y,0)))
gen('kr2',[q(-kw/2-.004,-kh/2-.004,.002),q(kw/2+.004,-kh/2-.004,.002),q(kw/2+.004,kh/2+.004,.002),q(-kw/2-.004,kh/2+.004,.002)],[(0,1,2,3)],bey,None,False);yuzey(q(-kw/2,-kh/2),q(kw/2,-kh/2),q(kw/2,kh/2),q(-kw/2,kh/2),m,1,1)
top=(-x1+.012,-.083,zt-.02);ip=simple('ip',(.012,.012,.016),.6);pc=q(0,kh/2+.035)
for dx in(-.010,.012):tel(egri([pc,(kx+dx*1.6-.004,ky-.012,kz+.40),(kx+.05+dx,-.07,zt-.20),(top[0]+dx-.02,-.086,zt-.03),(top[0]+dx+.02,-.04,zt+.006)]),.0042,ip)
tel([pc,q(0,kh/2-.004,-.003)],.006,kr)
# --- sandalye sırtı önde değil; sağda askılık ve kılıf içinde kıyafet siluetleri yerine güller
vz=cam_('vazo',(.93,.96,.95));gx,gy=.80,-.12;torna(gx,gy,TZ+.001,[(.001,0),(.040,0),(.046,.01),(.044,.10),(.034,.17),(.040,.20),(.037,.20),(.031,.17),(.040,.10),(.041,.012),(.001,.010)],vz)
gul=simple('gul',(.80,.70,.58),.6);gul.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.15;ys=simple('yes',(.03,.10,.03),.5)
def cicek(c,ax,s):
    ax=Vector(ax).normalized();rot=ax.to_track_quat('Z','Y').to_matrix();c=Vector(c)
    for i in range(26):
        t=i/25;th=i*2.4;op=.12+1.0*t**1.2;V=[];n,m_=9,9;Rr=s*(.16+.62*t)
        for a in range(n):
            u=a/(n-1)
            for b_ in range(m_):
                v=(b_/(m_-1)-.5)*(1.9-.7*t);r=Rr*math.sin(min(1.45,.45+u*(.5+op)))*(.55+.6*u);h=s*(.62*u*(1.1-.55*t)-.30*t)+s*.05*math.cos(v*3)*u-s*.10*t*u**4;curl=1+.10*u**6;V.append(tuple(c+rot@Vector((r*curl*math.cos(th+v*(1-.25*u**3)),r*curl*math.sin(th+v*(1-.25*u**3)),h-s*.10*(abs(b_/(m_-1)-.5)*2)**3*u))))
        gen('pt',V,[(a*m_+b_,a*m_+b_+1,(a+1)*m_+b_+1,(a+1)*m_+b_) for a in range(n-1) for b_ in range(m_-1)],gul)
for dx,dy,h,s in((-.075,-.03,.33,.052),(.045,-.05,.36,.055),(.00,.03,.42,.052),(.115,.0,.30,.048),(-.03,-.075,.27,.046)):
    c=(gx+dx,gy+dy,TZ+h);tel(egri([(gx-dx*.15,gy-dy*.1,TZ+.02),(gx+dx*.10,gy+dy*.1,TZ+.18),c]),.0032,ys);cicek(c,(dx*3,dy*3-.25,.8),s)
    for _ in range(2):
        a=R.uniform(0,6.28);p=np.array((gx+dx*.6,gy+dy*.6,TZ+h*.78));d=np.array((math.cos(a),math.sin(a)*.7,.25));e=np.cross(d,(0,0,1));V=[]
        for i in range(9):
            u=i/8;w=.018*math.sin(math.pi*u**.8);c0=p+d*u*.075+np.array((0,0,-.03*u*u));V+=[c0-e*w+(0,0,.004),c0,c0+e*w+(0,0,.004)]
        gen('yp',V,[(i*3+j,i*3+j+1,i*3+j+4,i*3+j+3) for i in range(8) for j in(0,1)],ys)
# --- ışık
for x in(-.60,.60):o=alan((x,-.22,MB+PH/2),(x*.7,-3,MB+PH/2-.6),.10,PH,9,(1,.72,.44));o.visible_glossy=False
o=alan((0,-.24,zt-.05),(0,-1.0,0),1.0,.10,9,(1,.74,.46));o.visible_glossy=False
for s in(-1,1):alan((s*(x1+.03),.03,MB+PH/2),(s*2.2,.5,MB+PH/2),.06,PH,7,(1,.68,.38)).visible_glossy=False
alan((-2.4,-2.6,2.7),(0,-.1,1),1.0,1.0,45,(1,.86,.70));alan((2.6,-1.6,1.4),(0,0,1.2),.6,1.8,12,(.42,.55,1))
dunya((.35,.42,.8),.06)
CP=bpy.data.collections.new('harf')
for o in sc.collection.objects:
    if o.name.startswith('h') and o.type=='CURVE':CP.objects.link(o)
for q in(alan((-.9,-2.6,2.9),(0,0,2.5),2.4,.8,60,(1,.88,.70)),alan((0,-2.2,1.2),(0,0,2.5),2.5,.5,45,(1,.84,.62))):q.light_linking.receiver_collection=CP
alan((-2.5,-.9,2.0),(.2,.45,1.7),.25,2.4,60,(.62,.72,1));alan((2.6,-.7,2.6),(.9,.45,2.0),.25,1.6,30,(.62,.72,1))
cek((.30,-3.35,1.50),(-.01,0,1.46),36.5,float(os.environ.get('EX','.1')),4,3.25)
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
