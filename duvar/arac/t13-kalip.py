from masa import *
random.seed(77)
duvar('wood_table_001',1.4,(.2,.4),.62,.9,.4,kab=.05)
# beyaz süprem kumaş, hafif kırışık, masadan taşıyor
m,nt,b=mat('suprem');b.inputs['Base Color'].default_value=(.76,.735,.69,1);b.inputs['Roughness'].default_value=.92;b.inputs['Specular IOR Level'].default_value=.12;b.inputs['Sheen Weight'].default_value=.2;bumps(nt,b,[(noisen(nt,1500,2),.30,.0003),(noisen(nt,180,3),.12,.0004)])
def zf(X,Y):
    q=.0040*max(0,noise.noise(Vector((X*4+Y*2,Y*5,3))))+.0040*max(0,noise.noise(Vector((X*9-Y*4,Y*3,8)))-.10)+.0012*noise.noise(Vector((X*22,Y*22,1)))
    # yumuşak kat izleri
    for a,c,g,h in((.55,.030,.011,.0050),(-.9,-.215,.009,.0042),(.12,.262,.012,.0046),(1.9,.330,.010,.0040),(-.35,-.300,.010,.0050)):
        d=(Y-a*X-c+.010*noise.noise(Vector((X*7,Y*3,a))))/math.hypot(1,a);q+=h*math.exp(-(d/g)**2)*(.55+.45*noise.noise(Vector((X*6,Y*6,c*30))))
    return .0016+max(0,q)
n1,n2=300,340;v=[]
for i in range(n1+1):
    for j in range(n2+1):
        X=-.235+.62*i/n1;Y=.330-.80*j/n2;ed=X+.235
        x=X+.006*noise.noise(Vector((Y*6,1,2)))*max(0,1-ed/.1);y=Y+.005*noise.noise(Vector((X*6,5,2)))*max(0,1-(.330-Y)/.1);v.append((x,y,zf(X,Y)))
e0=obj('sup',v,[(i*(n2+1)+j,i*(n2+1)+j+1,(i+1)*(n2+1)+j+1,(i+1)*(n2+1)+j) for i in range(n1) for j in range(n2)],m,smooth=True);q=e0.modifiers.new('s','SOLIDIFY');q.thickness=.0012;q.offset=-1
def kalip(n,x,y,rot,k=1.0,aynala=False):
    im=Image.open(f'tex/k13{n}.png');w,h=im.width/6000*k,im.height/6000*k;p=.028*k;ra=math.radians(rot)
    c=grid('c'+n,x,y,w+p,h+p,ra,lambda u,t,px,py:zf(x+px*math.cos(ra)-py*math.sin(ra),y+px*math.sin(ra)+py*math.cos(ra))+.0005,pmat(f'k13{n}c',.95,True,.05)[0],160,160);c.visible_shadow=False
    sheet3(f'k13{n}',x,y,w,h,rot,.0085,(.001,.004,0,.003),.0007,.8,True,sp=.15,thick=.0004,nx=70,ny=90)
kalip('on',.158,.150,-3);kalip('arka',-.062,.185,4) if 0 else None
kalip('kol',.165,-.105,8);kalip('yaka',.150,-.215,-5)
PW=.268;PH=PW*3000/2600;e=kagit('k13',-.105,-.112,PW,PH,3.0,.0092,(0,.008,.004,.010),.0009)
# taşlar: kırmızı ve yeşil
for (cx,cy,c,n) in((-.075,.190,3,300),(.005,.205,5,170)):
    kase(cx,cy,.0060,r=.030,h=.011)
    for i in range(n*3):
        a=R(0,6.283);q=.025*math.sqrt(random.random());stone(cx+q*math.cos(a),cy+q*math.sin(a),.0060+.0032+R(0,.0055)*(1-(q/.029)**2),R(.0012,.0017),c,.6,any=True)
tasdok(-.035,.140,12,.012,.0078,k=(3,3,5))
tebesir(.045,.020,35,(.20,.34,.66),.0075);makas(.135,-.292,6,z=.0100)
for x,y,r_ in((.120,.235,60),(.215,.090,-30),(.120,.060,20)):igne(x,y,r_,(.65,.02,.03),.0086)
mezura([(-.262,.330),(-.250,.20),(-.268,.06),(-.256,-.08),(-.270,-.22),(-.258,-.38)],z=.0040) if 0 else None
area((-.95,.70,.60),(0,0,0),.30,.45,24,(1,.95,.88),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,4,(1,.97,.93),False);isik('photo_studio_loft_hall',.40,1.0)
cek2(e,'k13f',(.0,-.24,1.12),(.0,-.012,0),34.5,roll=0,exp=float(os.environ.get('EX','0')),f=10)
