from atolye import *
# --- dokular
N='nakisli-'
portrait('p0','Samuray Nakışlı','Oversize Double Zip Hoodie',['sırt nakışı','çift fermuar'],('g:samuray-nakisli',0),'sırt büyük!')
portrait('p1','Desert Soul','Premium Double Zip Hoodie',['sırt nakışı','çift fermuar'],('g:desert-soul',0))
portrait('p2','NMT CLTIVE Nakışlı','Oversize Zip Hoodie',['iki kol nakışlı'],('g:nmt-cltive-nakisli',0),'kol boyunca')
portrait('p3','ZS Nakışlı','Premium Oversize Zip Hoodie',['kapüşondan sırta yazı'],('g:zs-nakisli',0))
portrait('p4','Alpine Eagle Nakışlı','Premium Baggy Eşofman Altı',['bacak nakışı'],('alpine-eagle-nakisli-premium-baggy-ayarlanabilir-esofman-alti',0),'kartal + dağ')
portrait('p5','ZAEE Kapüşon Nakış','Oversize Hoodie',['kapüşon nakışı'],('g:zaee-kapuson-nakis',0),'mavi tamam')
portrait('p6','Dragon Nakışlı','Premium Oversize Baggy',['bacak nakışı'],('dragon-nakisli-premium-oversize-baggy-esofman-alti',0))
portrait('p7','ZAEE Nakışlı','Cropped Zip Hoodie',['göğüs nakışı'],('g:zaee-nakisli-cropped',0))
def sq(fn,slug,i,cx,cy,w):
    a=get(slug,i);q=np.array(a);m=np.uint8(q.min(2)>225)*255;n,lb,st,_=cv2.connectedComponentsWithStats(m)
    for z in range(1,n):
        if st[z,3]>q.shape[0]*.45:q[cv2.dilate(np.uint8(lb==z),np.ones((9,9)))>0]=(16,16,17)
    a=Image.fromarray(q);W_,H_=a.size;r=w*W_/2;a.crop((int(cx*W_-r),int(cy*H_-r),int(cx*W_+r),int(cy*H_+r))).resize((1000,1000),Image.LANCZOS).save(f'tex/{fn}.png')
sq('h0','alpine-eagle-nakisli-premium-baggy-ayarlanabilir-esofman-alti',3,.5,.40,.86)
sq('h1','dragon-nakisli-premium-oversize-baggy-esofman-alti',3,.52,.40,.80)
a=get('desert-nomad-nakisli-baggy-esofman-alti',3);a.crop((int(a.width*.50),int(a.height*.05),int(a.width*.93),int(a.height*.05+a.width*.43*1.331))).save('tex/ph.png')
P4='444-nakisli-ayarlanabilir-paca-baggy-esofman-alti'
im=Image.new('RGB',(2100,900),(250,249,246));d=ImageDraw.Draw(im);logo(im,140,68,200);d.text((400,54),'444 Nakışlı Baggy Eşofman Altı',font=F('Jost.ttf',52,600),fill=K);d.text((1960,62),'FW 26',font=F('Jost.ttf',38,500),fill=K,anchor='ra');d.line((60,140,2040,140),fill=K,width=3)
for i,k in enumerate((0,4,5,6,7)):fit(im,pick(P4,k),(90+i*395,180,90+i*395+350,850))
im.save('tex/range.png')
TC=(226,224,216)
tapetex('t0','NAKIŞ KASNAĞI',900,col=TC);tapetex('t1','İPLİKLER',620,col=TC);tapetex('t2','RENKLER',600,col=TC)
for i in range(5):tapetex(f'k{i}','',230+i,120,col=TC)
im=Image.new('RGB',(900,1200),(196,164,120));d=ImageDraw.Draw(im);logo(im,130,70,190);d.text((770,56),'İplik',font=F('Caveat.ttf',80,600),fill=(30,28,30),anchor='ra');im.save('tex/icard.png')
for i,c in enumerate([(27,27,29),(92,20,34),(150,178,214),(150,150,152)]):clothtex(f'c{i}',c,i)
# --- duvar: ham beton
CO=concrete();g=.003
for a_,b_ in((-1.3,.19),(.19+g,1.3)):
    for c_,d_ in((-1.2,-.27),(-.27+g,1.2)):box(a_,b_,c_,d_,-.03,random.uniform(-.0015,0),CO,.0025)
box(-1.3,1.3,-1.2,1.2,-.06,-.05,dk,0)
rim=simple('rim',(.17,.168,.16),.9)
for x,y in((-.445,.625),(.475,.625),(.475,-.545),(-.445,-.545)):cyl(x,y,-.0002,.0125,.0008,rim);cyl(x,y,.0004,.0095,.0006,dk)
ti=[0]
def pin(x,y,z,k):
    ti[0]+=1;tape(f'k{ti[0]%5}',x+(.007 if k%2 else -.007),y+(.007 if k<2 else -.007),.036,.017,(45 if k in(0,3) else -45)*-1+R(-12,12)+ (90 if 0 else 0),z=z+.0016)
Xs=[-.348,-.116,.116,.348]
for i in range(8):
    paper(f'p{i}',Xs[i%4]+R(-.004,.004),(.182,-.136)[i//4]+R(-.005,.005),.21,.297,R(-1.1,1.1),[1,1,int(i not in(1,6)),int(i not in(3,4))],z=.0008+.0005*(i%2),pin=pin)
paper('range',-.215,-.413,.455,.195,.5,(1,1,1,0),pin=pin)
# --- kasnaklar
def wood(c1=(.62,.42,.22),c2=(.42,.26,.12)):
    m,nt,b=mat('ahsap');nt.links.new(mixc(nt,ramp(nt,noisen(nt,60,5,1,8),.35,.65,0,1),c1,c2),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45;return m
WD=wood();BR=simple('pirinc',(.78,.58,.28),.25,1)
def hoop(tex,x,y,r,rot=0):
    disc(tex,x,y,r,.010,rot);torus(x,y,.009,r+.0015,.0045,WD,1.7);torus(x,y,.0085,r+.0085,.0042,WD,1.7)
    for s in(-1,1):box(x+s*.006-.0035,x+s*.006+.0035,y+r+.010,y+r+.023,.003,.014,BR,.001)
    o=cyl(x,y+r+.0175,0,.0022,.036,BR);o.rotation_euler=(0,math.pi/2,0);o.location=(x,y+r+.0175,.0085)
    o=cyl(x,y+r+.0175,0,.0052,.006,BR);o.rotation_euler=(0,math.pi/2,0);o.location=(x+.019,y+r+.0175,.0085)
hoop('h0',-.325,.470,.112,.05);hoop('h1',.352,.468,.094,-.06)
tape('t0',-.225,.612,.17,.028,-2,z=.004)
# --- iplik kartelası
paper('icard',-.092,.478,.150,.200,-1.2,(1,1,1,1),z=.001,pin=pin)
cols=[(.55,.02,.04),(.85,.25,.04),(.80,.55,.12),(.75,.66,.45),(.10,.28,.10),(.03,.12,.10),(.05,.18,.45),(.35,.55,.75),(.02,.02,.025),(.85,.84,.80),(.35,.35,.36),(.28,.13,.06)]
for i,c in enumerate(cols):
    m,nt,b=mat('ip');b.inputs['Base Color'].default_value=(*[v**1.5*.8 for v in c],1);b.inputs['Roughness'].default_value=.38;b.inputs['Sheen Weight'].default_value=.05;b.inputs['Anisotropic'].default_value=.6
    w=nt.nodes.new('ShaderNodeTexWave');w.bands_direction='Y';w.inputs['Scale'].default_value=420;w.inputs['Distortion'].default_value=1.2;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],w.inputs['Vector']);bumps(nt,b,[(w.outputs[0],.8,.0005)])
    x=-.140+(i%4)*.032;y=.516-(i//4)*.050
    n1,n2=24,40;v=[];f=[]
    for j in range(n2+1):
        t=j/n2-.5;rr=1+.05*noise.noise(Vector((t*9,i,0)))
        for k in range(n1+1):a=math.pi*k/n1;v.append((-math.cos(a)*.0105*rr,t*.036,math.sin(a)*.0055*rr))
    for j in range(n2):
        for k in range(n1):q=j*(n1+1)+k;f.append((q,q+1,q+n1+2,q+n1+1))
    o=obj('ip',v,f,m);o.location=(x,y,.0035);o.rotation_euler=(0,0,R(-.05,.05))
    # sarkan iplik ucu
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=.00035;sp=cu.splines.new('BEZIER');sp.bezier_points.add(3)
    for q,(dx,dy) in enumerate([(.006,-.016),(.011,-.022),(.007+R(-.004,.004),-.029),(.013+R(-.006,.004),-.034)]):p=sp.bezier_points[q];p.co=(x+dx,y+dy,.0055);p.handle_left_type=p.handle_right_type='AUTO'
    cu.materials.append(m);sc.collection.objects.link(bpy.data.objects.new('c',cu))
tape('t1',-.092,.588,.125,.027,2,z=.005)
paper('ph',.105,.476,.142,.189,1.4,(1,1,1,1),z=.001,pin=pin)
for n_,x,y,r,z in(('c0',.080,-.405,4,.002),('c1',.155,-.412,-5,.003),('c2',.232,-.404,6,.002),('c3',.310,-.412,-3,.003)):
    cloth(n_,x,y,.076,.098,r,z,.012);tape(f'k{ti[0]%5}',x,y+.047,.036,.018,R(-8,8),z=z+.006);ti[0]+=1
tape('t2',.425,-.405,.112,.028,-4,z=.003)
# --- ışık: soldan alçak pencere + tavan
area((-2.4,.9,1.3),(0,.05,0),.9,1.5,95,(1,.95,.88));area((1.6,1.7,2.4),(.1,0,0),1.4,.4,22,(.86,.92,1));area((0,-.9,3),(0,0,0),1.5,.6,8,(1,.97,.93))
render(exp=.75,amb=.14,cam=(-.03,-.05,1.5),rot=(3.5,-1.9,-.5))
