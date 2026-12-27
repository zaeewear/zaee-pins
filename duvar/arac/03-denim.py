from atolye import *
random.seed(11)
AK='akrep-nakisli-premium-oversize-baggy-jean-pantolon';BF='ballon-fit-jean';GR='gridlock-super-baggy-jean';CO_='code-orange-fold-baggy-jean';DP='destroyed-pink-layer-denim-shorts';DS='ds-ekstra-baggy-jean';BB='batik-baski-baggy-jean';BL='bloom-denim-baggy-fit-pantolon'
Wt=(240,240,236)
photo('f0',BF,0,900,1200,cap=None,ink=(24,34,92),capy=200,size=92)
photo('f1',GR,0,820,1160,border=34,cap=None)
photo('f2',AK,3,800,1100,cap=None,ink=(24,34,92),capy=1020,size=92)
photo('f3',CO_,4,700,700)
photo('p0',DP,0,620,760,(0.02,.12,.98,.86),36,'Destroyed Pink',bot=110,size=72)
photo('p1','kadin-flare-baggy-jean',8,620,760,(0.05,.12,.95,.98),36,'Flare',bot=110,size=72)
photo('p2',CO_,5,620,760,(0.02,.05,.98,.98),36,'Orange Fold',bot=110,size=72)
photo('p3',BB,4,620,760,None,36,'Batik',bot=110,size=72)
photo('g3',GR,8,760,560)
# kontak şerit: DS Ekstra Baggy renkleri
st=Image.new('RGB',(420,1720),(16,16,17));d=ImageDraw.Draw(st)
for i,k in enumerate((0,6,7,8)):
    photo('tmp',DS,k,360,390);st.paste(Image.open('tex/tmp.png'),(30,30+i*418))
    d.text((30,424+i*418),f'{i+1}A',font=F('Jost.ttf',22,500),fill=(215,150,60))
st.save('tex/strip.png')
# kraft kalıp kâğıdı: elle çizilmiş pantolon kalıbı + büyük yazı
r=np.random.default_rng(3);w,h=2300,2700;n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),1.2)*7+cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),40)*160+cv2.resize(r.normal(0,4,(h,w//30)).astype('f4'),(w,h))
kr=Image.fromarray((np.array([172,142,106])+n[...,None]).clip(0,255).astype(np.uint8)).convert('RGBA');d=ImageDraw.Draw(kr);INK=(34,28,26)
def hand(P,wd=6,col=INK):
    for q in range(len(P)-1):
        (a,b),(c,e)=P[q],P[q+1];L=max(2,int(math.hypot(c-a,e-b)/9));last=None
        for s in range(L+1):
            t=s/L;x=a+(c-a)*t+2.2*math.sin(t*9+a);y=b+(e-b)*t+2*math.sin(t*7+b)
            if last:d.line((*last,x,y),fill=col,width=wd)
            last=(x,y)
hand([(1500,1560),(1960,1500),(2030,1880),(2140,2060),(2080,2640),(1500,2640),(1470,2100),(1500,1560)],7)
hand([(1780,1700),(1780,2500)],4);hand([(1755,1745),(1780,1700),(1805,1745)],4);hand([(1755,2455),(1780,2500),(1805,2455)],4)
for t in range(24):hand([(1530+t*24,2590),(1542+t*24,2590)],4)
big=Image.new('L',(w,h),0);ImageDraw.Draw(big).text((120,-20),'denim',font=F('CaveatBrush.ttf',430),fill=235);kr.paste(INK,(0,0),big)
logo_=LOGO.resize((420,int(420*LOGO.height/LOGO.width)));kr.paste((150,26,24),(1230,270),logo_.point(lambda v:int((255-v)*.88)))
al=np.full((h,w),255,np.uint8);e=cv2.GaussianBlur(np.cumsum(r.normal(0,3,w)).astype('f4')[None],(0,0),2)[0];e=(e-e.min())*.35+4
for x in range(w):al[h-int(e[x]):,x]=0
kr.putalpha(Image.fromarray(al));kr.save('tex/kraft.png')
# defter yaprağı
nb=Image.new('RGBA',(760,1040),(240,236,222,255));d2=ImageDraw.Draw(nb)
for y in range(150,1040,56):d2.line((0,y,760,y),fill=(150,170,196),width=2)
d2.line((110,0,110,1040),fill=(206,110,110),width=2)
for i,t in enumerate(['baggy','ballon','flare','jorts','kot ceket']):d2.text((140,152+i*112),t,font=F('Caveat.ttf',98,600),fill=(28,40,104))
d2.line((130,215,330,222),fill=(28,40,104),width=5);d2.line((130,327,350,320),fill=(28,40,104),width=5)
for y in range(40,1040,62):d2.ellipse((22,y,50,y+28),fill=(0,0,0,0))
nb.save('tex/note.png')
for i,(c,f) in enumerate([((36,50,86),.5),((92,120,158),1.2),((30,31,36),.4),((132,140,148),.9),((58,84,126),1)]):denimtex(f'd{i}',c,i,fade=f)
tapetex('l0','BALLON FIT',560,120);tapetex('l1','GRIDLOCK',470,120);tapetex('l2','AKREP',360,120);tapetex('k0','',240,120);tapetex('k1','',300,120);tapetex('k2','',210,120)
# etiket
tg=Image.new('RGB',(420,720),(20,20,21));tg.paste((232,230,224),(60,330),LOGO.resize((300,int(300*LOGO.height/LOGO.width))).point(lambda v:255-v));tg.save('tex/tag.png')
# ---- zemin
FL=floorcon();box(-2.5,2.5,-2.5,2.5,-.05,0,FL,0)
sheet3('kraft',.02,.10,.98,1.15,-4,.0006,(.012,.03,.0,.02),.0022,.8,True,[('x',.5,.007),('y',.5,.005)],7,.15,nx=110,ny=120,base=True)
sheet3('f0',-.31,.20,.225,.30,5,.006,(.012,0,.006,.02),.0014,.28,coat=.35)
sheet3('f1',-.02,.235,.205,.29,-3,.007,(.0,.018,.012,0),.0014,.3,coat=.3)
sheet3('f2',-.375,-.165,.20,.275,-7,.006,(0,.014,.02,.004),.0014,.28,coat=.35)
sheet3('p2',.215,.33,.108,.132,8,.0062,(.004,.006,0,.008),.0006,.3,coat=.4,thick=.0006)
sheet3('p0',.335,.235,.108,.132,-9,.0068,(0,.006,.007,0),.0006,.3,coat=.4,thick=.0006)
sheet3('p1',-.115,-.085,.108,.132,11,.0062,(.006,0,.004,.005),.0006,.3,coat=.4,thick=.0006)
sheet3('p3',-.165,-.225,.108,.132,-5,.0082,(.004,.005,0,.007),.0006,.3,coat=.4,thick=.0006)
sheet3('strip',.105,-.05,.064,.262,3,.006,(.02,.004,0,.024),.0012,.22,coat=.5)
sheet3('g3',.30,.055,.17,.125,4,.006,(0,.012,.01,0),.001,.3,coat=.35)
sheet3('note',.40,.52,.135,.185,-13,.004,(.004,.02,.014,.006),.0016,.75,True,sp=.2)
sheet3('f3',-.02,-.36,.15,.15,-12,.005,(.01,.004,0,.012),.001,.3,coat=.35)
for n_,x,y,wd,rt,k in(('k0',-.41,.655,.05,38,0),('k1',.47,.645,.06,-40,0),('k2',.085,.392,.045,12,0),('k1',-.30,.352,.055,-8,0),('k0',-.35,-.022,.05,-15,0)):tape(n_,x,y,wd,.022,rt,z=.0065)
tape('l0',-.262,.062,.105,.0225,3,z=.024);tape('l1',.04,.092,.088,.0225,-5,z=.017);tape('l2',-.335,-.285,.068,.0225,-9,z=.022)
def dcloth(n,x,y,w,h,rot,z,seed):
    m,nt,b=pmat(n,.92,True,.12);b.inputs['Sheen Weight'].default_value=.12;t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(S+n+'.png');bumps(nt,b,[(t.outputs[0],.35,.0006)]);o=seed*7.3
    e=grid(n,x,y,w,h,math.radians(rot),lambda u,t,px,py:z+BASE[-1](x+px,y+py)+.0035*(1+noise.noise(Vector((px*16+o,py*16,0))))+.0016*(1+noise.noise(Vector((px*45+o,py*45,2))))+.010*max(0,1-math.hypot(u-(seed%2),t)/.35)**2,m,60,60);q=e.modifiers.new('s','SOLIDIFY');q.thickness=.0011;q.offset=1
for a in((0,'d0',.30,-.245,.17,.19,-8,.004),(1,'d1',.375,-.33,.15,.17,14,.019),(2,'d3',.215,-.375,.13,.15,-20,.009),(3,'d2',-.29,-.40,.15,.16,9,.004),(4,'d4',-.205,-.455,.12,.13,-13,.010)):dcloth(*a[1:],a[0]+1)
# ---- eşyalar
cop=simple('bakir',(.72,.36,.20),.28,1);nik=simple('nikel',(.62,.61,.58),.22,1)
def button(x,y,z=.001,m=cop):
    z=z-.005+BASE[-1](x,y);cyl(x,y,z,.0085,.0025,m);torus(x,y,z+.0026,.0072,.0011,m);cyl(x,y,z+.002,.0042,.0014,m)
for x,y,m in((.10,-.225,cop),(.128,-.243,cop),(.112,-.262,nik),(.145,-.215,cop),(.07,-.247,cop),(-.445,.40,cop)):button(x,y,.006,m)
for _ in range(9):
    xx,yy=.165+R(-.03,.03),-.275+R(-.02,.02);cyl(xx,yy,BASE[-1](xx,yy)+.0008,.0045,.002,cop,24);
# metal cetvel
ru=Image.new('RGB',(3000,260),(178,178,175));d3=ImageDraw.Draw(ru)
for i in range(301):
    L=95 if i%10==0 else 70 if i%5==0 else 44;d3.line((i*10,0,i*10,L),fill=(30,30,30),width=2)
    if i%10==0 and i:d3.text((i*10,104),str(i//10),font=F('Jost.ttf',46,500),fill=(30,30,30),anchor='mt')
ru.save('tex/ruler.png');m,nt,b=pmat('ruler',.3);b.inputs['Metallic'].default_value=.9
grid('ruler',.505,-.03,.42,.030,math.radians(83),lambda u,t,px,py:.0022,m,2,2).modifiers.new('s','SOLIDIFY').thickness=.0012
# mezura
mz=Image.new('RGB',(6000,160),(226,178,38));d4=ImageDraw.Draw(mz)
for i in range(600):
    L=62 if i%10==0 else 44 if i%5==0 else 28;d4.line((i*10,0,i*10,L),fill=(24,22,20),width=2);d4.line((i*10,160,i*10,160-L),fill=(24,22,20),width=2)
    if i%10==0 and i:d4.text((i*10,80),str(i//10),font=F('Jost.ttf',50,600),fill=(170,24,20) if i%100==0 else (24,22,20),anchor='mm')
mz.save('tex/mezura.png');mm,_,_=pmat('mezura',.45)
v=[];uv=[];N_=260
for i in range(N_+1):
    t=i/N_;a=t*9.2-1.2;rr=.030+.075*(1-t)**.8;x=-.515+.02*t+rr*math.cos(a)*1.0;y=.03-.12*(1-t)**3+rr*math.sin(a);dx,dy=-math.sin(a),math.cos(a);zz=BASE[-1](x,y)+.006+.012*t+.004*math.sin(t*14)
    for s in(-1,1):v.append((x+dy*.0085*s*-1,y-dx*.0085*s*-1,zz+s*.0035*math.sin(t*11)));uv.append((t*.9,(s+1)/2))
obj('mz',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(N_)],mm,uv).modifiers.new('s','SOLIDIFY').thickness=.0005
# bobin + turuncu dikiş ipi
ipm,nt,b=mat('ip');b.inputs['Base Color'].default_value=(.62,.27,.05,1);b.inputs['Roughness'].default_value=.45;wv=nt.nodes.new('ShaderNodeTexWave');wv.bands_direction='Z';wv.inputs['Scale'].default_value=260;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],wv.inputs['Vector']);bumps(nt,b,[(wv.outputs[0],.9,.0006)])
pl=simple('plastik',(.80,.78,.72),.4);q=.5
for m_,r_,h_,of in((ipm,.021,.050,0),(pl,.0225,.003,-.027),(pl,.0225,.003,.027),(pl,.008,.066,0)):
    o=cyl(0,0,0,r_,h_,m_,64);o.rotation_euler=(math.pi/2,0,q);o.location=(.075-math.sin(q)*of*-1*-1,-.155+math.cos(q)*of*1,.0265+BASE[-1](.075,-.155))
strand([(X_,Y_,Z_-.003+BASE[-1](X_,Y_)) for X_,Y_,Z_ in [(.09,-.17,.012),(.13,-.185,.007),(.16,-.15,.0075),(.20,-.17,.007),(.19,-.215,.008),(.145,-.20,.0085),(.17,-.31,.012),(.05,-.30,.0075),(.02,-.24,.007)]],.00045,ipm)
# askı etiketi
sheet3('tag',-.405,.52,.052,.09,24,.006,(0,.004,0,.006),.0006,.5,thick=.0008);tr=simple('sicim',(.62,.55,.42),.9)
strand([(X_,Y_,Z_-.003+BASE[-1](X_,Y_)) for X_,Y_,Z_ in [(-.418,.555,.009),(-.44,.59,.007),(-.40,.615,.009),(-.37,.585,.008),(-.417,.556,.010)]],.0007,tr)
# terzi tebeşiri
#o=box(.31,.345,-.10,-.065,.007,.0125,simple('tebesir',(.82,.83,.86),.95),.002);o.rotation_euler=(0,0,0)
# ---- ışık
D=(.72,-.34,-.80);sun(D,6.2,ang=.8);gobo(D,-.62,.66,-.62,.72,2,2,.05)
world('workshop.exr',1.15,1.2)
shoot((.05,-.55,1.36),(.01,.085,0),46.5,roll=4,exp=.3,fstop=1.7)
