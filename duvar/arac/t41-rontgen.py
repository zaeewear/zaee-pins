from masa import *
random.seed(441);R=random.Random(41)
duvar('beige_wall_001',1.3,(.2,.3),.7,.50,.6,kab=.06)
PW=.336;PH=PW*2080/3000;e=kagit('k41',-.052,.198,PW,PH,1.8,.0010,(.0,.006,.0,.0),.0005)
bas=set(sc.objects);A,B=.156,.186
gv=simple('govde',(.66,.67,.66),.38,0,Coat_Weight=.2);box(-A,A,-B,B,0,.016,gv,.0040)
isk=bpy.data.materials.new('isik');isk.use_nodes=True;b=isk.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.8,.8,.8,1);b.inputs['Emission Color'].default_value=(.90,.96,1,1);b.inputs['Emission Strength'].default_value=float(os.environ.get('NE','1.25'));b.inputs['Roughness'].default_value=.35
box(-A+.013,A-.013,-B+.026,B-.013,.0155,.0166,isk,.0008)
sy=simple('syh',(.015,.015,.016),.45);ce=simple('cel',(.70,.71,.73),.22,1);gr=simple('griy',(.30,.31,.32),.6)
lathe([(.0070,0),(.0070,.0025),(.0062,.0032),(.0001,.0032)],A-.030,-B+.013,.016,ce,48);lathe([(.0018,0),(.0016,.0005),(.0001,.0007)],A-.046,-B+.013,.016,isk,24)
box(-A+.020,-A+.050,-B+.0095,-B+.0165,.0160,.0170,sy,.0008);box(-A+.022,-A+.035,-B+.0105,-B+.0155,.0165,.0186,gr,.0008)
# film: kendi ışığıyla, hafif parlak yüzey, uçları kıvrık
WP=.236;HP=WP*3082/2465
m=bpy.data.materials.new('film');m.use_nodes=True;nt=m.node_tree;N=nt.nodes;b=N['Principled BSDF'];t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('tex/k41r.png'));t.interpolation='Cubic';t.extension='EXTEND'
b.inputs['Base Color'].default_value=(.004,.006,.010,1);nt.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=float(os.environ.get('FE','1.15'));nt.links.new(t.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.16;b.inputs['Specular IOR Level'].default_value=.22
nx,ny=120,150;V=[];uv=[]
for i in range(ny+1):
    for j in range(nx+1):
        u,v=j/nx,i/ny;c1=max(0,u-.5+.5-v-.74);c2=max(0,.5-u+.5-v-.80);V.append(((u-.5)*WP,(v-.5)*HP,.0171+.0004*math.sin(u*9+1)*math.sin(v*7)+.0004+.20*c1**1.7+.16*c2**1.7));uv.append((u,v))
F=[(i*(nx+1)+j,i*(nx+1)+j+1,(i+1)*(nx+1)+j+1,(i+1)*(nx+1)+j) for i in range(ny) for j in range(nx)];me=bpy.data.meshes.new('p');me.from_pydata(V,[],F);ul=me.uv_layers.new()
for l in me.loops:ul.data[l.index].uv=uv[l.vertex_index]
me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.materials.append(m);o=bpy.data.objects.new('p',me);sc.collection.objects.link(o);yerles([o],0,.0160,0,.8)
# üst kıskaçlar
for x in(-.070,.070):box(x-.016,x+.016,B-.0235,B-.0055,.0168,.0200,ce,.0012);box(x-.012,x+.012,B-.0195,B-.0095,.0195,.0212,sy,.0008)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],-.040,-.128,.0004,-2)
strand([(-.150,-.311,.008),(-.166,-.316,.0055),(-.190,-.330,.0024),(-.225,-.330,.0022),(-.290,-.300,.0022)],.0021,sy)
# --- masa üstü: taş kâsesi, dökülen taşlar, cımbız, büyüteç
kase(.196,.232,.0004,r=.030,h=.013);kr=0
for i in range(330):
    a=R.uniform(0,6.283);r=.0235*math.sqrt(R.random());stone(.196+r*math.cos(a),.232+r*math.sin(a),.0030+.0012*R.random()+.0034*(1-r/.0235),R.uniform(.0011,.0016),kr,.35)
for i in range(46):stone(R.gauss(.192,.013),R.gauss(.176,.011),.0004,R.uniform(.0011,.0016),kr,.2)
cimbiz(.176,.028,78,.0004,.120)
def buyutec(x,y,rot):
    bas=set(sc.objects);torus_=[(.0275*math.cos(a),.0275*math.sin(a),.0045) for a in np.linspace(0,6.2832,73)];strand(torus_,.0024,sy)
    g=bpy.data.materials.new('cam');g.use_nodes=True;nt=g.node_tree;N=nt.nodes;N.clear();o_=N.new('ShaderNodeOutputMaterial');t=N.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(.96,.98,.98,1);gl=N.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.02;fr=N.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.5;x_=N.new('ShaderNodeMixShader');nt.links.new(fr.outputs[0],x_.inputs[0]);nt.links.new(t.outputs[0],x_.inputs[1]);nt.links.new(gl.outputs[0],x_.inputs[2]);nt.links.new(x_.outputs[0],o_.inputs[0])
    lathe([(.0001,.0030),(.012,.0024),(.0262,0)],0,0,.0045,g,72);S_=boru([(.0285,.0018),(.036,.0018),(.0365,.0036),(.040,.0042),(.092,.0046),(.098,.0040),(.100,.0014)],sy,32);yerles([S_],0,0,.0048,0)
    bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],x,y,.0004,rot)
buyutec(.184,-.085,-82)
area((-.95,.70,.55),(0,0,0),.40,.6,17,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,3.0,(.96,.97,1),False);isik('photo_studio_loft_hall',.32,1.0)
cek2(e,'k41f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
