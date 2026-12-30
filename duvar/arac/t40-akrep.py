from masa import *
random.seed(440);R=random.Random(40)
duvar('rough_linen',.8,(.2,.3),.8,.62,.6,kab=.06)
PW=.372;PH=PW*2250/3000;e=kagit('k40',-.034,.156,PW,PH,1.4,.0010,(.0,.007,.0,.0),.0005)
BX,BY,RO=-.012,-.156,-1.6
bas=set(sc.objects)
ah,nt,b=mat('kutu');cr=noisen(nt,14,7,1.2,16);nt.links.new(mixc(nt,cr,(.30,.17,.080),(.50,.32,.17)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45;bumps(nt,b,[(cr,.25,.0004)])
A,B,T,HH=.188,.142,.012,.030
for q in((-A,A,B-T,B),(-A,A,-B,-B+T)):box(*q,0,HH,ah,.0012)
for q in((-A,-A+T,-B+T+.0002,B-T-.0002),(A-T,A,-B+T+.0002,B-T-.0002)):box(*q,0,HH,ah,.0012)
m,nt,b=mat('astar');N=nt.nodes
def tx(fn,nc=False):
    t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('tex/'+fn+'.png'));t.interpolation='Cubic'
    if nc:t.image.colorspace_settings.name='Non-Color'
    return t.outputs[0]
nt.links.new(tx('k40d'),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;b.inputs['Specular IOR Level'].default_value=.15;bumps(nt,b,[(tx('k40db',True),.6,.0004)])
Z=.0062;me=bpy.data.meshes.new('a');me.from_pydata([(-A+T,-B+T,Z),(A-T,-B+T,Z),(A-T,B-T,Z),(-A+T,B-T,Z)],[],[(0,1,2,3)]);ul=me.uv_layers.new()
for l,c in zip(me.loops,((0,0),(1,0),(1,1),(0,1))):ul.data[l.index].uv=c
me.materials.append(m);o=bpy.data.objects.new('a',me);sc.collection.objects.link(o)
# --- iplik dolgu
def iplik(n,c1,c2,sar=.0011):
    m,nt,b=mat(n);N=nt.nodes;uv=N.new('ShaderNodeUVMap');mp=N.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,.30);nt.links.new(uv.outputs[0],mp.inputs[0]);w=N.new('ShaderNodeTexWave');w.wave_type='BANDS';w.bands_direction='X';w.inputs['Scale'].default_value=390;w.inputs['Distortion'].default_value=2.2;w.inputs['Detail'].default_value=2;w.inputs['Detail Scale'].default_value=.6;nt.links.new(mp.outputs[0],w.inputs['Vector'])
    nt.links.new(mixc(nt,w.outputs['Fac'],c1,c2),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.38;b.inputs['Sheen Weight'].default_value=.3;b.inputs['Anisotropic'].default_value=.5;bumps(nt,b,[(w.outputs['Fac'],.6,.00022)]);return m
KR=iplik('krem',(.50,.44,.36),(.80,.74,.65));KI=iplik('kirmizi',(.26,.004,.010),(.52,.012,.022));SI=iplik('siyah',(.010,.009,.011),(.035,.032,.036))
def cr_(P,n):
    P=np.array(P,float);t=np.linspace(0,len(P)-1,n);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for s in t:
        i=min(int(s),len(P)-2);u=s-i;a,b,c,d=Q[i:i+4];o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.array(o)
def dolgu(P,w,h,mt,z=0,us=2.6,pip=True,n=46,ucl=(1,1)):
    # P: orta çizgi, w: yarı genişlikler; kabarık iplik dolgusu + kırmızı kordon
    C=cr_(P,n);W=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(w)),w);t=np.linspace(-1,1,n);zar=np.ones(n);ke=np.clip(1-np.abs(t)**us,0,1)**(1/us)
    if ucl[0]:zar[t<0]=ke[t<0]
    if ucl[1]:zar[t>=0]=ke[t>=0]
    W=np.maximum(W*zar,.00012);d=np.gradient(C,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-12;nn=np.c_[-d[:,1],d[:,0]];s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]
    K=18;V=[];uv=[];mw=W.max()
    for i in range(n):
        for j in range(K+1):
            a=math.pi*j/K;x=-math.cos(a);V.append((C[i,0]+nn[i,0]*x*W[i],C[i,1]+nn[i,1]*x*W[i],Z+z+.0002+h*(math.sin(a)**.75)*min(1,(W[i]/mw)**.6)));uv.append((s[i],x*W[i]))
    F=[(i*(K+1)+j,(i+1)*(K+1)+j,(i+1)*(K+1)+j+1,i*(K+1)+j+1) for i in range(n-1) for j in range(K)];o=obj('dolgu',V,F,mt,smooth=True);ul=o.data.uv_layers.new()
    for l in o.data.loops:ul.data[l.index].uv=uv[l.vertex_index]
    if pip:
        E=[(C[i,0]+nn[i,0]*W[i],C[i,1]+nn[i,1]*W[i],Z+z+.0007) for i in range(n)]+[(C[i,0]-nn[i,0]*W[i],C[i,1]-nn[i,1]*W[i],Z+z+.0007) for i in range(n-1,-1,-1)]
        E=[p for i,p in enumerate(E) if i==0 or math.dist(p,E[i-1])>.0002];strand(E+[E[0]],.00135,KI)
    return C,W
def motif(P,w,z,mt=SI):dolgu(P,w,.0009,mt,z,2.0,False,24)
# karın halkaları (baş solda)
xs=[-.012,.002,.0155,.0285,.041,.0525,.063];ws=[.0205,.0225,.0230,.0215,.0190,.0160,.0128]
for i,(x,w) in enumerate(zip(xs,ws)):
    c=.0016*(i-1);y=0;dolgu([(x-.0010*0,y-w),(x+.0022,y-w*.5),(x+.0030,y),(x+.0022,y+w*.5),(x,y+w)],[.0047,.0056,.0058,.0056,.0047],.0042,KR,us=3.6)
    for s in(-1,1):motif([(x+.0024,s*w*.24),(x+.0018,s*w*.50),(x+.0006,s*w*.74)],[.0020,.0024,.0012],.0038)
# baş zırhı
dolgu([(-.0215,0),(-.035,0),(-.050,0),(-.0585,0)],[.0195,.0200,.0170,.0125],.0062,KR,us=3.0)
for s in(-1,1):
    motif([(-.026,s*.0065),(-.036,s*.0095),(-.046,s*.0085)],[.0030,.0036,.0012],.0052);lathe([(.0022,0),(.0020,.0012),(.0012,.0020),(.0001,.0023)],-.0495,s*.0030,Z+.0056,SI,28)
    dolgu([(-.0575,s*.0045),(-.0640,s*.0062),(-.0690,s*.0040)],[.0030,.0034,.0010],.0030,KR)
# kuyruk
K_=cr_([(.071,0),(.090,-.007),(.113,-.006),(.131,.012),(.134,.038),(.120,.060),(.097,.068)],300);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K_,axis=0),axis=1))];n=7
for i in range(n):
    a,b_=[np.argmin(abs(L-L[-1]*q)) for q in((i+.03)/n,(i+.93)/n)];q=K_[np.linspace(a,b_,5).astype(int)];w=.0098-.0006*i;dolgu(q,[w*.82,w,w*1.02,w,w*.80],.0052,KR,us=3.6);motif(q[1:4],[.0020,.0036-.0002*i,.0016],.0046)
dolgu([(.0935,.0685),(.083,.0680),(.071,.0625),(.0625,.0520),(.0600,.0400)],[.0070,.0088,.0060,.0026,.0004],.0056,KR,us=3)
# kıskaçlar
for s in(-1,1):
    dolgu([(-.052,s*.0150),(-.064,s*.0235),(-.070,s*.0350)],[.0040,.0058,.0050],.0044,KR);motif([(-.058,s*.0195),(-.0655,s*.0265),(-.0685,s*.0310)],[.0010,.0024,.0012],.0040)
    dolgu([(-.0705,s*.0385),(-.070,s*.0510),(-.0785,s*.0625)],[.0044,.0064,.0052],.0046,KR);motif([(-.0705,s*.0430),(-.0710,s*.0510),(-.0755,s*.0575)],[.0010,.0028,.0012],.0042)
    dolgu([(-.0815,s*.0650),(-.092,s*.0730),(-.105,s*.0735),(-.116,s*.0650)],[.0060,.0125,.0120,.0052],.0068,KR,us=2.6);motif([(-.089,s*.0705),(-.098,s*.0735),(-.107,s*.0705)],[.0020,.0058,.0020],.0062)
    dolgu([(-.1135,s*.0725),(-.1300,s*.0670),(-.1420,s*.0520),(-.1440,s*.0360)],[.0052,.0060,.0040,.0006],.0050,KR,us=2.6,ucl=(1,1));dolgu([(-.1120,s*.0585),(-.1215,s*.0540),(-.1290,s*.0440),(-.1340,s*.0330)],[.0042,.0046,.0030,.0005],.0044,KR,us=2.6)
# bacaklar
BA=((-.036,((-.034,.042),(-.044,.070),(-.049,.100))),(-.024,((-.010,.046),(-.014,.078),(-.020,.106))),(-.004,((.020,.046),(.022,.076),(.016,.104))),(.012,((.048,.040),(.058,.068),(.056,.098))))
for s in(-1,1):
    for x0,D in BA:
        q=[(x0,.0235)]+list(D);w=[.0044,.0038,.0030]
        for i in range(3):
            a,b_=np.array(q[i]),np.array(q[i+1]);d=(b_-a)/np.linalg.norm(b_-a);a=a+d*.0016;b_=b_-d*.0010;m_=(a+b_)/2+np.array([-d[1],d[0]])*.0016;P=[(p[0],s*p[1]) for p in(a,m_,b_)]
            if s>0 and x0==.012 and i==2:pass
            dolgu(P,[w[i]*.7,w[i],w[i]*.55 if i<2 else .0004],.0034-.0004*i,KR if i!=1 else SI,us=2.6)
# iğneler
ce=simple('igcel',(.75,.75,.77),.2,1)
def topl(x,y,col,z=Z,dx=.0035,dy=.0025,h=.020):
    strand([(x,y,z),(x+dx*.5,y+dy*.5,z+h*.5),(x+dx,y+dy,z+h)],.00030,ce);bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=.0023,location=(x+dx,y+dy,z+h));o=bpy.context.object;o.data.materials.append(simple('tb%.3f%.3f'%(x,y),col,.15,0,Coat_Weight=1));o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
BE,KZ,SY=(.80,.78,.74),(.48,.02,.03),(.012,.012,.013)
for x,y,c in((.022,.0,KZ),(-.036,.0,KZ),(-.098,.0735,BE),(-.098,-.0735,BE),(.1325,.030,BE),(.079,.067,KZ),(-0.044,0.07,SY),(-0.044,-0.07,SY),(-0.014,0.078,SY),(-0.014,-0.078,SY),(0.022,0.076,SY),(0.022,-0.076,SY),(0.058,0.068,SY),(0.058,-0.068,SY)):topl(x,y,c,dx=R.uniform(.002,.005),dy=R.uniform(.001,.004),z=Z+(.004 if c!=SY else 0))
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],BX,BY,.0004,RO)
bas=set(sc.objects);baski('k40et',Image.open('tex/k40e.png'),0,0,.070,0,z=.0072,dalga=.0004)
for x in(-.027,.027):topl(x,.0095,BE,z=.0072,dx=.002,dy=.002,h=.012)
bpy.context.view_layer.update();yerles([o for o in sc.objects if o not in bas],BX+.125,BY-.100,.0004,-3)
# --- masadaki malzeme
makara(.192,.232,(.46,.018,.030));makara(.222,.176,(.80,.76,.68));makara(.196,.120,(.020,.019,.022))
cimbiz(.213,.012,83,.0004,.105) if 0 else None
for x,y,r_,c in((.196,.052,20,KZ),(.206,.030,-35,BE),(.222,.058,75,SY)):igne(x,y,r_,c)
area((-.95,.70,.55),(0,0,0),.40,.6,24,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.6,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k40f',(.0,-.23,1.12),(.0,-.004,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
