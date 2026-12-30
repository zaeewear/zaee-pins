from masa import *
random.seed(442);R=random.Random(42)
duvar('wood_table_001',1.1,(.35,.1),.75,.62,.6,kab=.08)
PW=.312;PH=PW*2350/2700;e=kagit('k42',-.078,.170,PW,PH,1.5,.0010,(.007,.0,.0,.0),.0005)
BX,BY,RO=.046,-.146,-2.2;WP=.250;HP=WP*3036/2700
bas=set(sc.objects)
kn,nt,b=mat('kenar');cr=noisen(nt,18,6,1.2,16);nt.links.new(mixc(nt,cr,(.030,.016,.009),(.085,.045,.024)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42;bumps(nt,b,[(cr,.3,.0004)])
A,B,T,HH=WP/2+.0115,HP/2+.0115,.0125,.0125
for q in((-A,A,B-T,B),(-A,A,-B,-B+T)):box(*q,0,HH,kn,.0012)
for q in((-A,-A+T,-B+T+.0002,B-T-.0002),(A-T,A,-B+T+.0002,B-T-.0002)):box(*q,0,HH,kn,.0012)
m,nt,b=mat('kum');N=nt.nodes
def tx(fn,nc=False):
    t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('tex/'+fn+'.png'));t.interpolation='Cubic';t.extension='EXTEND'
    if nc:t.image.colorspace_settings.name='Non-Color'
    return t.outputs[0]
hs=N.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=1.10;hs.inputs['Value'].default_value=.72;nt.links.new(tx('k42k'),hs.inputs['Color']);nt.links.new(hs.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.62;b.inputs['Specular IOR Level'].default_value=.35;bumps(nt,b,[(tx('k42b',True),.8,.0005)])
H_=np.load('tex/k42h.npy');ny,nx=H_.shape;xs=np.linspace(-WP/2,WP/2,nx);ys=np.linspace(HP/2,-HP/2,ny);Xg,Yg=np.meshgrid(xs,ys);V=np.c_[Xg.ravel(),Yg.ravel(),(.0058+H_*.0021).ravel()]
i,j=np.mgrid[:ny-1,:nx-1];a=(i*nx+j).ravel();F=np.c_[a+nx,a+nx+1,a+1,a];me=bpy.data.meshes.new('k');me.from_pydata(V.tolist(),[],F.tolist());ul=me.uv_layers.new();li=np.zeros(len(me.loops),'i4');me.loops.foreach_get('vertex_index',li);uv=np.c_[(li%nx)/(nx-1),1-(li//nx)/(ny-1)];ul.data.foreach_set('uv',uv.astype('f4').ravel());me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.materials.append(m);o=bpy.data.objects.new('k',me);sc.collection.objects.link(o)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],BX,BY,.0004,RO)
# --- kum kâseleri
P=np.load('tex/k42p.npy')/255.;P=np.where(P<.04045,P/12.92,((P+.055)/1.055)**2.4);S=P[np.argsort(P.sum(1))]
def kummat(c,k):
    m,nt,b=mat('ks%d'%k);v=nt.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=2300;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],v.inputs['Vector']);s=nt.nodes.new('ShaderNodeSeparateColor');nt.links.new(v.outputs['Color'],s.inputs[0]);nt.links.new(mixc(nt,s.outputs[0],tuple(x*.42 for x in c),tuple(min(1,x*.95) for x in c)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.65;iv=nt.nodes.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;nt.links.new(v.outputs['Distance'],iv.inputs[1]);bumps(nt,b,[(iv.outputs[0],.8,.0005)]);return m
RK=[(.70,.40,.075),tuple(S[0]),(.42,.075,.035),tuple(S[8]),tuple(S[2]),(.40,.34,.33)]
def kumkase(x,y,r,k,ko,yg=.6):
    kase(x,y,.0004,r=r,h=.014,col=ko);mm=kummat(RK[k],k);n=44;V=[(0,0,0)];F=[];q=1+int(k)
    pr=[(1-t)**1.0 for t in np.linspace(0,1,24)]
    for i,t in enumerate(np.linspace(0,1,24)[1:]):
        for s in range(n):
            a=6.2832*s/n;rr=r*.905*t;V.append((rr*math.cos(a),rr*math.sin(a),0))
    ox,oy=R.uniform(-.2,.2)*r,R.uniform(-.2,.2)*r;V=[(vx,vy,.0098+yg*max(0,(r*.86-math.hypot(vx-ox*(1-math.hypot(vx,vy)/r),vy-oy*(1-math.hypot(vx,vy)/r))))*.52+.0007*math.sin(vx*420+q)*math.cos(vy*380)) for vx,vy,_ in V]
    F=[(0,1+s,1+(s+1)%n) for s in range(n)]+[(1+i*n+s,1+(i+1)*n+s,1+(i+1)*n+(s+1)%n,1+i*n+(s+1)%n) for i in range(22) for s in range(n)];o=obj('yigin',V,F,mm,smooth=True);yerles([o],x,y,.0004,0)
    from mathutils import noise
    for _ in range(26):
        a=R.uniform(0,6.28);d=r+abs(R.gauss(0,.006))+.001;bpy_tane(x+d*math.cos(a),y+d*math.sin(a),mm)
TANE={}
def bpy_tane(x,y,mm):
    if mm.name not in TANE:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.00026);o=bpy.context.object;o.data.materials.append(mm);TANE[mm.name]=o.data;o.location=(x,y,.0006);return
    o=bpy.data.objects.new('t',TANE[mm.name]);o.location=(x,y,.0006);sc.collection.objects.link(o)
KO=(.40,.36,.32)
for x,y,r,k in((.158,.262,.0300,0),(.214,.205,.0285,1),(.156,.186,.0275,2),(.212,.133,.0290,3),(-.176,-.052,.0290,5),(-.196,-.124,.0275,4)):kumkase(x,y,r,k,KO)
# --- bakır huni (dişli kum borusu) ve çubuğu
ba,nt,b=mat('bakir');cn=noisen(nt,60,5);nt.links.new(mixc(nt,cn,(.52,.23,.11),(.80,.42,.24)),b.inputs['Base Color']);b.inputs['Metallic'].default_value=1;nt.links.new(ramp(nt,cn,.2,.8,.18,.38),b.inputs['Roughness'])
def huni(x,y,rot,L,r1,r0,dis=True):
    P=[(0,.0002),(0,r0),(L*.30,r0+(r1-r0)*.30)]
    if dis:
        for i in range(16):
            t=.32+.026*i;rr=r0+(r1-r0)*t;P+=[(L*t,rr),(L*(t+.004),rr+.0006),(L*(t+.013),rr+.0006),(L*(t+.017),rr)]
    P+=[(L*.80,r0+(r1-r0)*.80),(L*.985,r1),(L*.99,r1+.0007),(L,r1+.0007),(L,r1-.0006),(L*.75,r0+(r1-r0)*.6),(L*.74,.0002)]
    o=boru(P,ba,56);q=o.modifiers.new('k','EDGE_SPLIT');q.split_angle=math.radians(40);tl=math.degrees(math.atan2(r1-r0,L));o.rotation_euler=(0,math.radians(-tl)*-1*0,0);bpy.context.view_layer.update();yerles([o],x,y,.0004+r1+.0005,rot)
huni(-.232,-.262,63,.125,.0088,.0024);huni(-.186,-.300,80,.118,.0080,.0020)
ucr=[kummat(RK[0],0),kummat(RK[1],1)]
for cx,cy,mm in((-.232,-.262,ucr[0]),(-.186,-.300,ucr[1])):
    for _ in range(150):bpy_tane(cx+R.gauss(-.003,.0055),cy+R.gauss(-.005,.005),mm)
# yumuşak fırça
yerles([boru([(0,.0022),(.004,.0034),(.060,.0040),(.090,.0030),(.094,.0038),(.108,.0040)],kn,32),boru([(.0945,.0042),(.112,.0044)],ba,32)],.186,.062,.0045,-14) if 0 else None
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.93,.83),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,3.6,(1,.96,.90),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k42f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
