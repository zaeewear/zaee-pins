from masa import *
random.seed(427)
duvar('plywood',1.2,(.15,.35),.80,1.0,.5,kab=.08)
PW=.290;PH=PW*3400/2500;e=kagit('k27',-.112,.118,PW,PH,1.8,.0010,(.003,.007,.0,.006),.0007)
src=open('t20-bere.py').read();exec(src[src.index('def yun'):src.index('PA=yun')])
KR=yun('kr',(150,20,30));BJ=yun('bj',(226,204,176));SY=yun('sy',(24,23,25));SY.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.12
for q_ in(KR,BJ):q_.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.22
T=np.load('tex/k27w.npy')[::-1];NY,NX=T.shape;PAL=np.array([(20,19,20),(150,22,30),(222,198,170),(226,222,212),(140,66,44)])/255.;LIN=PAL**2.2*.95
CX,CY,RO=.108,-.122,-2.2;WW=.212;px=WW/NX;ry=px*811/1372*NX/NX*1372/811*1.0;ry=WW*(1372/811)/NY;HI=.318;Zc=.0125
ah,nt,b=mat('tezgah');w=noisen(nt,14,6,1,1,.6);mp=nt.nodes.new('ShaderNodeMapping');b.inputs['Roughness'].default_value=.42;b.inputs['Coat Weight'].default_value=.15
co=nt.nodes.new('ShaderNodeTexCoord');mp.inputs['Scale'].default_value=(9,160,160);t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1;t.inputs['Detail'].default_value=6;nt.links.new(co.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],t.inputs[0]);nt.links.new(mixc(nt,ramp(nt,t.outputs[0],.32,.70,0,1),(.40,.21,.09),(.62,.38,.19)),b.inputs['Base Color']);bumps(nt,b,[(t.outputs[0],.35,.0004)])
bas=set(sc.objects)
FW=WW+.054;y0=-HI/2;y1=HI/2
def cubuk(L,bw,h,x,y,z,dik):
    o=box(-L/2,L/2,-bw/2,bw/2,0,h,ah,.0022);from mathutils import Matrix
    o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(90 if dik else 0),4,'Z')@o.matrix_world
for s in(-1,1):cubuk(HI+.034,.017,.015,s*(FW/2-.0085),0,0,True)
for y in(y0-.004,y1+.004):cubuk(FW+.012,.019,.013,0,y,.0045,False)
# çözgü ipleri
cz=simple('cozgu',(.80,.74,.62),.8,0,Sheen_Weight=.3);X0=-WW/2+px/2
for i in range(NX):
    x=X0+i*px;boru([(0,.00026),(HI+.022,.00026)],cz,6);o=[q for q in sc.objects if q not in bas][-1];from mathutils import Matrix
    o.matrix_world=Matrix.Translation((x+R(-.00015,.00015),y0-.011,.0180))@Matrix.Rotation(math.radians(90),4,'Z')@o.matrix_world
Zc=.0180
# atkı: her sıra kendi renginde gerçek ip
r=np.random.default_rng(8);c0=np.interp(np.arange(NX),np.linspace(0,NX-1,9),[168,196,182,210,190,172,202,186,164]);top_=np.int32(np.round((c0+r.normal(0,1.5,NX))/5)*5);SEG=6;V=[];F=[];C=[];nv=0
ST=.012
for j in range(int(top_.max())):
    ok=top_>j;i=0;yy=y0+ST+(j+.5)*ry
    while i<NX:
        if not ok[i]:i+=1;continue
        k=i
        while k<NX and ok[k]:k+=1
        if k-i>=2:
            n=(k-i)*3;xs=X0+(i-.5)*px+np.arange(n+1)*px/3;ph=(xs-X0)/px*math.pi+(j%2)*math.pi;zc=.00032*np.cos(ph);yc=yy+.00010*np.sin(xs*90+j*1.7)+r.normal(0,.00004);ci=np.clip(np.floor((xs-X0)/px+.5-1e-6).astype(int),0,NX-1);col=LIN[T[j,ci]]*(1+r.normal(0,.05))*(1+r.normal(0,.03,(n+1,1)))
            a=np.arange(SEG)*2*math.pi/SEG;ye=ry*.64;ze=.00066;taper=np.ones(n+1);taper[[0,-1]]=.35
            P=np.stack([np.repeat(xs[:,None],SEG,1),yc[:,None]+ye*np.cos(a)[None]*taper[:,None] if np.ndim(yc) else yc+ye*np.cos(a)[None]*taper[:,None],Zc+zc[:,None]+ze*np.sin(a)[None]*taper[:,None]],2).reshape(-1,3);V.append(P);C.append(np.repeat(col,SEG,0))
            q=np.arange(n)[:,None]*SEG+np.arange(SEG)[None];q2=np.arange(n)[:,None]*SEG+(np.arange(SEG)[None]+1)%SEG;F.append(np.stack([q,q2,q2+SEG,q+SEG],2).reshape(-1,4)+nv);nv+=len(P)
        i=k
V=np.concatenate(V);F=np.concatenate(F);C=np.concatenate(C).clip(0,1);print('atki',len(V))
me=bpy.data.meshes.new('atki');me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype('f4').ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.astype('i4').ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4'));me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.update(calc_edges=True)
at=me.color_attributes.new('renk','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.c_[C,np.ones(len(C))].astype('f4').ravel())
m,nt,b=mat('atkim');v=nt.nodes.new('ShaderNodeVertexColor');v.layer_name='renk';nt.links.new(v.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.92;b.inputs['Sheen Weight'].default_value=.25;b.inputs['Specular IOR Level'].default_value=.15;bumps(nt,b,[(noisen(nt,2400,3),.45,.0002)]);me.materials.append(m);o=bpy.data.objects.new('atki',me);sc.collection.objects.link(o)
bpy.context.view_layer.update();yerles([q for q in sc.objects if q not in bas],CX,CY,.0004,RO)
# yumaklar: kırmızının ucu tezgâha gider
yumak(-.205,-.150,.036,KR,1,uc=[(-.190,-.180,.004),(-.150,-.205,.0014),(-.100,-.180,.0014),(-.060,-.200,.0014),(-.044,-.186,.008),(-.024,-.168,.0190),(-.006,-.152,.0212),(.004,-.146,.0208)])
yumak(-.118,-.128,.031,BJ,2,uc=[(-.110,-.158,.003),(-.080,-.150,.0014),(-.066,-.115,.0014),(-.052,-.140,.0014)])
yumak(-.150,-.232,.033,SY,3)
# mekik
def mekik(x,y,rot,m):
    bas=set(sc.objects);L=.150;S=48
    def halka(w,h,z):return [(L/2*math.copysign(abs(math.cos(a))**1.0,math.cos(a))*w,.0125*math.sin(a)*(1-.55*abs(math.cos(a))**3)*h,z) for a in [2*math.pi*k/S for k in range(S)]]
    dis=[halka(.98,.95,.0),halka(1,1,.0020),halka(1,1,.0085),halka(.985,.93,.0100),halka(.62,.60,.0100),halka(.60,.56,.0040)];V=sum(dis,[]);F=[(i*S+k,i*S+(k+1)%S,(i+1)*S+(k+1)%S,(i+1)*S+k) for i in range(5) for k in range(S)]+[tuple(range(5*S,6*S))];obj('mekik',V,F,ah,smooth=False).modifiers.new('b','BEVEL').width=.0006
    Q=[];n=900
    for i in range(n):
        u=i/(n-1);a=u*2*math.pi*34;xx=(abs((u*3)%2-1)*2-1)*.034;Q.append((xx,math.cos(a)*.0048,.0085+math.sin(a)*.0042))
    ipt(Q,.00085,m);yerles([o for o in sc.objects if o not in bas],x,y,.0004,rot)
mekik(.150,.235,-18,KR);mekik(.170,.180,-9,BJ)
makas(.100,.110,-160,z=.0006,L=.090) if 0 else None
igne(.085,.130,30,(.65,.02,.03),.0004);igne(.105,.112,-15,(.9,.9,.88),.0004)
area((-.95,.70,.60),(0,0,0),.40,.6,25,(1,.94,.86),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.45,1.0)
cek2(e,'k27f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.20')),f=10)
