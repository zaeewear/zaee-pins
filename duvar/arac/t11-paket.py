from masa import *
from mathutils import Matrix
random.seed(151)
duvar('oak_veneer_01',1.4,(.15,.3),.55,.9,.5,kab=.08)
BX,BY=-.028,-.105;IW,IH,D=.292,.350,.062;T=.0032
K=kraft(2,(.40,.245,.135))
box(BX-IW/2-T,BX+IW/2+T,BY-IH/2-T,BY+IH/2+T,0,.003,K,.001)
for x0,x1 in((BX-IW/2-T*2.2,BX-IW/2),(BX+IW/2,BX+IW/2+T*2.2)):box(x0,x1,BY-IH/2-T,BY+IH/2+T,0,D,K,.0014)
for y0,y1 in((BY-IH/2-T*2.2,BY-IH/2),(BY+IH/2,BY+IH/2+T)):box(BX-IW/2-T*2,BX+IW/2+T*2,y0,y1,0,D,K,.0014)
# arkaya açılmış kapak, içinde ZAEE baskısı
an=math.radians(-9);yh=BY+IH/2+T;M=Matrix.Translation((BX,yh,D-.001))@Matrix.Rotation(an,4,'X')
o=box(-IW/2-T,IW/2+T,.001,IH*.98,-.003,0,K,.0012);o.matrix_world=M
for s in(-1,1):o=box(min(s*(IW/2+T),s*(IW/2+T-.0032)),max(s*(IW/2+T),s*(IW/2+T-.0032)),.012,IH*.96,-.001,.034,K,.0012);o.matrix_world=M
ml,nl,bl=pmat('k11l',.75,True,.2);lw=.165;lh=lw*Image.open('tex/k11l.png').height/1500;o=obj('baski',[(-lw/2,.105,.0004),(lw/2,.105,.0004),(lw/2,.105+lh,.0004),(-lw/2,.105+lh,.0004)],[(0,1,2,3)],ml,[(0,0),(1,0),(1,1),(0,1)],smooth=False);o.matrix_world=M
# katlanmış hoodie: yumuşak, kenarları yuvarlak
GW=.246;GH=GW*Image.open('tex/k11.png').height/2600;m,nt,b=pmat('k11',.92,False,.1);b.inputs['Sheen Weight'].default_value=.3;bumps(nt,b,[(noisen(nt,1400,2),.25,.0003)])
def gz(u,t,px,py):
    e=min(u*GW,(1-u)*GW,t*GH,(1-t)*GH);r=.022;q=max(0,1-e/r);z=.052-.034*(1-math.sqrt(max(0,1-q*q)))
    return z+.0035*math.sin(math.pi*u)*math.sin(math.pi*t)+.0022*noise.noise(Vector((px*14,py*14,2)))+.0012*noise.noise(Vector((px*34,py*30,7)))
e=grid('k11',BX,BY-.004,GW,GH,math.radians(-1.2),gz,m,260,300);e.data.polygons.foreach_set('use_smooth',[True]*len(e.data.polygons))
# altındaki katlar
for j in range(2):
    m2,n2,b2=pmat('k11',.95,False,.1);g2=lambda u,t,px,py,j=j:.034-.012*j-.030*(1-math.sqrt(max(0,1-max(0,1-min(u*GW,(1-u)*GW,t*GH,(1-t)*GH)/.016)**2)))
    grid('kat',BX+(.002,-.002)[j],BY-.004+(.0015,-.002)[j],GW+.005+.002*j,GH+.005+.002*j,math.radians((.4,-.5)[j]),g2,m2,80,80)
# pelür kâğıt: kutunun iki yanından taşan buruşuk yapraklar
pl,np_,bp=mat('pelur');bp.inputs['Base Color'].default_value=(.80,.79,.76,1);bp.inputs['Roughness'].default_value=.75;bp.inputs['Subsurface Weight'].default_value=.12;bp.inputs['Subsurface Radius'].default_value=(.01,.01,.01);bp.inputs['Specular IOR Level'].default_value=.25
def kiris(x,y,s):
    # keskin kırışık: hücre sınırlarında kırılan yüzeyler
    wx=x+.006*noise.noise(Vector((x*30,y*30,s)));wy=y+.006*noise.noise(Vector((x*30,y*30,s+9)))
    q=0
    for f,a in((22,1.),(48,.42),(105,.16)):q+=a*noise.voronoi(Vector((wx*f+s*3.1,wy*f*.75+s,s*1.7)))[0][0]
    return q-.6
def pelur(yan,s):
    n1,n2=230,460;v=[];L_=.118
    for i in range(n1+1):
        a=i/n1*L_
        for j in range(n2+1):
            yy=j/n2;y=BY-IH/2+.004+(IH-.008)*yy;kr=kiris(a,y,s)
            aa=a*(1+.13*noise.noise(Vector((y*13,s,1)))+.05*noise.noise(Vector((y*45,s,4))))
            gir=.010*noise.noise(Vector((y*16,s,8)))
            if aa<.034:t=aa/.034;x=IW/2-.026+gir*(1-t)+.026*t;z=.0565+.0095*t**1.6
            elif aa<.060:t=(aa-.034)/.026;x=IW/2+.020*t;z=.066+.004*math.sin(math.pi*t)-.006*t*t
            else:t=(aa-.060)/.058;x=IW/2+.020+.030*t;z=.060-.055*t**.85
            z=max(z+.0085*kr*min(1,.25+aa/.03),.0012 if aa>.09 else 0)
            v.append((BX+yan*(x+.007*kr*min(1,aa/.05)),y,z))
    f=[(i*(n2+1)+j,(i+1)*(n2+1)+j,(i+1)*(n2+1)+j+1,i*(n2+1)+j+1)[::yan] for i in range(n1) for j in range(n2)]
    o=obj('pelur',v,f,pl);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));return o
pelur(1,2);pelur(-1,5)
# askı etiketi, ipi hoodie'nin üstünde
ra=-14;o=grid('k11e',BX+.066,BY-.092,.042,.070,math.radians(ra),lambda u,t,px,py:.0625+.0015*u,pmat('k11e',.42,True,.4)[0],4,4);o.modifiers.new('s','SOLIDIFY').thickness=-.0007
ip=simple('ipek',(.80,.77,.68),.5,0,Sheen_Weight=.3);c_,s_=math.cos(math.radians(ra)),math.sin(math.radians(ra));P=lambda x,y,z:Vector((BX+.066+x*c_-y*s_,BY-.092+x*s_+y*c_,z));dl=.0285
strand([P(0,dl,.0640),P(.004,dl+.012,.0650),P(.014,dl+.040,.0640),P(.004,dl+.062,.0635),P(-.010,dl+.045,.0645),P(-.004,dl+.014,.0655),P(0,dl,.0632)],.00050,ip)
# çıkartmalar, koli bandı, makas
for x,y,r_ in((.232,-.300,12),(.205,-.348,-24),(.252,-.362,40)):kagit('k11s',x,y,.044,.044,r_,.0010+(.0004 if r_<0 else 0),(0,.002,0,.001),.0002) if 0 else grid('k11s',x,y,.044,.044,math.radians(r_),lambda u,t,px,py,z=.0008+.0004*(r_+30)/70:z+.0014*max(0,u+t-1.45),pmat('k11s',.30,True,.5)[0],20,20)
bn,n3,b3=mat('bant');n3.links.new(mixc(n3,ramp(n3,noisen(n3,900,2,.02,40),.4,.6,0,1),(.50,.31,.16),(.60,.38,.20)),b3.inputs['Base Color']);b3.inputs['Roughness'].default_value=.4;b3.inputs['Coat Weight'].default_value=.3
lathe([(.030,0),(.030,.048),(.0315,.0485),(.052,.0485),(.0535,.0475),(.0535,.001),(.052,0)],.245,.060,.0002,bn,120);lathe([(.0272,.0005),(.0272,.0475),(.0302,.0478)],.245,.060,.0002,simple('mukavva',(.42,.30,.20),.9),90)
makas(.222,-.120,-104,z=.0006,L=.115)
area((-.95,.70,.75),(0,0,0),.45,.65,30,(1,.95,.88),True);area((.3,.3,1.5),(0,0,0),1.0,1.0,6,(1,.97,.93),False);isik('photo_studio_loft_hall',.42,1.0)
cek2(e,'k11f',(.020,-.30,1.20),(.020,-.045,.02),34.0,roll=0,exp=float(os.environ.get('EX','0')),f=10)
