from atolye import *
random.seed(23)
B=[('dis-desenli-premium-beanie',0),('cap-sapka',6),('bere',2),('bere',6),('star-premium-beanie',8),('cap-sapka',7),('dis-desenli-premium-beanie',2),('bere',7),('cap-sapka',8)]
A=[diecut(f'b{i}',*q) for i,q in enumerate(B)]
AC=diecut('ca','canta',3,800)
for i,(s,k,bx_) in enumerate([('angel-kolye',0,(.0,.25,1,1)),('falcon-kolye',0,(0,.2,1,1)),('silver-cuban-bileklik',0,(0,.1,1,.9)),('premium-tasli-cuban-kolye',2,(0,.2,1,1)),('rope-kolye',2,(0,.1,1,.9))]):photo(f'k{i}',s,k,640,800,bx_,0,fade=.03)
# cam üzeri yazı ve vinil logo
W_,H_=2600,3300;wr=Image.new('L',(W_,H_),0);d=ImageDraw.Draw(wr)
def yaz(t,x,y,s,rot=0,f='CaveatBrush.ttf'):
    l=Image.new('L',(1800,560),0);ImageDraw.Draw(l).text((900,280),t,font=F(f,s),fill=255,anchor='mm');l=l.rotate(rot,Image.BICUBIC);px,py=int((x+.65)/1.3*W_)-900,int((.825-y)/1.65*H_)-280;wr.paste(Image.fromarray(np.maximum(np.array(l),np.array(wr.crop((px,py,px+1800,py+560))))),(px,py))
yaz('kış başladı',-.235,.402,195,4)
yaz('Diş',-.335,.088,105,3);yaz('Union Jack',.072,.072,100,2);yaz('Signature',-.29,-.225,105,4);yaz('Star',.055,-.245,105,-2)
yaz('bere  /  kolye  /  çanta',-.12,-.545,130,1.5)
for k in range(3):
    x=int((.235+.65)/1.3*W_);y=int((.825-.40)/1.65*H_)
q=np.array(wr).astype('f4');r=np.random.default_rng(5);n=cv2.GaussianBlur(r.normal(0,1,(H_,W_)).astype('f4'),(0,0),5)*12;st=cv2.GaussianBlur(r.normal(0,1,(H_,W_)).astype('f4'),(0,0),sigmaX=14,sigmaY=1.5)*7
q=q*np.clip(.80+.10*n+.12*st,.62,1);Image.fromarray(np.dstack([np.full((H_,W_,3),(244,245,242),np.uint8),q.clip(0,255).astype(np.uint8)])).save('tex/yazi.png')
l=LOGO.resize((1500,int(1500*LOGO.height/LOGO.width)),Image.LANCZOS);v=Image.new('RGBA',l.size,(246,246,244,255));v.putalpha(l.point(lambda z:255-z));v.save('tex/vinil.png');LA=l.height/l.width
# ---- vitrin
G=glassmat(.008);o=obj('cam',[(-.75,-.9,0),(1.2,-.9,0),(1.2,1.1,0),(-.75,1.1,0)],[(0,1,2,3)],G,smooth=False)
fr=simple('profil',(.018,.018,.02),.32,.6);box(-.80,-.745,-1,1.2,-.05,.03,fr,.003);box(-.8,1.2,-.72,-.655,-.05,.045,fr,.003);box(.60,.655,-1,1.2,-.05,.03,fr,.003)
box(-.8,1.2,-.9,-.72,-.4,.02,simple('denizlik',(.10,.10,.10),.6),.002)
def dek(n,x,y,w,h,z,rough=.6):
    m,nt,b=pmat(n,rough,True,.3);grid(n,x,y,w,h,0,lambda u,t,px,py:z,m,1,1)
dek('yazi',0,0,1.3,1.65,-.0008,.7);dek('vinil',.01,.535,.60,.60*LA,-.0008,.35)
def stk(i,x,y,w,rot,c=(0,0,0,0)):sheet3(f'b{i}',x,y,w,w*A[i],rot,-.0018,tuple(-v for v in c),-.0010,.42,True,thick=.0004,sp=.4)
stk(0,-.345,.225,.235,-6,(.0,.02,0,0));stk(2,.045,.215,.225,7,(0,0,.012,0));stk(1,.375,.27,.215,-4)
stk(3,-.30,-.09,.225,8,(0,.015,0,.02));stk(4,.06,-.10,.245,-5);stk(6,.375,-.02,.20,9,(.012,0,0,0))
stk(5,-.40,-.385,.205,-9,(0,0,0,.015));stk(7,-.13,-.385,.20,4);stk(8,.12,-.40,.20,-6,(0,.012,0,0))
sheet3('ca',.375,-.375,.215,.215*AC,5,-.0018,(0,0,0,0),-.001,.42,True,thick=.0004)
for i,(x,y,ro) in enumerate([(-.115,.125,5),(.255,.075,-7),(.22,-.215,6),(-.505,.055,-5),(-.515,-.20,7)]):
    sheet3(f'k{i}',x,y,.092,.115,ro,-.0026-.0003*i,(0,-.006,0,0),-.0008,.3,coat=.4,thick=.0003)
# şeffaf bant
sb=simple('sbant',(.92,.92,.88),.25,Alpha=.22)
for x,y,ro in((-.115,.182,8),(.262,.132,-10),(.226,-.158,3),(-.51,.112,-8),(-.505,-.143,12)):
    o=box(-.024,.024,-.008,.008,-.0016,-.0014,sb,0);o.location=(x,y,0);o.rotation_euler=(0,0,math.radians(ro))
# yağmur damlaları (camın dışı)
wt,nt,b=mat('su');b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.33;b.inputs['Roughness'].default_value=0
bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12);dm=bpy.context.object.data;dm.materials.append(wt);dm.polygons.foreach_set('use_smooth',[True]*len(dm.polygons));bpy.data.objects.remove(bpy.context.object)
def drop(x,y,r,s=1):
    o=bpy.data.objects.new('d',dm);o.location=(x,y,.0001);o.scale=(r*R(.85,1.1),r*s*R(.9,1.2),r*.42);o.rotation_euler=(0,0,R(-.2,.2));sc.collection.objects.link(o)
for _ in range(2300):drop(R(-.74,.6),R(-.65,.75),.0005+.0030*random.random()**4)
for _ in range(16):
    x=R(-.7,.58);y=R(-.2,.7);L=R(.06,.3);drop(x,y-L,.0030,1.7)
    k=0
    while k<L:x+=R(-.0009,.0009);drop(x,y-k,.0004+.0009*random.random()**2,1.3);k+=R(.005,.02)
# ---- içerisi: askı rayı, bulanık ürünler, ampuller
em,nt,b=mat('ampul');b.inputs['Emission Color'].default_value=(1,.66,.32,1);b.inputs['Emission Strength'].default_value=28
for x,y,z in((-.9,.75,-2.4),(-.35,.95,-2.9),(.25,.70,-2.3),(.8,1.0,-3.0),(1.3,.6,-2.6),(-1.5,.55,-3.2),(.05,1.25,-3.8)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.03,location=(x,y,z));bpy.context.object.data.materials.append(em)
ry=simple('ray',(.6,.6,.6),.3,1);o=cyl(0,0,0,.012,3,ry);o.rotation_euler=(0,math.pi/2,0);o.location=(0,.28,-2.2)
for i in range(26):
    c=random.choice([(.012,.012,.014),(.10,.012,.02),(.35,.34,.32),(.02,.03,.08),(.5,.18,.28),(.02,.02,.02)]);x=-1.3+i*.095+R(-.02,.02);box(x,x+.06,-.55+R(-.05,.05),.22,-2.42,-1.98,simple('g',c,.95),.02)
box(-4,4,-1,4,-4.5,-4.4,simple('icduvar',(.26,.15,.085),.9),0);box(-3,3,-1.02,-1,-4.5,-.3,simple('icz',(.12,.09,.07),.4),0)
box(-4,4,3.9,4,-4.5,-.1,simple('tavan',(.05,.045,.04),.9),0)
for sx in(-4,3.9):box(sx,sx+.1,-1,4,-4.5,-.1,simple('yan',(.2,.16,.13),.9),0)
area((0,2.3,-2.4),(0,-1,-2.2),2.5,1.2,70,(1,.64,.34),False)
area((-.9,1.75,.75),(.05,-.15,0),1.6,.35,150,(.86,.92,1),False);area((1.9,.4,2.4),(0,-.1,0),.35,1.6,16,(1,.80,.62),False)
col=bpy.data.collections.new('urun')
for o in sc.collection.objects:
    if o.name.split('.')[0] in ['yazi','vinil','ca']+[f'b{i}' for i in range(9)]+[f'k{i}' for i in range(5)]:col.objects.link(o)
area((-.5,1.0,2.4),(.12,-.12,0),1.1,.8,92,(1,.965,.91),False);bpy.data.objects[[o.name for o in sc.collection.objects if o.type=='LIGHT'][-1]].light_linking.receiver_collection=col;bpy.data.objects[[o.name for o in sc.collection.objects if o.type=='LIGHT'][-1]].light_linking.blocker_collection=col
world('city.exr',.2,.6)
shoot((.36,-.10,1.42),(.0,-.005,0),51,roll=-1.6,exp=.35,fstop=.28,focus=1.44)
