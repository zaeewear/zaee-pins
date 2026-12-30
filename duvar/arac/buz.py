import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
from mathutils import Matrix, noise as mn
R=random.Random(5);rng=np.random.default_rng(5);SL='ince-kumas-zaee-nakisli-oversize-premium-zip-hoodie'
sy=simple('siyah',(.014,.014,.016),.45);bey=simple('beyaz',(.80,.81,.83),.25);lac=simple('lac',(.020,.040,.13),.4);pem=simple('pembe',(.72,.22,.32),.35);cel=simple('celik',(.42,.44,.47),.35,.9);kau=simple('kaucuk',(.020,.020,.022),.65);kap=simple('kap',(.055,.06,.07),.35,.4)
# ---------- buz: paten izleri dokusu (4 m karo)
S=4096;a=np.zeros((S,S),'f4')
for i in range(1500):
    x,y=rng.uniform(0,S,2);th=rng.uniform(0,6.28);k=rng.normal(0,.0016);L_=int(rng.uniform(200,1700));t=np.arange(0,L_,8);an=th+k*t;px=x+np.cumsum(np.cos(an))*8;py=y+np.cumsum(np.sin(an))*8;v=float(rng.uniform(.15,.75));w=1 if rng.random()<.75 else 2
    for ox in(-S,0,S):
        for oy in(-S,0,S):
            q=np.c_[px+ox,py+oy]
            if q[:,0].max()<0 or q[:,0].min()>S or q[:,1].max()<0 or q[:,1].min()>S:continue
            b_=np.zeros_like(a) if 0 else a;cv2.polylines(b_,[np.int32(q*8)],False,v,w,cv2.LINE_AA,3)
cv2.imwrite('tex/buz.png',np.uint8(np.clip(a,0,1)*255))
bz,nt,b=mat('buz');L=nt.links;uv=nt.nodes.new('ShaderNodeUVMap')
def iz(o,rot):
    mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/o,)*3;mp.inputs['Rotation'].default_value=(0,0,rot);L.new(uv.outputs[0],mp.inputs[0]);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/buz.png',check_existing=True);t.image.colorspace_settings.name='Non-Color';L.new(mp.outputs[0],t.inputs[0]);return t.outputs[0]
mxm=nt.nodes.new('ShaderNodeMath');mxm.operation='MAXIMUM';L.new(iz(3.1,0),mxm.inputs[0]);L.new(iz(5.3,.9),mxm.inputs[1])
# çizgiler ve orta yuvarlak: konuma göre boya
P=4096;SX=20.;T=Image.new('RGB',(P,P),(226,236,244));D=ImageDraw.Draw(T);u=lambda x,y:((x+SX/2)/SX*P,(SX-(y+4))/SX*P)
def daire(x,y,r,w,c):p,q=u(x-r,y+r),u(x+r,y-r);D.ellipse((*p,*q),outline=c,width=int(w/SX*P))
CY=6.3;daire(0,CY,3.6,.11,(30,58,140))
c_,al=logo(SL,1500,(30,58,140));lw=4.6;W_=int(lw/SX*P);h_=int(W_*c_.height/c_.width*1.9);x0,y0=u(-lw/2,CY+h_/P*SX/2);T.paste(c_.resize((W_,h_),3),(int(x0),int(y0)),al.resize((W_,h_),3))
for s in(-1,1):p=u(-10,CY);
D.rectangle((*u(-10,CY+7.6),*u(10,CY+7.3)),fill=(214,92,122))
T.save('tex/buzcizgi.png');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/SX,1/SX,1);mp.inputs['Location'].default_value=(.5,4/SX,0);tc=nt.nodes.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],mp.inputs[0]);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/buzcizgi.png');t.extension='EXTEND';L.new(mp.outputs[0],t.inputs[0])
mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(.90,.94,.97,1);mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=.55;L.new(mxm.outputs[0],mu.inputs[0]);L.new(mu.outputs[0],mx.inputs[0]);L.new(t.outputs[0],mx.inputs[6]);hv=nt.nodes.new('ShaderNodeHueSaturation');hv.inputs['Value'].default_value=.80;L.new(mx.outputs[2],hv.inputs['Color']);L.new(hv.outputs[0],b.inputs['Base Color'])
ad=nt.nodes.new('ShaderNodeMath');ad.operation='ADD';L.new(ramp(nt,noise(nt,.9,6),.35,.75,.055,.17),ad.inputs[0]);m2=nt.nodes.new('ShaderNodeMath');m2.operation='MULTIPLY';m2.inputs[1].default_value=.35;L.new(mxm.outputs[0],m2.inputs[0]);L.new(m2.outputs[0],ad.inputs[1]);L.new(ad.outputs[0],b.inputs['Roughness']);b.inputs['IOR'].default_value=1.6;bu=nt.nodes.new('ShaderNodeBump');bu.invert=True;bu.inputs['Strength'].default_value=.35;bu.inputs['Distance'].default_value=.002;L.new(mxm.outputs[0],bu.inputs['Height']);bu2=nt.nodes.new('ShaderNodeBump');bu2.inputs['Strength'].default_value=.05;bu2.inputs['Distance'].default_value=.02;L.new(noise(nt,1.6,4),bu2.inputs['Height']);L.new(bu2.outputs[0],bu.inputs['Normal']);L.new(bu.outputs[0],b.inputs['Normal'])
yuzey((-16,-6,0),(16,-6,0),(16,24,0),(-16,24,0),bz,32,30)
# ---------- kenar panoları (yuvarlak köşe), cam
XB,YB,r=13.,22.,6.5;P_=[(-XB,-6)]+[(-XB+r-r*math.cos(a),YB-r+r*math.sin(a)) for a in np.linspace(0,math.pi/2,28)]+[(XB-r+r*math.sin(a),YB-r+r*math.cos(a)) for a in np.linspace(0,math.pi/2,28)]+[(XB,-6)]
def serit(P,z0,z1,m,of=0):n=len(P);return gen('sr',[(x,y+of,z) for z in(z0,z1) for x,y in P],[(i,i+1,n+i+1,n+i) for i in range(n-1)],m)
serit(P_,.0,1.10,bey);serit(P_,.0,.20,pem,-.012);tel([(x,y,1.11) for x,y in P_],.05,lac)
cm,nt,b=mat('cm');b.inputs['Base Color'].default_value=(.85,.93,1,1);b.inputs['Roughness'].default_value=.03;b.inputs['Alpha'].default_value=.10;serit(P_,1.12,2.75,cm)
d=0
for i in range(len(P_)-1):
    p,q=np.array(P_[i]),np.array(P_[i+1]);l=np.linalg.norm(q-p);n=max(1,int(round(l/1.3)));
    for j in range(n):
        if l<1 and i%2:continue
        a_=p+(q-p)*j/n;tel([(*a_,1.1),(*a_,2.75)],.022,cel)
def pano(x,w,tip):
    h=.66;T=Image.new('RGB',(1600,int(1600*h/w)),(20,34,92) if tip else (222,112,140));c,al=logo(SL,980,(244,246,250));T.paste(c,((1600-c.width)//2,(T.height-c.height)//2),al);fn='tex/pn%d.png'%int(x*10+200);T.save(fn);m,nt,b=mat('pn');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.3;yuzey((x-w/2,YB-.03,.32),(x+w/2,YB-.03,.32),(x+w/2,YB-.03,.32+h),(x-w/2,YB-.03,.32+h),m,1,1)
for i,x in enumerate((-4.6,-1.55,1.5,4.55)):pano(x,2.75,i%2)
# ---------- tribün
bet=simple('beton',(.10,.11,.13),.8);V=[];F=[]
def otur(x,y,z):
    k=len(V)
    for bx in((-.22,.22,-.20,.20,.40,.46),(-.22,.22,.17,.23,.46,.90)):
        x0,x1,y0,y1,z0,z1=bx;k=len(V);V.extend([(x+a_,y+b_,z+c) for c in(z0,z1) for a_,b_ in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]);F.extend([tuple(k+q for q in f) for f in((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))])
for i in range(16):
    y=YB+1.6+i*.85;z=.9+i*.46;kutu(-22,22,y-.42,y+14,-.2 if i==0 else z-.46,z,bet,0)
    for j in range(76):
        x=-20.5+j*.545
        if abs((x+20.5)%8.2-4.1)<.45:continue
        otur(x,y,z)
gen('kol',V,F,lac,None,False);yuzey((-40,YB+17,0),(40,YB+17,0),(40,YB+17,22),(-40,YB+17,22),simple('dv',(.045,.055,.085),.8),1,1)
for s in(-1,1):yuzey((s*21,-10,0),(s*21,42,0),(s*21,42,20),(s*21,-10,20),simple('dv2',(.05,.06,.09),.8),1,1)
yuzey((-40,-10,15.5),(40,-10,15.5),(40,42,15.5),(-40,42,15.5),simple('tv',(.05,.055,.07),.8),1,1)
for y in range(-2,40,5):
    for z in(13.2,14.8):tel([(-22,y,z),(22,y,z)],.09,cel)
    for i in range(24):x=-22+i*1.83;tel([(x,y,13.2 if i%2 else 14.8),(x+1.83,y,14.8 if i%2 else 13.2)],.045,cel)
arm=isikli('arm',(.90,.95,1),16)
for y in range(1,38,5):
    for x in(-9,-5.4,5.4,9):kutu(x-.8,x+.8,y-.22,y+.22,12.8,12.9,arm,0);alan((x,y,12.7),(x*.6,y,0),1.6,.5,330,(.90,.95,1)).visible_glossy=False
# ---------- skor küpü: ürün
f=urun(SL,0);bh=int(f.width*.13);Hh=min(f.height,int(f.width*1.30));A=Image.new('RGB',(f.width,Hh+bh),(222,112,140));A.paste(f.crop((0,0,f.width,Hh)),(0,0));c_,al=logo(SL,int(f.width*.34),(255,255,255));A.paste(c_,((A.width-c_.width)//2,Hh+(bh-c_.height)//2),al);A.save('tex/bzaf.png')
w,h=3.9,3.9*A.height/A.width;C=Vector((0,11.6,2.05));yaw=math.radians(11);M=Matrix.Translation(C)@Matrix.Rotation(yaw,4,'Z');once=set(sc.collection.objects);d=w/2+.25;ek=isikli('ek',K+'tex/bzaf.png',.95)
kutu(-d,d,-d,d,-.16,h+.18,kap,.06);kutu(-d-.10,d+.10,-d-.10,d+.10,h+.18,h+1.05,lac,.05);kutu(-d-.06,d+.06,-d-.06,d+.06,-.40,-.16,lac,.04)
for a_ in range(4):
    o=yuzey((-w/2,-d-.02,0),(w/2,-d-.02,0),(w/2,-d-.02,h),(-w/2,-d-.02,h),ek,1,1);o.matrix_world=Matrix.Rotation(a_*math.pi/2,4,'Z')
    T=Image.new('RGB',(1800,300),(6,10,30));c,al=logo(SL,1000,(255,255,255));T.paste(c,(400,(300-c.height)//2),al);T.save('tex/bzust.png');o=yuzey((-w/2,-d-.115,h+.29),(w/2,-d-.115,h+.29),(w/2,-d-.115,h+.29+w/6),(-w/2,-d-.115,h+.29+w/6),isikli('ust',K+'tex/bzust.png',2.2),1,1);o.matrix_world=Matrix.Rotation(a_*math.pi/2,4,'Z')
    o=kutu(-d+.05,d-.05,-d-.075,-d-.05,-.31,-.25,isikli('led',(1,.38,.55),6),0);o.matrix_world=Matrix.Rotation(a_*math.pi/2,4,'Z')
for x in(-1,1):
    for y in(-1,1):tel([(x*d*.8,y*d*.8,h+1.0),(x*d*.5,y*d*.5,12)],.025,cel)
for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
KS=[tuple(M@Vector(v)) for v in((-w/2,-d-.025,h),(w/2,-d-.025,h),(w/2,-d-.025,0),(-w/2,-d-.025,0))]
# ---------- önde: hokey sopası ve disk
def torna(x,y,z,pr_,M_,k=72):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('tn',[(x+r_*math.cos(a),y+r_*math.sin(a),z+h_) for r_,h_ in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],M_)
px,py=-.62,3.52;torna(px,py,0,[(.001,.0005),(.0365,.0005),(.0381,.002),(.0381,.0235),(.0365,.0254),(.001,.0254)],kau)
T=Image.new('RGBA',(600,600),(0,0,0,0));c,al=logo(SL,430,(238,240,244));T.paste(c,((600-c.width)//2,(600-c.height)//2),al);T.save('tex/disk.png');m,nt,b=mat('ds');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/disk.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);e=.034;yuzey((px-e,py-e,.0257),(px+e,py-e,.0257),(px+e,py+e,.0257),(px-e,py+e,.0257),m,1,1)
# sopa: bıçak (+eğim) ve sap
once=set(sc.collection.objects);V=[];n=26
for i in range(n):
    u_=i/(n-1);x=.31*u_;hh=.074*(1 if u_<.85 else math.sqrt(max(.02,1-((u_-.85)/.15)**2)));y=-.035*u_**2.2;z0=.0+.004*u_
    for yy in(-.0035,.0035):V+=[(x,y+yy,z0),(x,y+yy,z0+hh)]
F=[]
for i in range(n-1):a=4*i;b_=a+4;F+=[(a,b_,b_+1,a+1),(a+2,a+3,b_+3,b_+2),(a+1,b_+1,b_+3,a+3),(a,a+2,b_+2,b_)]
F.append((0,1,3,2));F.append((4*n-4,4*n-2,4*n-1,4*n-3));gen('bc',V,F,bey,None,False)
for q in(.05,.085,.12,.155,.19,.225):kutu(q-.014,q+.014,-.035*(q/.31)**2.2-.0048,-.035*(q/.31)**2.2+.0048,-.0005,.0755,sy,.001)
dr=Vector((-.70,.0,.42)).normalized();q0=Vector((.012,0,.035));m_=Matrix.Translation(q0)@dr.to_track_quat('X','Z').to_matrix().to_4x4()
o=kutu(-.01,1.45,-.0105,.0105,-.0155,.0155,sy,.004);o.matrix_world=m_
for i in range(9):o=kutu(1.16+i*.031,1.16+i*.031+.027,-.0118,.0118,-.0168,.0168,pem,.003);o.matrix_world=m_
# yatır: sopa buzun üstünde
MM=Matrix.Translation((-.10,3.62,.040))@Matrix.Rotation(math.radians(-152),4,'Z')@Matrix.Rotation(math.radians(92),4,'X')@Matrix.Translation((0,0,-.03))
for o in set(sc.collection.objects)-once:o.matrix_world=MM@o.matrix_world
dunya((.6,.7,.9),.10)
cek((.30,-.35,.62),(-.02,11.6,3.95),44,float(os.environ.get('EX','-.1')),9,9.);sc.camera.data.clip_end=300
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
