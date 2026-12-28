from atolye import *
random.seed(152)
for o in [o for o in sc.objects if o.name.split('.')[0]=='box']:bpy.data.objects.remove(o)
RD=(196,34,28);YL=(247,205,58)
L=[('l0','puffer-premium-oversize-mont',2,'PUFFER PREMIUM','ZE-15-0701',(.03,.02,.97,.98),(247,246,242),(18,18,20),0),
('l1','kapusonlu-oversize-premium-puffer-mont',2,'KAPÜŞONLU PUFFER','ZE-15-0702',(.03,.02,.97,.98),YL,(18,18,20),1),
('l2','desenl-ozel-seri-yuksek-kalite-pelus-mont',0,'DESENLİ PELUŞ','ZE-15-0703',(.02,.02,.98,.98),(247,246,242),RD,0),
('l3','rainguard-oversize-ceket',3,'RAINGUARD','ZE-15-0704',(.03,.02,.97,.98),(247,246,242),(18,18,20),2),
('l4','oversize-premium-pelus-ceket',2,'PELUŞ CEKET','ZE-15-0705',(.03,.02,.97,.98),(247,246,242),RD,1),
('l5','oversize-bol-kesim-sisme-mont',5,'ŞİŞME MONT','ZE-15-0706',(.03,.02,.97,.98),YL,(18,18,20),2),
('l6','kendinde-desenli-oversize-premium-mont',4,'KENDİNDE DESENLİ','ZE-15-0707',(.02,.02,.98,.98),(247,246,242),(18,18,20),0)]
for k,(n,s,i,t,c,b_,bg,ac,kd) in enumerate(L):cargo(n,s,i,t,c,900,1200,b_,bg,ac,kd,k+1)
# koli baskıları
im=Image.new('L',(2300,1050),0);d=ImageDraw.Draw(im);f=F('SairaStencilOne.ttf',620);bb=d.textbbox((0,0),'MONT',font=f);l=Image.new('L',(bb[2]-bb[0],bb[3]-bb[1]),0);ImageDraw.Draw(l).text((-bb[0],-bb[1]),'MONT',font=f,fill=255);im.paste(l.resize((2180,640),Image.LANCZOS),(60,60));g=F('SpaceMono_700Bold.ttf',84);d.text((60,800),'KIŞLIK / 15 KOLİ',font=g,fill=255,anchor='lm');d.text((60,915),'BRÜT: SICACIK',font=g,fill=255,anchor='lm');lg=LOGO.resize((560,int(560*LOGO.height/LOGO.width)),Image.LANCZOS);im.paste(255,(1660,790),lg.point(lambda v:255-v));inkprint('pt',im,2)
im=Image.new('L',(900,420),0);d=ImageDraw.Draw(im)
for x in(150,330):d.polygon([(x,40),(x-75,150),(x-28,150),(x-28,330),(x+28,330),(x+28,150),(x+75,150)],fill=255)
d.rectangle((60,350,420,372),fill=255);d.rounded_rectangle((520,30,840,380),24,outline=255,width=16);d.pieslice((575,80,785,290),180,360,fill=255);d.rectangle((673,185,687,320),fill=255);d.arc((640,290,687,350),0,180,fill=255,width=14);inkprint('ik',im,3)
fu=cut('fight-or-unite-premium-oversize-sisme-mont',2);fu=fu.resize((1000,int(1000*fu.height/fu.width)),Image.LANCZOS);q=np.array(fu);a=q[...,3].astype('f4')/255;c=q[...,:3].astype('f4')*np.array([.93,.86,.76]);r=np.random.default_rng(4);n=cv2.GaussianBlur(r.normal(0,1,a.shape).astype('f4'),(0,0),1.4);n/=n.std();Image.fromarray(np.dstack([c.clip(0,255).astype(np.uint8),np.uint8(255*a*np.clip(.94-.10*(n>1.6),0,1))])).save('tex/fu.png');AF=fu.height/fu.width
im=Image.new('L',(1000,120),0);ImageDraw.Draw(im).text((500,60),'FIGHT OR UNITE',font=F('Anton_400Regular.ttf',104),fill=255,anchor='mm');inkprint('fn',im,5)
def stk(fn,t1,t2,col,fg=(250,249,245)):
    im=Image.new('RGB',(1000,560),col);d=ImageDraw.Draw(im);s=300;f=F('Anton_400Regular.ttf',s)
    while f.getlength(t1)>900:s-=4;f=F('Anton_400Regular.ttf',s)
    d.text((500,225),t1,font=f,fill=fg,anchor='mm');d.rectangle((40,415,960,520),fill=fg);d.text((500,467),t2,font=F('SpaceMono_700Bold.ttf',52),fill=col,anchor='mm');al=Image.new('L',im.size,0);ImageDraw.Draw(al).rounded_rectangle((0,0,999,559),34,fill=255);im.putalpha(al);im.save(f'tex/{fn}.png')
stk('k0','SICAK TUTAR','DİKKAT / HANDLE WITH LOVE',RD);stk('k1','AĞIR: PELUŞ','İKİ KİŞİ TAŞIYIN',(24,60,140))
im=Image.new('L',(1100,200),0);ImageDraw.Draw(im).text((550,100),'önce bunu aç!',font=F('CaveatBrush.ttf',170),fill=255,anchor='mm');inkprint('kl',im,6,.95)
# koliler
A=koli(-.72,.145,.285,.72,.030,1);B=koli(.152,.72,.215,.72,.0,2);C=koli(-.72,-.165,-.150,.278,.012,3,'y');D_=koli(-.158,.225,-.135,.278,.045,4);E=koli(.232,.72,-.235,.208,.022,5);G=koli(-.72,-.215,-.72,-.157,.050,6);I=koli(-.208,.235,-.72,-.142,.0,7,'x');J_=koli(.242,.72,-.72,-.242,.040,8)
box(-3,3,-3,3,-.5,-.42,dk,0)
MB=lambda n:None
def pr(n,x,y,w,ar,rot,H):on(n,x,y,w,w*ar,rot,H,.0004,.78,.15,wr=0)
pr('pt',-.195,.470,.600,1050/2300,0,A);pr('ik',.040,-.660,.150,420/900,0,I)
pr('fu',.032,.090,.300,AF,0,D_);pr('fn',.032,-.085,.260,.12,0,D_)
ptape('pb0',-.4425,.064,.43,90,C,.0012);ptape('pb1',.013,-.4315,.445,0,I,.0012);ptape('pb2',-.455,.6,.30,90,A,.0014)if False else None
ptape('pb3',.565,.600,.26,90,B);ptape('pb4',-.46,-.215,.130,90,G);ptape('pb5',.49,-.290,.115,90,J_)
def lb(n,x,y,w,rot,H,c=(0,0,0,0),dz=.0022):on(n,x,y,w,w*1200/900,rot,H,dz,.30,.5,c)
lb('l0',.345,.405,.245,-3,B,(0,.022,0,0));lb('l1',-.355,.065,.250,3,C,(0,0,.018,0),.0060);lb('l2',.405,-.020,.245,2,E,(.02,0,0,0))
lb('l3',-.385,-.430,.270,-2,G,(0,0,0,.022));lb('l4',.010,-.375,.235,4,I,(0,.02,0,0),.0030);lb('l5',.400,-.480,.245,-4,J_,(0,0,.02,0))
on('k0',-.205,.345,.140,.0784,-7,A,.0016,.25,.5,(0,.012,0,0));on('k1',-.110,-.605,.150,.084,6,I,.0016,.25,.5);pr('kl',.150,-.175,.140,.18,-3,I)
# sicim
SI,nt,b=mat('sicim');nt.links.new(mixc(nt,ramp(nt,noisen(nt,220,3),.35,.65,0,1),(.52,.36,.19),(.30,.19,.09)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;bumps(nt,b,[(noisen(nt,700,3),.8,.0008)])
def tw(P,H,dz=.0045):
    for s in(0,1):strand([(x+.0014*math.cos(i*.9+s*math.pi),y+.0014*math.sin(i*.9+s*math.pi),H(x,y)+dz) for i,(x,y) in enumerate(P)],.0016,SI)
tw([(.2335+.0,0)],E) if False else None
tw([(.555,y) for y in np.linspace(.208,-.235,160)],E);tw([(x,-.195+.002*math.sin(x*30)) for x in np.linspace(.232,.70,170)],E,.0075)
kx,ky=.555,-.195
for s in(-1,1):tw([(kx+s*(.052*math.sin(t)),ky+.030*math.sin(2*t)*(1)+.004) for t in np.linspace(0,math.pi,60)],E,.0095);tw([(kx+s*.038*t+.004*math.sin(t*7),ky-.050*t) for t in np.linspace(0,1,24)],E,.0095)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.0062,location=(kx,ky,E(kx,ky)+.010));bpy.context.object.data.materials.append(SI)
# depo ışığı: soldan yüksek pencere
D=(.66,-.52,-.54);sun(D,3.6,(1,.90,.76),.8);gobo(D,-.62,.95,-.52,.78,2,3,.05,1.9)
area((-1.1,1.0,1.4),(0,0,0),.9,.9,14,(.90,.95,1),False)
world('warehouse.exr',.85,.8)
shoot((-.13,-.09,1.47),(.008,-.004,0),50.5,roll=-1.4,exp=.45,fstop=2.8,focus=1.45)
