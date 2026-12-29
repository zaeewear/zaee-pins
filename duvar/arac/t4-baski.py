from masa import *
random.seed(74)
duvar('wood_table_001',1.2,(.4,.2),.62,.95,.32,kab=.08)
# --- tişört: tezgâha geçirilmiş, eteği altta
TX,TY,TW,TH=-.065,.130,.50,.66
m,nt,b=pmat('k4',.9,False,.12);b.inputs['Sheen Weight'].default_value=.15
t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.getcwd()+'/tex/k4h.png');t.image.colorspace_settings.name='Non-Color';t.interpolation='Cubic';bumps(nt,b,[(t.outputs[0],.7,.0006)])
def tf(u,t,px,py):
    kx=min(u,1-u)*TW;ky=t*TH;d=min(kx,ky);z=.004+.0052*min(1,d/.012)**.5
    q=math.exp(-(kx/.055)**2);z+=q*.019*max(0,noise.noise(Vector((px*9,py*13,3)))+.15)*min(1,kx/.01)
    return z+.0007*noise.noise(Vector((px*7,py*7,1)))
e=grid('k4',TX,TY,TW,TH,math.radians(1.2),tf,m,260,300);e.data.polygons.foreach_set('use_smooth',[True]*len(e.data.polygons));q=e.modifiers.new('s','SOLIDIFY');q.thickness=.0012;q.offset=-1
# --- elek kasnağı
al_=simple('alum',(.62,.63,.64),.34,.9);ES,EX_,EY,ER=.0,.262,.115,-7
bas=set(sc.objects);w,h=.36,.52;k=.030;zt=.021
for x0,x1,y0,y1 in((-w/2,w/2,h/2-k,h/2),(-w/2,w/2,-h/2,-h/2+k),(-w/2,-w/2+k,-h/2+k,h/2-k),(w/2-k,w/2,-h/2+k,h/2-k)):box(x0,x1,y0,y1,0,.026,al_,.0018)
fr=[o for o in sc.objects if o not in bas]
me=pmat('k4e',.42,False,.5)[0];g_=grid('k4e',0,0,w-2*k+.004,h-2*k+.004,0,lambda u,t,px,py:.0035+.0006*noise.noise(Vector((px*6,py*6,2))),me,20,30);fr.append(g_)
yerles(fr,EX_,EY,zt,ER)
# --- boya kavanozları
def kavanoz(x,y,col,r=.040,h=.050,seed=1):
    p=simple('kav',(.82,.82,.80),.35,0,Coat_Weight=.3);lathe([(0,0),(r*.94,0),(r,.003),(r,h-.004),(r*1.05,h-.003),(r*1.05,h),(r*.95,h),(r*.95,.004),(0,.004)],x,y,0,p,120)
    mt,nt,b=mat('boya%d'%seed);b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=.22;b.inputs['Coat Weight'].default_value=.5;b.inputs['Coat Roughness'].default_value=.08
    n=90;R_=r*.95;V=[];F__=[];zf=lambda X,Y:h*.80+.0030*math.sin(4.2*math.hypot(X-.008,Y+.004)/R_*2+math.atan2(Y+.004,X-.008)+3.2*noise.noise(Vector((X*26,Y*26,seed))))*(1-(math.hypot(X,Y)/R_)**4)+.0034*noise.noise(Vector((X*70,Y*70,seed)))
    for i in range(n+1):
        for j in range(n+1):
            X,Y=(2*i/n-1),(2*j/n-1);X,Y=X*math.sqrt(1-Y*Y/2)*R_,Y*math.sqrt(1-X*X/2)*R_;V.append((x+X,y+Y,zf(X,Y)))
    obj('b',V,[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)],mt,smooth=True)
PE,KI,SI=(.76,.075,.22),(.54,.008,.040),(.011,.010,.011)
kavanoz(-.232,-.292,PE,seed=1);kavanoz(-.128,-.318,KI,seed=2);kavanoz(.232,-.232,SI,seed=3)
# --- rakle: ahşap sap + kauçuk + üstünde boya
wd,nt,b=mat('rakle');nt.links.new(mixc(nt,ramp(nt,noisen(nt,60,6,.6,2),.3,.72,0,1),(.46,.27,.13),(.64,.42,.23)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.5;b.inputs['Coat Weight'].default_value=.2
bas=set(sc.objects);L=.23;box(-L/2,L/2,-.004,.042,0,.024,wd,.006);box(-L/2+.002,L/2-.002,-.030,-.003,.0075,.0165,simple('kaucuk',(.60,.40,.13),.45),.0008)
im,nt,b=mat('rb');b.inputs['Base Color'].default_value=(*PE,1);b.inputs['Roughness'].default_value=.2;b.inputs['Coat Weight'].default_value=.6
def rz(u,t,px,py):
    ed=.55+.5*noise.noise(Vector((u*9,1,4)));f=1 if t<ed else 0;return .0168+.0016*max(0,1-t/max(.05,ed))**.5*(1 if t<ed else 0)-(0 if f else .004)+.0006*noise.noise(Vector((u*40,t*6,2)))
grid('rb',0,-.0175,L-.012,.0255,0,rz,im,200,40)
yerles([o for o in sc.objects if o not in bas],.055,-.300,.0,9)
# --- renk kartı ve bant
kagit('k4p',.262,-.330,.095,.1295,-8,.0008,(.004,0,0,.006)) if 0 else None
area((-.95,.70,.55),(0,0,0),.42,.6,20,(1,.95,.88),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.98,.95),False);isik('photo_studio_loft_hall',.40,1.0)
cek2(e,'k4f',(.0,-.23,1.12),(.0,-.010,0),35.6,roll=0,exp=float(os.environ.get('EX','0')),f=10)
