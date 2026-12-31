import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFilter
from mathutils import Matrix, noise as mn
R=random.Random(31);SL='acid-wash-premium-triko-kazak'
def ahsap(ad,c1,c2,eks,r=.55,rnd=.25):
    m,nt,b=mat(ad);s=[12,12,12];s[eks]=.7;L=nt.links;n=noise(nt,2.4,9,s);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*c1,1);mx.inputs[7].default_value=(*c2,1);L.new(ramp(nt,n,.33,.68),mx.inputs[0]);h=nt.nodes.new('ShaderNodeHueSaturation');L.new(mx.outputs[2],h.inputs['Color']);oi=nt.nodes.new('ShaderNodeObjectInfo');L.new(ramp(nt,oi.outputs['Random'],0,1,1-rnd,1+rnd),h.inputs['Value']);L.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.35;bu.inputs['Distance'].default_value=.004;L.new(n,bu.inputs['Height']);L.new(bu.outputs[0],b.inputs['Normal']);return m
kut=ahsap('kut',(.15,.070,.028),(.36,.185,.080),0);wx=ahsap('wx',(.14,.062,.026),(.34,.17,.075),0,.45);wy=ahsap('wy',(.11,.050,.022),(.27,.135,.060),1,.35);wz=ahsap('wz',(.14,.062,.026),(.34,.17,.075),2,.45);kir=ahsap('kir',(.055,.026,.013),(.17,.080,.034),0,.6,.05);kab=ahsap('kab',(.060,.042,.030),(.17,.12,.085),1,.9);uc,nt_,b_=mat('uc');wv=nt_.nodes.new('ShaderNodeTexNoise');b_.inputs['Roughness'].default_value=.85;mx_=nt_.nodes.new('ShaderNodeMix');mx_.data_type='RGBA';mx_.inputs[6].default_value=(.36,.20,.09,1);mx_.inputs[7].default_value=(.62,.42,.23,1);at=nt_.nodes.new('ShaderNodeUVMap');wv=nt_.nodes.new('ShaderNodeTexWave');wv.wave_type='RINGS';wv.rings_direction='Z';wv.inputs['Scale'].default_value=.75;wv.inputs['Distortion'].default_value=2.2;wv.inputs['Detail'].default_value=3;nt_.links.new(at.outputs[0],wv.inputs[0]);nt_.links.new(wv.outputs[1],mx_.inputs[0]);nt_.links.new(mx_.outputs[2],b_.inputs['Base Color']);sy=simple('sy',(.018,.017,.017),.55,.4);alt=simple('alt',(.72,.47,.18),.3,1)
# ---------- kütük duvar, zemin, tavan kirişi
DY=.55
for k in range(17):
    z=.115+k*.215;V=[];F=[];n=40
    for x0,x1 in(((-3,.98),(1.86,3)) if .95<z<2.42 else ((-3,3),)):
        nx=60;t=np.linspace(0,2*np.pi,n,endpoint=False);b0=len(V)
        for i in range(nx+1):
            x=x0+(x1-x0)*i/nx
            for a in t:q=.122*(1+.045*mn.noise(Vector((x*.9+k*7,math.cos(a)*1.2,math.sin(a)*1.2))));V.append((x,DY+q*math.cos(a),z+q*math.sin(a)))
        F+=[(b0+i*n+j,b0+i*n+(j+1)%n,b0+(i+1)*n+(j+1)%n,b0+(i+1)*n+j) for i in range(nx) for j in range(n)]
    gen('ktk',V,F,kut)
derz=simple('derz',(.20,.16,.12),.95)
for q in((-3,.98,0,3.7),(1.86,3,0,3.7),(.98,1.86,0,.95),(.98,1.86,2.42,3.7)):kutu(q[0],q[1],DY-.045,DY+.05,q[2],q[3],derz,0)
for i in range(-16,17):kutu(i*.17+.003,i*.17+.167,-5.4,DY,-.03,R.uniform(-.002,.001),wy,.004)
kutu(-3,3,-5.4,DY,-.10,-.032,sy,0)
for x in(-1.9,1.55):kutu(x-.11,x+.11,-5,DY,3.05,3.30,wy,.02)
# ---------- pencere + dışarısı
for q in((.98,1.04),(1.80,1.86),(1.40,1.44)):kutu(q[0],q[1],DY-.13,DY+.04,.98,2.40,wz,.006)
for q in((.95,1.01),(2.37,2.43),(1.67,1.71)):kutu(.95 if q[0]!=1.67 else 1.0,1.89 if q[0]!=1.67 else 1.84,DY-.15 if q[0]!=1.67 else DY-.10,DY+.04,q[0],q[1],wx,.006)
T=Image.new('L',(800,1300),0);a_=np.zeros((1300,800),np.float32);yy,xx=np.mgrid[0:1300,0:800]
for x0,x1,y0,y1 in((30,385,20,650),(415,770,20,650),(30,385,680,1290),(415,770,680,1290)):
    d=np.minimum(np.minimum(xx-x0,x1-xx)*1.,np.minimum(yy-y0,(y1-yy)*.55)*1.);a_=np.maximum(a_,np.where((xx>x0)&(xx<x1)&(yy>y0)&(yy<y1),np.clip(1-d/105,0,1),0))
nz_=cv2.resize(np.random.default_rng(3).random((130,80)).astype(np.float32),(800,1300),interpolation=cv2.INTER_CUBIC)*.6+cv2.resize(np.random.default_rng(4).random((520,320)).astype(np.float32),(800,1300))*.5
a_=np.clip(a_*1.5-nz_*.95,0,.85);o_=np.dstack([np.full_like(a_,235),np.full_like(a_,242),np.full_like(a_,250),a_*255]).astype(np.uint8);Image.fromarray(o_,'RGBA').save('tex/dg_buz.png')
m,nt,b=mat('buz');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/dg_buz.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.6;yuzey((1.0,DY-.03,1.0),(1.84,DY-.03,1.0),(1.84,DY-.03,2.38),(1.0,DY-.03,2.38),m,1,1)
kar=simple('kar',(.80,.86,.95),.8);V=[];n=40
for j in range(9):
    for i in range(n+1):x=1.04+.76*i/n;t_=j/8;h=.050*math.sin(math.pi*min(1,t_*1.0))**.6*(1+.6*mn.noise(Vector((x*7,2,0))))+.002;V.append((x,DY-.02+.10*t_,1.01+h))
gen('ks',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(8) for i in range(n)],kar)
V=[];n=70
for j in range(n+1):
    for i in range(n+1):x=-6+22*i/n;y=1.2+26*j/n;V.append((x,y,-.35+.35*mn.noise(Vector((x*.3,y*.3,0)))+.06*max(0,y-4)))
gen('kr',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],kar)
cam_,nt,b=mat('camm');g=nt.nodes.new('ShaderNodeNewGeometry');s=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(g.outputs['Normal'],s.inputs[0]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.020,.048,.036,1);mx.inputs[7].default_value=(.75,.82,.93,1);nt.links.new(ramp(nt,s.outputs[2],.30,.55),mx.inputs[0]);nt.links.new(mx.outputs[2],b.inputs['Base Color'])
def cam_ag(x,y,z,H):
    V=[];F=[]
    for k in range(24):
        q=k/24;r=H*.21*(1-q)**.9+.02;zt=z+H*(.14+.86*q);b0=len(V);V.append((x,y,zt+H*.055));m_=64
        for i in range(m_):a=2*math.pi*i/m_+k;rr=r*(1 if i%2 else .62)*R.uniform(.82,1.1);V.append((x+rr*math.cos(a),y+rr*math.sin(a),zt-H*.030*(1 if i%2 else .35)))
        F+=[(b0,b0+1+i,b0+1+(i+1)%m_) for i in range(m_)]
    gen('ca',V,F,cam_,None,False);tel([(x,y,z-.3),(x,y,z+H*.3)],H*.018,sy)
for x,y,H in((2.05,8.2,2.7),(4.1,9.6,3.6),(3.3,11.5,4.2),(5.4,13,5.2),(2.4,14,5.),(6.6,16,6.),(4.6,17,6.2),(3.2,19,6.4),(7.5,20,7.)):cam_ag(x,y,-.3+.06*max(0,y-4),H)
fk=isikli('fk',(.80,.90,1),1.3);V=[];F=[]
for _ in range(420):
    y=R.uniform(.9,7);x=R.uniform(.7,1.2)+(y+3.9)*R.uniform(0,.30);z=R.uniform(.2,4.2);r=R.uniform(.005,.011);b0=len(V);V+=[(x+r,y,z),(x-r,y,z),(x,y,z+r),(x,y,z-r),(x,y-r,z)];F+=[(b0,b0+2,b0+4),(b0+2,b0+1,b0+4),(b0+1,b0+3,b0+4),(b0+3,b0,b0+4)]
gen('kt',V,F,fk,None,False)
# ---------- taş ocak
ts=[]
for i,c in enumerate(((.26,.235,.205),(.20,.19,.18),(.32,.28,.23),(.23,.20,.17),(.17,.165,.165))):
    m,nt,b=mat('ts%d'%i);h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=(*c,1);nt.links.new(ramp(nt,noise(nt,9,10),.3,.72,.62,1.35),h.inputs['Value']);nt.links.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.88;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.6;bu.inputs['Distance'].default_value=.010;nt.links.new(noise(nt,26,9),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);ts.append(m)
def tas(M,w,h,d=.055):
    nu,nv=22,18;V=[];sd=R.random()*90
    for j in range(nv+1):
        for i in range(nu+1):
            u,v=-1+2*i/nu,-1+2*j/nv;e=(1-abs(u)**7)*(1-abs(v)**7);x=u*w/2*(1-.05*v*v)+.012*mn.noise(Vector((v*1.6+sd,u,3)));z=v*h/2*(1-.05*u*u)+.012*mn.noise(Vector((u*1.6,v,sd)));V.append(M@Vector((x,-d*max(0,e)**.45*(1+.35*mn.fractal(Vector((u*1.1+sd,v*1.1,0)),1.,2.,4))+.02,z)))
    gen('ta',V,[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)],R.choice(ts))
CX=-.35;X0,X1=-1.42,.72;OX0,OX1,OZ0,OZ1=-.90,.20,.16,.98
har=simple('har',(.12,.11,.10),.95)
kutu(X0,OX0,0,DY,0,3.7,har,0);kutu(OX1,X1,0,DY,0,3.7,har,0);kutu(OX0,OX1,0,DY,OZ1,3.7,har,0);kutu(OX0,OX1,0,DY,0,OZ0,har,0)
def duvar(M,x0,x1,z0,z1):
    z=z0
    while z<z1-.02:
        h=min(R.uniform(.13,.21),z1-z);h=z1-z if z1-z-h<.09 else h;x=x0
        while x<x1-.02:w=min(R.uniform(.17,.40),x1-x);w=x1-x if x1-x-w<.11 else w;tas(M@Matrix.Translation((x+w/2,0,z+h/2)),w-.012,h-.012);x+=w
        z+=h
I=Matrix.Identity(4);duvar(I,X0,OX0,0,1.16);duvar(I,OX1,X1,0,1.16);duvar(I,X0,X1,1.16,3.6);duvar(Matrix.Translation((X1,0,0))@Matrix.Rotation(math.pi/2,4,'Z'),0,DY,0,3.6)
n=7
for i in range(n):a=(i+.5)/n;w=(OX1-OX0)/n;tas(Matrix.Translation((OX0+(i+.5)*w,-.012,1.065))@Matrix.Rotation((a-.5)*-.30,4,'Y'),w-.010,.185,.075)
kutu(OX0,OX1,.02,DY,OZ1-.02,OZ1,har,0)
tu,nt,b=mat('tugla');br=nt.nodes.new('ShaderNodeTexBrick');br.inputs['Color1'].default_value=(.20,.085,.050,1);br.inputs['Color2'].default_value=(.10,.050,.035,1);br.inputs['Mortar'].default_value=(.03,.028,.026,1);br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=.17;br.inputs['Row Height'].default_value=.075;br.inputs['Mortar Size'].default_value=.007;uv_=nt.nodes.new('ShaderNodeUVMap');nt.links.new(uv_.outputs[0],br.inputs['Vector']);nt.links.new(br.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;yuzey((OX0,DY-.16,OZ0),(OX1,DY-.16,OZ0),(OX1,DY-.16,OZ1),(OX0,DY-.16,OZ1),tu,1.,.8);yuzey((OX0+.006,0,OZ0),(OX0+.006,DY,OZ0),(OX0+.006,DY,OZ1),(OX0+.006,0,OZ1),tu,.5,.8);yuzey((OX1-.006,DY,OZ0),(OX1-.006,0,OZ0),(OX1-.006,0,OZ1),(OX1-.006,DY,OZ1),tu,.5,.8)
for i in range(5):w=(X1-X0+.10)/5;kutu(X0-.05+i*w+.003,X0-.05+(i+1)*w-.003,-.46,.0,0,.105,ts[i],.014)
# ---------- ateş
def odun(p,q,r,m=kab):
    p,q=Vector(p),Vector(q);d=(q-p).normalized();u=d.orthogonal().normalized();v=d.cross(u);k=26;V=[];sd=R.random()*50
    for e in range(9):
        c=p.lerp(q,e/8)
        for i in range(k):a=2*math.pi*i/k;rr=r*(1+.13*mn.noise(Vector((math.cos(a)*2,math.sin(a)*2,e*.3+sd)))+.05*mn.noise(Vector((math.cos(a)*9,math.sin(a)*9,e*.6+sd))));V.append(c+u*rr*math.cos(a)+v*rr*math.sin(a))
    gen('od',V,[(e*k+i,e*k+(i+1)%k,(e+1)*k+(i+1)%k,(e+1)*k+i) for e in range(8) for i in range(k)],m)
    for w_,s in((0,-1),(8,1)):gen('oc',[V[w_*k+i]+d*s*.001 for i in range(k)],[tuple(range(k))],uc if m is kab else m,[(2.2*math.cos(6.2832*i/k)+.15,2.2*math.sin(6.2832*i/k)) for i in range(k)],False)
ko,nt,b=mat('koz');n_=noise(nt,14,6);b.inputs['Base Color'].default_value=(.02,.016,.014,1);b.inputs['Emission Color'].default_value=(1,.24,.02,1);nt.links.new(ramp(nt,n_,.50,.68,0,3.2),b.inputs['Emission Strength'])
for x in(-.62,-.08):tel([(x,.0,.30),(x,.06,.24),(x,.40,.24)],.012,sy);tel([(x,.01,.17),(x,.01,.36)],.012,sy);torna_=None
odun((-.70,.12,.29),(.02,.10,.29),.055,ko);odun((-.66,.28,.29),(.0,.30,.29),.060,ko);odun((-.58,.12,.38),(-.10,.30,.39),.050,ko);odun((-.02,.14,.38),(-.52,.28,.46),.043,ko)
for _ in range(70):x,y=R.gauss(-.35,.17),R.uniform(.06,.40);r=R.uniform(.012,.028);odun((x-r,y,.17+r),(x+r,y+.01,.17+r),r,ko)
def alev(i,sd):
    W,H=500,700;r_=np.random.default_rng(sd);yy,xx=np.mgrid[0:H,0:W];u=xx/W*2-1;v=1-yy/H
    def nn(a,b,o):
        z=cv2.resize(r_.random((b,a)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);return z*2-1
    wx_=.24*v*nn(5,6,0)+.12*v*nn(9,12,0)+.035*nn(18,28,0);I_=np.zeros((H,W),np.float32)
    for _ in range(9):
        c=r_.uniform(-.62,.62);h=r_.uniform(.45,.97)*(1-.45*abs(c));w=r_.uniform(.13,.22);q=np.clip(v/h,0,1);pr=w*np.power(np.clip(1-q,0,1),.8)*(1+1.4*q*(1-q));d=np.abs(u-c*(1-.35*v)+wx_)/(pr+1e-4);I_=np.maximum(I_,np.where(v<h,np.clip(1-d,0,1)**.7*(1-.5*q),0))
    I_*=np.clip(1.05+.35*nn(12,9,0),0,1.3)*np.clip(v*14,0,1);I_=cv2.GaussianBlur(I_,(0,0),2.2);s=np.clip(I_,0,1);C=np.dstack([np.clip(s*2.6,0,1),np.clip(s*1.55+.10,0,1)**1.15*.80,np.clip(s*1.3-.85,0,1)*.35]);A_=np.clip(s*1.7,0,1);Image.fromarray((np.dstack([C,A_])*255).astype(np.uint8),'RGBA').save('tex/dg_a%d.png'%i)
    m=bpy.data.materials.new('al%d'%i);m.use_nodes=True;nt=m.node_tree;out=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0];t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/dg_a%d.png'%i);e=nt.nodes.new('ShaderNodeEmission');e.inputs[1].default_value=1.55;tr=nt.nodes.new('ShaderNodeBsdfTransparent');mx=nt.nodes.new('ShaderNodeMixShader');nt.links.new(t.outputs[0],e.inputs[0]);nt.links.new(t.outputs[1],mx.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(e.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],out.inputs[0]);return m
for i,(x,y,w,h) in enumerate(((-.36,.20,.74,.62),(-.30,.13,.62,.46),(-.42,.27,.70,.55))):yuzey((x-w/2,y,.27),(x+w/2,y,.27),(x+w/2,y,.27+h),(x-w/2,y,.27+h),alev(i,21+i*5),1,1)
def nokta(p,e,c,r=.08):l=bpy.data.lights.new('n','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;o=bpy.data.objects.new('n',l);o.location=p;sc.collection.objects.link(o)
nokta((-.35,.02,.62),34,(1,.42,.12),.16);nokta((-.35,-.42,.45),12,(1,.45,.14),.2)
# ---------- şömine rafı + yakma ZAEE
kutu(X0-.10,X1+.10,-.25,.03,1.235,1.375,kir,.018)
c,al=logo(SL,1400,(255,255,255));T=Image.new('RGBA',c.size,(212,150,84,0));T.putalpha(al);T.save('tex/dg_l.png');m,nt,b=mat('lg');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/dg_l.png');b.inputs['Base Color'].default_value=(.95,.72,.38,1);b.inputs['Emission Color'].default_value=(1,.66,.28,1);b.inputs['Emission Strength'].default_value=.42;b.inputs['Metallic'].default_value=.6;b.inputs['Roughness'].default_value=.32;nt.links.new(t.outputs[1],b.inputs['Alpha']);lw=.46;lh=lw*c.height/c.width;yuzey((CX-lw/2,-.2515,1.305-lh/2),(CX+lw/2,-.2515,1.305-lh/2),(CX+lw/2,-.2515,1.305+lh/2),(CX-lw/2,-.2515,1.305+lh/2),m,1,1)
# ---------- çerçeve
f=urun(SL,2);w=.99;h=w*f.height/f.width;f.save('tex/dg_af.png');tl=math.radians(3.2);MP=Matrix.Translation((CX,-.165,1.378))@Matrix.Rotation(-tl,4,'X');once=set(sc.collection.objects);e=.055
for s in(-1,1):kutu(*sorted((s*w/2,s*(w/2+e))),0,.035,0,h+2*e,wz,.007)
for q in((0,e),(h+e,h+2*e)):kutu(-w/2,w/2,.0,.035,q[0],q[1],wx,.006)
kutu(-w/2,w/2,.014,.030,e,e+h,sy,0)
for o in set(sc.collection.objects)-once:o.matrix_world=MP@o.matrix_world
KS=[tuple(MP@Vector(p)) for p in((-w/2,.012,e+h),(w/2,.012,e+h),(w/2,.012,e),(-w/2,.012,e))];yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/dg_af.png',.8),1,1)
# ---------- raf üstü: mumlar, kitaplar, kozalak
def torna(x,y,z,pr_,M_,k=48):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('tn',[(x+r_*math.cos(a),y+r_*math.sin(a),z+h_) for r_,h_ in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],M_)
mum,nt,b=mat('mum');b.inputs['Base Color'].default_value=(.86,.76,.60,1);b.inputs['Subsurface Weight'].default_value=.6;b.inputs['Subsurface Radius'].default_value=(.05,.025,.012);b.inputs['Roughness'].default_value=.4;fm=isikli('fm',(1,.62,.22),16)
def mumla(x,y,h,r=.036,z=1.377):
    torna(x,y,z,[(0,0),(r+.018,0),(r+.020,.008),(r+.002,.010)],alt);torna(x,y,z+.008,[(r,0),(r,h-.004),(r-.005,h),(r-.012,h-.008),(0,h-.010)],mum);tel([(x,y,z+h-.004),(x,y,z+h+.014)],.0016,sy,False);torna(x,y,z+h+.010,[(.0005,0),(.0062,.008),(.0072,.015),(.004,.030),(.0004,.046)],fm,18);nokta((x,y-.02,z+h+.05),.55,(1,.55,.2),.02)
mumla(-1.33,-.10,.26);mumla(-1.19,-.14,.17);mumla(-1.05,-.10,.10,.040);mumla(.60,-.12,.21)
for i,(c_,h_) in enumerate((((.32,.05,.035),.034),((.06,.13,.11),.028),((.55,.42,.24),.038))):kutu(.235,.47-.012*i,-.20,-.05,1.377+sum((.034,.028,.038)[:i]),1.377+sum((.034,.028,.038)[:i+1])-.001,simple('kt%d'%i,c_,.7),.004)
kz=simple('kz',(.17,.085,.040),.7)
def kozalak(x,y,z,s):
    V=[];F=[]
    for k in range(90):
        q=k/90;a=k*2.39996;r=s*(.42*math.sin(math.pi*(.12+.86*q))**.8);c=Vector((x,y,z+s*.95*q));d=Vector((math.cos(a),math.sin(a),.35-.2*q)).normalized();u=Vector((-math.sin(a),math.cos(a),0));b0=len(V);V+=[c+d*r*.35-u*s*.05,c+d*r*.35+u*s*.05,c+d*r+u*s*.095,c+d*r*1.12+Vector((0,0,s*.03)),c+d*r-u*s*.095];F.append((b0,b0+1,b0+2,b0+3,b0+4))
    o=gen('kzl',V,F,kz,None,False);md=o.modifiers.new('s','SOLIDIFY');md.thickness=s*.03
kozalak(.35,-.125,1.477,.10);kozalak(-.955,-.16,1.377,.085);kozalak(.515,-.17,1.377,.075)
# ---------- çam garland + ampuller
ign=simple('ign',(.030,.085,.035),.6);ign2=simple('ign2',(.055,.125,.050),.6)
pts=[]
for a,b_ in((X0-.08,CX-.36),(CX+.36,X1+.08)):
    for i in range(60):q=i/59;pts.append(Vector((a+(b_-a)*q,-.275-.02*math.sin(q*9),1.25-.17*4*q*(1-q)*.8)))
for m_,cnt in((ign,95),(ign2,45)):
    V=[];F=[]
    for p in pts:
        for _ in range(cnt):
            d=Vector((R.gauss(0,1),R.gauss(-.25,.8),R.gauss(-.1,.9))).normalized();l=R.uniform(.035,.070);c=p+Vector((R.uniform(-.008,.008),R.uniform(-.008,.008),R.uniform(-.008,.008)));u=d.orthogonal().normalized()*.0011;b0=len(V);V+=[c-u,c+u,c+d*l];F.append((b0,b0+1,b0+2))
    gen('gr',V,F,m_,None,False)
amp=isikli('amp',(1,.66,.28),18)
for i in range(4,120,9):p=pts[i]+Vector((R.uniform(-.01,.01),-.050,R.uniform(-.035,.03)));torna(p.x,p.y,p.z-.012,[(.0005,0),(.006,.005),(.0075,.012),(.004,.022),(.0005,.025)],amp,16)
# ---------- odun yığını (pencere altı)
r=.075
for j in range(5):
    for i in range(6 if j%2==0 else 5):
        x=.98+i*.158+(.079 if j%2 else 0);q=r*R.uniform(.86,1.0);y=-.02+R.uniform(-.025,.025);odun((x,y,.08+j*.134),(x+R.uniform(-.01,.01),.40,.08+j*.134),q)
for x in(.885,1.875):tel([(x,-.0,0),(x,.0,.80)],.012,sy);tel([(x,.34,0),(x,.34,.80)],.012,sy)
tel([(.885,.0,.012),(1.875,.0,.012)],.012,sy)
# ---------- tabure: kupa + kitap
tx,ty=.80,-1.12;torna(tx,ty,.40,[(0,0),(.18,0),(.195,.012),(.195,.040),(.185,.050),(0,.050)],wx)
for i in range(3):a=i*2.094+.5;tel([(tx+.11*math.cos(a),ty+.11*math.sin(a),.41),(tx+.19*math.cos(a),ty+.19*math.sin(a),0)],.017,wz)
kup=simple('kup',(.30,.055,.040),.28);torna(tx-.045,ty-.03,.451,[(0,0),(.036,0),(.043,.006),(.044,.092),(.0425,.096),(.040,.092),(.039,.075),(0,.075)],kup);torna(tx-.045,ty-.03,.451,[(0,.078),(.0392,.078)],simple('kkv',(.075,.030,.012),.15));tel(egri([(tx-.003,ty-.045,.531),(tx+.030,ty-.058,.528),(tx+.034,ty-.060,.490),(tx-.004,ty-.045,.470)],10),.0062,kup)
kutu(tx+.03,tx+.155,ty-.02,ty+.12,.451,.478,simple('kt9',(.05,.10,.17),.7),.004)
# ---------- koyun postu
pst=simple('post',(.78,.72,.62),.9);V=[];F=[]
for _ in range(95000):
    a=R.uniform(0,6.2832);rr=math.sqrt(R.random());x=.80*rr*math.cos(a)*(1+.10*math.sin(3*a)+.05*math.sin(7*a));y=.44*rr*math.sin(a)*(1+.12*math.cos(2*a+1));c=Vector((-.42+x,-1.10+y,.004));q=mn.noise(Vector((x*9,y*9,0)));q2=mn.noise(Vector((x*9,y*9,7)));l=R.uniform(.030,.052);d=Vector((q*1.1+R.gauss(0,.22),q2*1.1+R.gauss(0,.22),1)).normalized();u=Vector((R.gauss(0,1),R.gauss(0,1),0)).normalized()*.0011;e_=c+d*l*.6;g_=e_+Vector((d.x+q2*.8,d.y-q*.8,.35)).normalized()*l*.5;b0=len(V);V+=[c-u,c+u,e_+u*.8,e_-u*.8,g_];F+=[(b0,b0+1,b0+2,b0+3),(b0+3,b0+2,b0+4)]
gen('pst',V,F,pst)
# ---------- ışık
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];lp=nt.nodes.new('ShaderNodeLightPath');bg.inputs[0].default_value=(.20,.36,.70,1);bg.inputs[1].default_value=.62
kutu(-3.05,-3,-5.5,DY,-.1,3.8,derz,0);kutu(3,3.05,-5.5,DY,-.1,3.8,derz,0);kutu(-3,3,-5.5,DY,3.7,3.75,wy,0);kutu(-3,3,-5.55,-5.5,-.1,3.8,derz,0)
o=alan((-1.6,-3.2,3.2),(-.2,0,1.2),1.2,1.2,62,(1,.70,.42));o=alan((1.9,-3.4,2.8),(.6,0,1.),1.4,1.4,24,(1,.80,.60));alan((1.42,1.0,2.6),(.6,-1.2,.2),.8,.8,22,(.42,.62,1))
cek((.42,-4.55,1.30),(-.02,.0,1.52),42,float(os.environ.get('EX','.5')),5,4.4)
D=oku();D,_=yapistir(D,KS,f,OUT);yaz(D)
