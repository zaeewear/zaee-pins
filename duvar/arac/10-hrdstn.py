from atolye import *
random.seed(106)
for o in [o for o in sc.objects if o.name.split('.')[0]=='box']:bpy.data.objects.remove(o)
QG='hrdstqg-baskili-oversize-tisort';N1='hrd-91-oversize-rahat-kesim-tisort';ST='hrdstudios-baskili-oversize-tisort';SR='hrs-sanatsal-sarmasik-premium-tisort';TS='hrs-tasli-oversize-premium-tisort';BX='hrd-boxy-kalip-tisort';D1='dark-thorn-baskili-oversize-tisort';D2='dark-thorn-oversize-tisort'
PK=(236,72,140);YL=(240,190,40);RD=(214,54,44);GN=(60,160,120)
riso('r0',QG,0,1000,1400,'HRDSTQG',(250,150,180),(246,112,164),box_=(.04,.02,.96,1),seed=1);riso('r1',D1,4,1000,1400,'DARK THORN',(255,215,90),(246,204,58),(.05,.04,.95,.98),2);riso('r2',N1,5,1000,1400,'HRD 91',(250,140,90),(240,100,58),(.05,.03,.95,1),3);riso('r3',BX,3,1000,1400,'HRD BOXY',(150,215,180),(120,200,160),(.10,.04,.90,.96),4)
def cr(s,i,b):a=get(s,i).convert('RGB');w,h=a.size;return a.crop((int(b[0]*w),int(b[1]*h),int(b[2]*w),int(b[3]*h)))
vinyl('v0',cr(QG,8,(.03,.02,.97,.98)),900,1160);vinyl('v1',cr(SR,5,(.03,.02,.97,.98)),900,1160);vinyl('v2',cr(ST,2,(.05,.10,.95,.96)),900,1000);vinyl('v3',cr(D2,4,(.03,.02,.97,.98)),900,1160);vinyl('v4',cr(TS,2,(.03,.02,.97,.98)),900,1160)
vinyl('c0',cr(N1,8,(.28,.26,.72,.60)),800,800,30,400,True)
k=Image.new('RGB',(1000,340),(16,16,18));lg=LOGO.resize((760,int(760*LOGO.height/LOGO.width)),Image.LANCZOS);k.paste((240,238,232),(120,(340-lg.height)//2),lg.point(lambda v:255-v));vinyl('z0',k,1000,340,0,40)
k=Image.new('RGB',(1000,340),PK);k.paste((16,16,18),(120,(340-lg.height)//2),lg.point(lambda v:255-v));vinyl('z1',k,1000,340,0,40)
painted('yazi','Hrdstn','PirataOne.ttf',860,2800,1100,5,.20)
for i,s in enumerate((21,22,23)):weather(Image.new('RGB',(900,1200),[(214,204,180),(196,190,180),(206,178,60)][i]),f'e{i}',s,1.9,.3)
shutter(-1.1,1.1,-.702,1.4);BASE.append(slatp)
decal('yazi',-.015,.43,1.02,.401,.0003,.62,0).name='yazi'
for o in list(sc.objects):
    if o.name=='yazi':bpy.data.objects.remove(o)
m,nt,b=pmat('yazi',.62,True,.3);grid('yazi',-.01,.425,1.04,.409,0,lambda u,t,px,py:slat(0,.425+py)+.0005,m,2,300)
def ps(n,x,y,w,h,rot,z=.0004,peel=0,ro=.7,glossy=False):
    m,nt,b=pmat(n,ro,True,.5 if glossy else .3);ra=math.radians(rot);o=R(0,99)
    if glossy:b.inputs['Coat Weight'].default_value=.5;b.inputs['Coat Roughness'].default_value=.08;bumps(nt,b,[(noisen(nt,30,2),.12,.002)])
    else:bumps(nt,b,[(ramp(nt,noisen(nt,11,5,2.2,.8,.6),.46,.60,0,1),.4,.005),(noisen(nt,60,4),.25,.0016)])
    def zf(u,t,px,py):
        X,Y=x+px*math.cos(ra)-py*math.sin(ra),y+px*math.sin(ra)+py*math.cos(ra);q=z+slatp(X,Y)+.0009*(1+noise.noise(Vector((px*14+o,py*14,0))))
        if peel:q+=abs(peel)*max(0,((u if peel>0 else 1-u)*.5+(1-t)-1.18)/.32)**1.6
        return q
    e=grid(n,x,y,w,h,ra,zf,m,60,170);q=e.modifiers.new('s','SOLIDIFY');q.thickness=.00025;q.offset=1
ps('e0',.02,.03,.30,.40,2);ps('e1',-.47,-.36,.30,.40,-3);ps('e2',.33,-.08,.30,.40,4)
ps('r0',-.355,.03,.270,.378,-2,.0016);ps('r1',.205,.045,.262,.367,2,.0016,.05);ps('r2',-.155,-.395,.262,.367,1.5,.0018);ps('r3',.395,-.375,.255,.357,-2.5,.0016,-.045)
def vs(n,x,y,w,rot,ar,z=.0032,peel=0):ps(n,x,y,w,w*ar,rot,z,peel,.22,True)
vs('v0',-.075,.075,.185,5,1160/900,.0032,-.03);vs('v1',-.420,-.355,.190,-5,1160/900);vs('v2',.130,-.335,.200,4,1000/900,.0036,.03);vs('v3',.435,.055,.170,-4,1160/900,.0040);vs('v4',.045,-.545,.135,-7,1160/900,.0045)
vs('c0',.505,.345,.135,-12,1,.0040);vs('z0',-.225,-.175,.165,7,.34,.0050);vs('z1',.395,.215,.150,-6,.34,.0050);vs('z0',-.47,-.545,.14,-9,.34,.005)
# alt kasa, kilit, zemin, yan ray ve duvar
bm=simple('altkasa',(.055,.05,.045),.55,.5);nt=bm.node_tree;b=nt.nodes['Principled BSDF'];nt.links.new(mixc(nt,ramp(nt,noisen(nt,9,10,1,1,.7),.45,.58,0,1),(.05,.06,.058),(.16,.055,.018)),b.inputs['Base Color'])
box(-1.1,1.1,-.765,-.700,-.02,.016,bm,.004)
WA=concrete((.30,.285,.26),(.16,.15,.14));box(.70,3,-3,3,-.1,.07,WA,.004);box(-3,-.70,-3,3,-.1,.07,WA,.004);box(.655,.70,-3,3,-.02,.045,bm,.003);box(-.70,-.655,-3,3,-.02,.045,bm,.003)
GR=floorcon((.17,.16,.15),(.09,.085,.08),.3);g=box(-3,3,-.1,0,-.2,4,GR,0);g.location=(0,-.768,0)
br=simple('pirinc',(.55,.38,.14),.32,1);box(-.045,.045,-.742,-.722,.014,.022,bm,.002)
box(-.028,.028,-.768+.004,-.722,.022,.044,br,.004)
strand([(.018*math.cos(a),-.724+.030*math.sin(a),.033) for a in np.linspace(0,math.pi,24)],.0042,simple('halka',(.62,.62,.62),.18,1))
# sokak lambası (tepeden sert), arkada gece
area((.55,1.75,1.05),(-.05,-.05,0),.16,.16,62,(1,.74,.46));area((-1.6,-.2,1.6),(0,0,0),.9,1.4,9,(.45,.62,1),False)
world('night.exr',.35,1)
shoot((-.30,-.20,1.50),(-.005,-.055,0),53,roll=-1.5,exp=.55,fstop=2.8,focus=1.53)
