from masa import *
random.seed(439);R=random.Random(39)
duvar('plastered_wall',1.2,(.2,.3),.9,.62,.5,kab=.06)
PW=.288;PH=PW*3000/2700;e=kagit('k39',-.104,.162,PW,PH,1.6,.0010,(.0,.007,.0,.0),.0005)
# --- papirüs yaprağı
m,nt,b=mat('papirus');N=nt.nodes
def tx(fn,nc=False):
    t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('tex/'+fn+'.png'));t.extension='EXTEND'
    if nc:t.image.colorspace_settings.name='Non-Color'
    return t
t=tx('k39p');nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs['Alpha'],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.62;b.inputs['Specular IOR Level'].default_value=.3;bumps(nt,b,[(tx('k39b',True).outputs[0],.55,.0007)])
WP=.340;HP=WP*2240/2800;nx,ny=200,160;V=[];uv=[]
def zf(u,v):
    x,y=u-.5,v-.5;z=.0022+.0012*math.sin(x*11+1)*math.sin(y*9+.4)+.0007*math.sin(x*37+y*13)
    c1=max(0,(u-.5)+(.5-v)-.62);c2=max(0,(.5-u)+(v-.5)-.72);c3=max(0,(u-.5)+(v-.5)-.76);return z+.30*c1**1.7+.30*c2**1.7+.22*c3**1.7
for i in range(ny+1):
    for j in range(nx+1):u,v=j/nx,i/ny;V.append(((u-.5)*WP,(v-.5)*HP,zf(u,v)));uv.append((u,v))
F=[(i*(nx+1)+j,i*(nx+1)+j+1,(i+1)*(nx+1)+j+1,(i+1)*(nx+1)+j) for i in range(ny) for j in range(nx)];me=bpy.data.meshes.new('p');me.from_pydata(V,[],F);ul=me.uv_layers.new()
for l in me.loops:ul.data[l.index].uv=uv[l.vertex_index]
me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.materials.append(m);o=bpy.data.objects.new('p',me);sc.collection.objects.link(o);yerles([o],.050,-.166,.0012,-3.5)
# --- katip paleti
ah,nt,b=mat('palet');cr=noisen(nt,16,6,1,18);nt.links.new(mixc(nt,cr,(.115,.050,.020),(.27,.135,.055)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.5;bumps(nt,b,[(cr,.3,.0004)])
bas=set(sc.objects);box(-.026,.026,-.098,.098,0,.0100,ah,.0022);koy=simple('oyuk',(.05,.022,.010),.7);kn=simple('kenarkoyu',(.09,.040,.016),.5)
for i,c in enumerate(((.020,.036,.150),(.165,.010,.022),(.62,.20,.30),(.25,.245,.24),(.010,.010,.010),(.80,.72,.54))):
    x=-.0118 if i%2==0 else .0118;y=.076-.027*(i//2);p,nt,b=mat('boya%d'%i);nn=noisen(nt,240,5);nt.links.new(mixc(nt,nn,tuple(v*.72 for v in c),tuple(min(1,v*1.18) for v in c)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85;bumps(nt,b,[(nn,.6,.0009)])
    lathe([(.0102,.0002),(.0096,.0009),(.0090,.0002)],x,y,.0099,kn,48);lathe([(.0091,.0005),(.0080,.0007),(.0060,.0005),(.0035,.0003),(.0001,.0003)][::-1],x,y,.0100,p,48)
box(-.0085,.0085,-.088,.004,.0096,.01025,koy,.0004)
kam=simple('kamis',(.52,.36,.14),.5);uc=simple('kamisuc',(.030,.026,.022),.8);ba=simple('bogum',(.30,.18,.065),.55)
def kamis(L,r,ucm=uc):
    bas=set(sc.objects);boru([(0,r*.80),(.0004,r*.95),(L*.33,r),(L*.335,r*1.10),(L*.345,r*1.10),(L*.35,r),(L*.68,r*.97),(L*.685,r*1.07),(L*.695,r*1.07),(L*.70,r*.96),(L,r*.88)],kam,28);boru([(L-.0005,r*.90),(L+.004,r*.98),(L+.009,r*.70),(L+.0125,r*.12)],ucm,28)
    return [o for o in sc.objects if o not in bas]
k1=kamis(.084,.0024);yerles(k1,-.0032,-.086,.0118,91);k2=kamis(.076,.0022,simple('maviuc',(.02,.035,.14),.8));yerles(k2,.0036,-.084,.0118,88)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],.116,.170,.0004,-9)
yerles(kamis(.128,.0029),.188,.095,.0034,86);yerles(kamis(.112,.0026,simple('kirmiziuc',(.15,.010,.020),.8)),.206,.108,.0030,80)
# --- su kâsesi
kase(-.198,-.082,.0004,r=.030,h=.016,col=(.36,.17,.085));su=simple('su',(.045,.060,.095),.04,0,Coat_Weight=1.0);lathe([(.0001,.0),(.0262,.0)],-.198,-.082,.0125,su,64)
# --- ham papirüs şeritleri
sr,nt,b=mat('serit');ln=noisen(nt,30,6,1,30);nt.links.new(mixc(nt,ln,(.42,.34,.13),(.66,.56,.27)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55;bumps(nt,b,[(ln,.5,.0004)])
def serit(x,y,r,L,w,z,k):
    V=[];F=[];n=40
    for i in range(n+1):
        t=i/n;xx=(t-.5)*L;zz=z+k*(2*t-1)**4*.012+.0005*math.sin(t*9);yy=.003*math.sin(t*4+k*50)
        V+=[(xx,yy-w/2,zz),(xx,yy+w/2,zz),(xx,yy+w/2,zz+.0007),(xx,yy-w/2,zz+.0007)]
    for i in range(n):
        for q in range(4):p=(q+1)%4;F.append((i*4+q,i*4+p,i*4+4+p,i*4+4+q))
    F+=[(3,2,1,0),(n*4,n*4+1,n*4+2,n*4+3)];o=obj('serit',V,F,sr,smooth=False);yerles([o],x,y,.0004,r)
for i,(x,y,r,L) in enumerate(((-.190,-.195,84,.17),(-.172,-.200,95,.18),(-.205,-.205,97,.15),(-.185,-.165,8,.075),(-.187,-.222,-6,.080))):serit(x,y,r,L,.0125,.0002+.0008*i,R.uniform(.1,.6))
area((-.95,.70,.55),(0,0,0),.40,.6,23,(1,.93,.83),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.5,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k39f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
