import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFilter
from mathutils import Matrix
R=random.Random(12);rng=np.random.default_rng(12);SL='henley-yaka-oversize-triko-kazak'
def ahsap(ad,c1,c2,eks,r=.22):
    m,nt,b=mat(ad);s=[13,13,13];s[eks]=.7;L=nt.links;n=noise(nt,2.4,9,s);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*c1,1);mx.inputs[7].default_value=(*c2,1);L.new(ramp(nt,n,.33,.68),mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=.6;b.inputs['Coat Roughness'].default_value=.06;return m
C1,C2=(.060,.020,.008),(.19,.075,.028);wz=ahsap('wz',C1,C2,2);wx=ahsap('wx',C1,C2,0);wy=ahsap('wy',C1,C2,1)
alt=simple('altin',(.80,.54,.21),.20,1);krm=simple('krem',(.70,.62,.48),.8)
kd,nt,b=mat('kadife');n_=noise(nt,5,5);h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=(.008,.075,.048,1);nt.links.new(ramp(nt,n_,.3,.7,.65,1.45),h.inputs['Value']);nt.links.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.8;b.inputs['Sheen Weight'].default_value=.9;b.inputs['Sheen Roughness'].default_value=.35;b.inputs['Sheen Tint'].default_value=(.25,.75,.55,1);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.12;bu.inputs['Distance'].default_value=.002;nt.links.new(noise(nt,420,2),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
XL,XR,YB,ZC=-1.15,1.20,1.62,2.78
# ---------- arka duvar panelleri
yuzey((XL,YB,0),(XR,YB,0),(XR,YB,ZC),(XL,YB,ZC),wz,1,1)
def cerceve(x0,x1,z0,z1,w,d,m1,m2,y=YB):
    for q in((x0,x0+w,z0,z1),(x1-w,x1,z0,z1)):kutu(q[0],q[1],y-d,y,q[2],q[3],m1,.004)
    for q in((x0+w,x1-w,z0,z0+w),(x0+w,x1-w,z1-w,z1)):kutu(q[0],q[1],y-d,y,q[2],q[3],m2,.004)
for a,b_ in((XL+.02,-.50),(-.47,.47),(.50,XR-.02)):
    cerceve(a,b_,1.17,2.33,.05,.018,wz,wx);i=.056;[tel([(p[0],YB-.004,p[1]),(q[0],YB-.004,q[1])],.0022,alt) for p,q in(((a+i,1.17+i),(b_-i,1.17+i)),((a+i,2.33-i),(b_-i,2.33-i)),((a+i,1.17+i),(a+i,2.33-i)),((b_-i,1.17+i),(b_-i,2.33-i)))]
kutu(XL,XR,YB-.035,YB,2.33,2.38,wx,.006);kutu(XL,XR,YB-.05,YB,1.125,1.17,wx,.008)
# ---------- koltuk (fitilli kadife)
def kanal(x0,x1,n,yol,m,bk=.020,sr=9):
    P=egri(yol,6);k=n*sr+1;V=[];q=len(P)
    for j,p in enumerate(P):
        a=P[max(0,j-1)];b=P[min(q-1,j+1)];t=Vector((b[1]-a[1],b[2]-a[2])).normalized();N_=(t[1],-t[0])
        for i in range(k):
            u=i/(k-1);b_=bk*abs(math.sin(math.pi*n*u))**.55;V.append((x0+(x1-x0)*u,p[1]+N_[0]*b_,p[2]+N_[1]*b_))
    return gen('kn',V,[(j*k+i,j*k+i+1,(j+1)*k+i+1,(j+1)*k+i) for j in range(q-1) for i in range(k-1)],m)
SX=((XL+.02,-.012),(.012,XR-.05))
for a,b_ in SX:
    kanal(a,b_,9,[(0,1.63,1.13),(0,1.56,1.125),(0,1.505,1.07),(0,1.49,.90),(0,1.455,.70),(0,1.42,.50),(0,1.42,.42)],kd)
    kanal(a,b_,9,[(0,1.47,.46),(0,1.30,.485),(0,1.05,.50),(0,.965,.485),(0,.935,.42),(0,.95,.30),(0,1.0,.27)],kd,.016)
    tel([(a,1.545,1.135),(b_,1.545,1.135)],.007,alt)
kutu(XL,XR,1.0,YB,.0,.28,wx,.01);kutu(XL,XR,.985,1.0,.20,.225,alt,.003)
# orta kol dayama
kutu(-.045,.045,.98,1.47,.655,.70,wy,.018);kutu(-.03,.03,1.02,1.05,.45,.66,wz,.006)
# baş örtüsü (krem, ZAEE işlemeli)
for a,b_ in SX:
    cx=(a+b_)/2;w=.36;V=[];uv=[];Pp=egri([(0,1.60,1.165),(0,1.545,1.163),(0,1.475,1.10),(0,1.462,1.0),(0,1.452,.90)],6)
    for j,p in enumerate(Pp):
        for i in range(31):u=i/30;V.append((cx-w/2+w*u,p[1]-.004*math.cos(u*22),p[2]));uv.append((u,1-j/(len(Pp)-1)))
    T=Image.new('RGB',(1800,1400),(226,212,184));c,al=logo(SL,760,(20,70,52));T.paste(c,((1800-c.width)//2,880),al);D=ImageDraw.Draw(T);D.rectangle((0,1330,1800,1345),fill=(20,70,52));T.save('tex/tr_ortu.png')
    m,nt,b=mat('ortu');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/tr_ortu.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;o=gen('or',V,[(j*31+i,(j+1)*31+i,(j+1)*31+i+1,j*31+i+1) for j in range(len(Pp)-1) for i in range(30)],m,uv);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.0025
# ---------- çerçeveli ürün
f=urun(SL,0);kr=(238,229,210);mg=int(f.width*.07);alt_=int(f.width*.17);A=Image.new('RGB',(f.width+2*mg,f.height+mg+alt_),kr);A.paste(f,(mg,mg));c,al=logo(SL,int(f.width*.27),(74,16,26));A.paste(c,((A.width-c.width)//2,mg+f.height+(alt_-c.height)//2),al);A.save('tex/tr_af.png')
w=.70;h=w*A.height/A.width;zb=1.235;ph=h
KS=[(-w/2,YB-.030,zb+h),(w/2,YB-.030,zb+h),(w/2,YB-.030,zb),(-w/2,YB-.030,zb)];yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/tr_af.png',.42),1,1)
cerceve(-w/2-.032,w/2+.032,zb-.032,zb+h+.032,.032,.05,alt,alt)
# ---------- aplikler
for x in(-.80,.80):
    kutu(x-.03,x+.03,YB-.012,YB,1.62,1.82,alt,.006);tel(egri([(x,YB-.01,1.70),(x,YB-.07,1.67),(x,YB-.12,1.70),(x,YB-.12,1.76)],8),.007,alt)
    t=np.linspace(0,2*np.pi,48,endpoint=False);gen('ab',[(x+r*math.cos(a),YB-.12+r*math.sin(a),z) for r,z in((.078,1.76),(.046,1.93)) for a in t],[(i,(i+1)%48,48+(i+1)%48,48+i) for i in range(48)],isikli('abaj',(1,.60,.27),2.6));
    for r,z in((.079,1.76),(.047,1.93)):tel([(x+r*math.cos(a),YB-.12+r*math.sin(a),z) for a in t],.0028,alt,True)
    l=bpy.data.lights.new('l','POINT');l.energy=5.5;l.color=(1,.66,.36);l.shadow_soft_size=.05;o=bpy.data.objects.new('l',l);o.location=(x,YB-.20,1.70);sc.collection.objects.link(o);o.visible_camera=False
# ---------- bagaj rafı + valizler
for y in(YB-.36,YB-.27,YB-.18,YB-.09):tel([(XL,y,2.415),(XR,y,2.415)],.007,alt)
tel([(XL,YB-.40,2.445),(XR,YB-.40,2.445)],.013,alt)
for x in(-.95,-.02,.92):tel(egri([(x,YB,2.36),(x,YB-.2,2.385),(x,YB-.40,2.445)],8),.008,alt)
def valiz(x,w,d,h,c,yaw,lg):
    once=set(sc.collection.objects);m,nt,b=mat('v%s'%x);n=noise(nt,14,6);hh=nt.nodes.new('ShaderNodeHueSaturation');hh.inputs['Color'].default_value=(*c,1);nt.links.new(ramp(nt,n,.3,.7,.75,1.25),hh.inputs['Value']);nt.links.new(hh.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42
    kutu(-w/2,w/2,-d/2,d/2,0,h,m,.022);kutu(-w/2-.001,w/2+.001,-d/2-.001,d/2+.001,h*.62,h*.62+.007,alt,.002)
    for s in(-1,1):kutu(s*w*.30-.016,s*w*.30+.016,-d/2-.004,d/2+.004,-.0,h+.003,simple('kay',(.05,.018,.008),.45),.002);kutu(s*w*.30-.012,s*w*.30+.012,-d/2-.010,-d/2,h*.56,h*.72,alt,.002)
    tel(egri([(-.055,-d/2-.004,h*.62),(-.05,-d/2-.028,h*.56),(.05,-d/2-.028,h*.56),(.055,-d/2-.004,h*.62)],8),.007,simple('kay2',(.05,.018,.008),.45))
    if lg:
        T=Image.new('RGBA',(1200,300),(0,0,0,0));cc,al=logo(SL,1000,(226,178,92));T.paste(cc,(100,(300-cc.height)//2),al);T.save('tex/tr_v.png');mm,nt,b=mat('vl');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/tr_v.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);b.inputs['Metallic'].default_value=.7;b.inputs['Roughness'].default_value=.3;yuzey((-.095,-d/2-.001,h*.29),(.095,-d/2-.001,h*.29),(.095,-d/2-.001,h*.29+.0475),(-.095,-d/2-.001,h*.29+.0475),mm,1,1)
    M=Matrix.Translation((x,YB-.215,2.424))@Matrix.Rotation(math.radians(yaw),4,'Z')
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
valiz(-.42,.62,.33,.21,(.22,.085,.028),2,True);valiz(.42,.50,.31,.17,(.035,.060,.045),-3,False)
# ---------- pencere duvarı (sol)
Y0,Y1,Z0,Z1=-.10,1.28,.98,2.10
for q in((-2.2,Y0,0,ZC),(Y1,YB,0,ZC),(Y0,Y1,0,Z0),(Y0,Y1,Z1,ZC)):kutu(XL-.08,XL,q[0],q[1],q[2],q[3],wz if q[1]-q[0]<1 else wy,0)
for q in((Y0-.045,Y0,Z0-.045,Z1+.045),(Y1,Y1+.045,Z0-.045,Z1+.045),(Y0,Y1,Z0-.045,Z0),(Y0,Y1,Z1,Z1+.045)):kutu(XL-.03,XL+.018,q[0],q[1],q[2],q[3],alt,.006)
kutu(XL-.05,XL-.01,Y0,Y1,1.78,1.805,alt,.004)
# manzara: hızla akan yağmurlu kır
W_,H_=2600,1300;g=np.zeros((H_,W_,3),'f4');yy=np.linspace(0,1,H_)[:,None,None];g[:]=np.array((.60,.68,.74))*(1-yy*.25)+np.array((.12,.09,.05))*yy**2
xx=np.arange(W_)
for base,am,c,fz in((.50,.07,(.36,.45,.50),3.),(.57,.05,(.22,.31,.33),7.),(.64,.05,(.115,.185,.16),16.)):
    y_=base+sum(am/(k+1)*np.sin(xx/W_*fz*(k+1.3)*2+k*1.7+fz) for k in range(4));mm=(np.arange(H_)[:,None]/H_>y_[None]);g[mm]=c
for x in range(0,W_,14):
    hh=rng.uniform(.06,.24)*(1 if rng.random()<.7 else .4);cv2.ellipse(g,(int(x+rng.uniform(-8,8)),int(H_*.74)),(int(rng.uniform(12,34)),int(H_*hh)),0,0,360,tuple(float(v) for v in np.array((.045,.085,.055))*rng.uniform(.6,1.6)),-1)
g[int(H_*.74):]=np.array((.17,.24,.11))*(1-(np.linspace(0,.5,H_-int(H_*.74))[:,None,None]))
for _ in range(90):x=rng.uniform(0,W_);cv2.circle(g,(int(x),int(rng.uniform(.62,.72)*H_)),int(rng.uniform(3,8)),(1.5,.95,.45),-1) if rng.random()<.12 else None
gb=cv2.blur(cv2.blur(g,(150,1)),(110,1));gb=cv2.GaussianBlur(gb,(0,0),4);cv2.imwrite('tex/tr_dis.png',np.uint8(np.clip(gb,0,1)*255)[...,::-1])
yuzey((-2.6,-1.6,.25),(-2.6,4.6,.25),(-2.6,4.6,3.2),(-2.6,-1.6,3.2),isikli('dis',K+'tex/tr_dis.png',1.5),1,1)
su=simple('su',(1,1,1),.0);b=su.node_tree.nodes['Principled BSDF'];b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.33
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=16,ring_count=8);_o=bpy.context.object;[setattr(p,'use_smooth',True) for p in _o.data.polygons];KU=_o.data;KU.materials.append(su);_o.hide_render=True
def dam(y,z,r,u=1.):o=bpy.data.objects.new('d',KU);o.location=(XL-.030,y,z);o.scale=(r*.42,r,r*u);sc.collection.objects.link(o)
for _ in range(1000):dam(R.uniform(Y0,Y1),R.uniform(Z0,Z1),min(.0065,.0012+R.expovariate(1/.0014)),R.uniform(1,1.35))
for _ in range(34):   # akan izler (rüzgârla yatık)
    y,z=R.uniform(Y0,Y1),R.uniform(Z0+.25,Z1);r=R.uniform(.0028,.0045);dam(y,z,r*1.35,1.5);k=R.uniform(.15,.5)
    for i in range(R.randint(10,34)):
        y+=R.uniform(.001,.006);z+=.0085;
        if z>Z1 or y>Y1:break
        dam(y,z,r*R.uniform(.35,.75),1.7)
# perde
for y0,y1 in((1.12,1.40),(-.34,-.05)):
    V=[];n=120
    for z in np.linspace(.90,2.20,14):
        k=1-.0*z
        for i in range(n+1):u=i/n;V.append((XL+.060+.022*math.sin(u*2*math.pi*7+.3*math.sin(z*3)),y0+(y1-y0)*u,z))
    gen('pr',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(13) for i in range(n)],kd)
tel([(XL+.06,-.6,2.21),(XL+.06,1.52,2.21)],.010,alt)
# ---------- masa + çay
kutu(XL+.0,-.72,.22,.80,.745,.770,wy,.010);tel([(-.72,.22,.757),(-.72,.80,.757)],.008,alt);tel([(XL+.03,.51,.45),(-.80,.51,.74)],.012,alt)
def torna(x,y,z,pr_,M_,k=64):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('tn',[(x+r_*math.cos(a),y+r_*math.sin(a),z+h_) for r_,h_ in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],M_)
cm=simple('cam',(1,1,1),.0);b=cm.node_tree.nodes['Principled BSDF'];b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.45
cy=simple('cay',(.50,.030,.004),.0);b=cy.node_tree.nodes['Principled BSDF'];b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.33;b.inputs['Emission Color'].default_value=(.45,.025,.002,1);b.inputs['Emission Strength'].default_value=.22
tx,ty,tz=-.855,.46,.771;torna(tx,ty,tz,[(.001,.004),(.03,.004),(.052,.010),(.054,.013),(.048,.011),(.03,.006),(.001,.006)],simple('tabak',(.80,.78,.74),.15));torna(tx,ty,tz+.0075,[(.053,.0055),(.0545,.0065),(.053,.0075)],alt)
S_=lambda h:np.interp(h,(0,.012,.03,.05,.068,.085),(.0205,.0235,.0225,.0185,.0205,.0265))
hs=np.linspace(0,.085,24);hs2=np.linspace(.006,.070,18)
torna(tx,ty,tz+.007,[(.0001,0)]+[(S_(h),h) for h in hs]+[(S_(h)-.0013,h) for h in hs[::-1] if h>.004]+[(.0001,.005)],cm);torna(tx,ty,tz+.007,[(.0001,.006)]+[(S_(h)-.0016,h) for h in hs2]+[(.0001,.070)],cy)
torna(tx,ty,tz+.007,[(S_(.082)+.0002,.080),(S_(.085)+.0003,.0845)],alt)
tel(egri([(tx+.030,ty-.045,tz+.014),(tx+.047,ty+.0,tz+.016),(tx+.040,ty+.05,tz+.020)],8),.0017,alt)
# ---------- tavan, zemin, yan
yuzey((XL,-2.5,ZC),(XR,-2.5,ZC),(XR,YB,ZC),(XL,YB,ZC),krm,1,1);hali=simple('hali',(.10,.016,.018),.95);yuzey((XL,-2.5,0),(XR,-2.5,0),(XR,YB,0),(XL,YB,0),hali,1,1);yuzey((XR,-2.5,0),(XR,YB,0),(XR,YB,ZC),(XR,-2.5,ZC),wz,1,1);yuzey((XL,-2.2,0),(XR,-2.2,0),(XR,-2.2,ZC),(XL,-2.2,ZC),wz,1,1)
alan((XL+.02,(Y0+Y1)/2,1.55),(1,.7,.9),1.3,1.05,30,(.70,.85,1)).visible_glossy=False
alan((.2,-.5,2.7),(0,1.4,1.0),1.0,.7,24,(1,.78,.55)).visible_glossy=False
dunya((.7,.8,1),.08)
cek((.86,-1.55,1.47),(-.33,YB,1.53),44,float(os.environ.get('EX','.25')),7,3.3)
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
