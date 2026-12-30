from masa import *
import pickle
random.seed(438)
duvar('concrete_wall_006',1.2,(.2,.3),.55,.42,.5,kab=.06)
PW=.276;PH=PW*2900/2700;e=kagit('k38',.112,.158,PW,PH,-1.8,.0010,(.007,.0,.0,.0),.0005)
PX,PY,RO=-.060,-.132,3
bas=set(sc.objects)
akr=simple('akrilik',(.010,.010,.011),.13,0,Coat_Weight=.5);box(-.176,.176,-.163,.163,0,.0050,akr,.0020)
cv_=simple('vida',(.62,.62,.63),.25,1)
for x in(-.164,.164):
    for y in(-.151,.151):lathe([(.0001,.0036),(.0036,.0034),(.0046,.0024),(.0048,0)],x,y,.0050,cv_,40)
ne=bpy.data.materials.new('neon');ne.use_nodes=True;nt=ne.node_tree;b=nt.nodes['Principled BSDF'];lw=nt.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.42
nt.links.new(mixc(nt,ramp(nt,lw.outputs['Facing'],.10,.62,0,1),(1,.13,.085),(1,.004,.008)),b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=float(os.environ.get('NE','4.2'));b.inputs['Base Color'].default_value=(.3,.01,.01,1);b.inputs['Roughness'].default_value=.06
kau=simple('kaucuk',(.012,.012,.013),.55);sef=simple('sefaf',(.70,.72,.74),.12,0,Alpha=.55)
U=.474e-3;Z=.0145;L=pickle.load(open('tex/k38.pkl','rb'));uclar=[]
def tup_(P,r,m):return strand(P,r,m)
for q in L:
    n=len(q)
    if n<90:kes=3
    else:kes=9 if n>1000 else 5
    i0=int(np.argmax(q[:,1])) if n>1000 else int(np.argmin(q[:,1]));q=np.roll(q,-i0,0);r=.00185 if n>90 else .0015
    P=[(p[0]*U,-p[1]*U,Z) for p in q[kes:-kes]]
    tup_(P,r,ne)
    for a,b_ in((P[0],P[5]),(P[-1],P[-6])):
        d=np.array(a)-np.array(b_);d/=np.linalg.norm(d);t0=np.array(b_)+d*(np.linalg.norm(np.array(a)-np.array(b_))-.0045);t1=np.array(a)+d*.0006
        cu=strand([tuple(t0),tuple((t0+t1)/2),tuple(t1)],r*1.32,kau);cu.data.use_fill_caps=True;s=np.array(t1);strand([tuple(s-d*.001),(s[0],s[1],Z-.004),(s[0],s[1],.0045)],.0009,kau);uclar.append(s)
    adim=max(60,n//max(2,round(n/210)))
    for i in range(adim//2,n-10,adim):
        p=q[i];x,y=p[0]*U,-p[1]*U;lathe([(.0026,0),(.0026,.0010),(.0012,.0016),(.0011,Z-.0050-.0016),(.0017,Z-.0050-.0008)],x,y,.0050,sef,20)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],PX,PY,.0004,RO)
# --- trafo
bas=set(sc.objects);tr=simple('trafo',(.62,.61,.57),.42,0);box(-.024,.024,-.043,.043,0,.026,tr,.0030);et=simple('etiket',(.80,.78,.72),.6);box(-.017,.017,-.020,.018,.0255,.0262,et,.0002);ya=simple('yazi',(.03,.03,.03),.6)
for k,(w,y) in enumerate(((.024,.012),(.018,.007),(.026,.001),(.020,-.004),(.014,-.009),(.022,-.014))):box(-.013,-.013+w*.96,y-.0008,y+.0008,.0260,.0264,ya,.00005)
box(-.030,.030,.036,.0385,0,.0020,tr,.0008);box(-.030,.030,-.0385,-.036,0,.0020,tr,.0008)
for x in(-.013,.013):lathe([(.0060,0),(.0060,.004),(.0046,.0042),(.0046,.010),(.0030,.0104),(.0001,.0104)],x,.050,.013,kau,32)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],.192,-.225,.0004,-7)
def kablo(P,r,m):strand(P,r,m)
kablo([(.186,-.168,.013),(.180,-.140,.0065),(.166,-.100,.0022),(.150,-.075,.0022),(.128,-.078,.0040),(.112,-.082,.0068),(.090,-.084,.0070)],.0017,kau);kablo([(.212,-.172,.013),(.214,-.135,.0065),(.196,-.085,.0022),(.164,-.055,.0022),(.130,-.058,.0045),(.112,-.062,.0068),(.088,-.063,.0070)],.0017,simple('kirmizikab',(.45,.015,.015),.45))
for x,y in((.090,-.084),(.088,-.063)):lathe([(.0001,.0052),(.0034,.0050),(.0040,.0040),(.0040,0)],x,y,.0054,kau,28)
# --- bükülmemiş cam borular
gl=bpy.data.materials.new('camboru');gl.use_nodes=True;nt=gl.node_tree;N=nt.nodes;N.clear();o_=N.new('ShaderNodeOutputMaterial');t=N.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(.93,.95,.95,1);d=N.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(.75,.77,.78,1);g=N.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.04;lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.55;mr=ramp(nt,lw.outputs['Facing'],.45,1.0,.06,.75);a=N.new('ShaderNodeMixShader');nt.links.new(mr,a.inputs[0]);nt.links.new(t.outputs[0],a.inputs[1]);nt.links.new(d.outputs[0],a.inputs[2]);fr=N.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.6;x_=N.new('ShaderNodeMixShader');nt.links.new(fr.outputs[0],x_.inputs[0]);nt.links.new(a.outputs[0],x_.inputs[1]);nt.links.new(g.outputs[0],x_.inputs[2]);nt.links.new(x_.outputs[0],o_.inputs[0])
R=random.Random(3)
for i in range(5):
    x=-.226+i*.0135;y0=.075+R.uniform(-.012,.012);y1=y0+.235+R.uniform(-.02,.01);k=R.uniform(-.006,.006);strand([(x,y0,.0026),(x+k*.5,(y0+y1)/2,.0026),(x+k,y1,.0026)],.0022,gl)
# yarım bükülmüş parça
P=[(-.128+.0+.026*math.cos(a),.205+.026*math.sin(a),.0026) for a in np.linspace(-1.4,3.6,40)];q=P[-1];P+= [(q[0]+.0012*i,q[1]-.0030*i,.0026) for i in range(1,26)];strand(P,.0022,gl)
area((-.95,.70,.55),(0,0,0),.40,.6,11,(1,.95,.88),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,2.3,(.94,.96,1),False);isik('photo_studio_loft_hall',.26,1.0)
cek2(e,'k38f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
