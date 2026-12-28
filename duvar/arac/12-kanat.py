from atolye import *
random.seed(128)
for o in [o for o in sc.objects if o.name.split('.')[0]=='box']:bpy.data.objects.remove(o)
AP='angel-pullu-oversize-zip-hoodie';AO='-on-siparis-angel-pullu-oversize-hoodie';KB='kelebek-pullu-oversize-zip-hoodie';DK='on-siparis-dantel-kanatli-oversize-hoodie';TK='tasli-kanatli-oversize-premium-sweatshirt-1';DN='desert-nomad-oversize-hoodie';TG='tiger-nakisli-limited-edition-oversize-double-zip-hoodie';DS='desert-soul-premium-double-zip-hoodie';ZS='zs-sirt-baskili-premium-oversize-hoodie'
JB='Jost.ttf'
FL=[('k0',AO,0,'ANGEL PULLU','Pullu kanat, sırtta','SyncopateBold.ttf',200,(247,246,241),(20,20,22),(.02,.02,.98,.94),(2,6)),
('k1',KB,4,'Kelebek','Kelebek Pullu Zip Hoodie','InstrumentSerif_400Regular_Italic.ttf',230,(250,232,168),(30,24,20),(.04,.02,.96,.94),(0,4,5)),
('k2',TK,8,'TAŞLI KANAT','Taşlı Kanatlı Sweatshirt','BebasNeue_400Regular.ttf',260,(246,245,241),(168,20,24),(.02,.02,.98,.92),(7,)),
('k3',TG,2,'Tiger','Limited Edition Zip Hoodie','PirataOne.ttf',280,(240,240,238),(20,20,22),None,(1,3)),
('k4',DN,0,'DESERT NOMAD','Oversize Hoodie','SpaceMono_700Bold.ttf',150,(247,246,241),(24,40,140),None,(8,)),
('k5',DK,7,'dantel kanat','Dantel Kanatlı Hoodie','InstrumentSerif_400Regular.ttf',200,(248,208,214),(60,14,28),(.03,.04,.97,.96),(3,)),
('k6',ZS,0,'ZAEESTUDIO','ZS Sırt Baskılı Hoodie','SyncopateBold.ttf',150,(247,246,241),(20,20,22),None,(0,1,5))]
AR={f[0]:flyer(f[0],f[1],f[2],900,1200,f[3],f[4],f[5],f[6],f[7],f[8],f[9],f[10],seed=k) for k,f in enumerate(FL)}
# çelik paneller
ST=scratched()
for a,b_ in((-1.6,-.648),(-.644,-.182),(-.178,.300),(.304,.600),(.604,1.6)):box(a,b_,-1.5,1.5,-.03,0,ST,.0022)
box(-2,2,-1.6,1.6,-.06,-.02,dk,0)
im=Image.new('L',(2600,900),0);d=ImageDraw.Draw(im)
for t,y,s in(('ARKANA',225,430),('BAK',640,430)):
    f=F('Anton_400Regular.ttf',s);d.text((40,y),t,font=f,fill=255,anchor='lm')
f=F('SpaceMono_700Bold.ttf',52);d.text((810,560),'kanat, kelebek, kaplan:',font=f,fill=255,anchor='lm');d.text((810,630),'asıl olay sırtta.',font=f,fill=255,anchor='lm');l=LOGO.resize((330,int(330*LOGO.height/LOGO.width)),Image.LANCZOS);im.paste(255,(812,700),l.point(lambda v:255-v))
r=np.random.default_rng(2);n=cv2.GaussianBlur(r.normal(0,1,(900,2600)).astype('f4'),(0,0),7);n/=n.std();a=np.array(im).astype('f4')*(n<2.75);Image.fromarray(np.dstack([np.full((900,2600,3),(15,15,17),np.uint8),a.astype(np.uint8)])).save('tex/harf.png')
decal('harf',.045,.475,1.13,.391,.0006,.32,0)
# ilanlar
def il(n,x,y,w,rot,cor,sd,tp):
    h=w*AR[n];tabsheet(n,x,y,w,h,rot,.0010,cor,sd);ra=math.radians(rot)
    for (u,t,tw,ang) in tp:px,py=u*w,t*h;cleartape(x+px*math.cos(ra)-py*math.sin(ra),y+px*math.sin(ra)+py*math.cos(ra),tw,.021,rot+ang,.0030)
C4=[(-.46,.475,.062,45),(.46,.475,.062,-45)];T1=[(0,.49,.075,3)]
il('k0',-.375,.075,.245,-2,(0,0),1,C4);il('k1',-.108,.065,.235,3,(.018,.018),2,T1);il('k2',.155,.075,.235,-1.5,(0,.022),3,[(-.44,.48,.06,40),(.1,.49,.06,2)])
il('k3',-.415,-.275,.230,2.5,(.02,0),4,[(.2,.49,.07,-4)]);il('k5',-.170,-.275,.225,-3,(0,0),5,C4);il('k4',.085,-.275,.230,2,(.016,.016),6,T1);il('k6',.325,-.428,.178,-4,(0,0),7,[(0,.48,.055,2)])
# düğme paneli
PL=simple('panel',(.42,.43,.44),.30,1);box(.345,.560,-.300,.250,0,.006,PL,.002)
for sx in(.358,.547):
    for sy in(-.287,.237):cyl(sx,sy,.006,.0045,.0016,simple('vida',(.35,.35,.35),.25,1),20)
sg=simple('cam',(.004,.004,.005),.06);box(.372,.533,.150,.225,.0055,.0085,sg,.0015)
dm=Image.new('RGB',(560,260),(3,2,2));d=ImageDraw.Draw(dm);G={'1':['00100','01100','00100','00100','00100','00100','01110'],'2':['01110','10001','00001','00010','00100','01000','11111'],'^':['00100','01110','10101','00100','00100','00100','00100']}
for k,c in enumerate('^12'):
    for j,row in enumerate(G[c]):
        for i,v in enumerate(row):
            x,y=62+k*160+i*25,42+j*29;d.ellipse((x-9,y-9,x+9,y+9),fill=(255,44,16) if v=='1' else (26,6,4))
dm.save('tex/led.png');m,nt,b=pmat('led',.12);t=next(n for n in nt.nodes if n.type=='TEX_IMAGE');nt.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=3.2;grid('led',.4525,.1875,.140,.065,0,lambda *_:.0088,m,1,1)
BT=simple('dugme',(.55,.56,.57),.22,1);RG=simple('halkas',(.10,.10,.11),.3,.6);LT,nt,b=mat('yanan');b.inputs['Emission Color'].default_value=(1,.42,.08,1);b.inputs['Emission Strength'].default_value=9
for k,t in enumerate(['12','11','10','9','8','7','6','5','4','3','2','1','Z','<>']):
    x=.405+.095*(k%2);y=.112-.058*(k//2);lathe([(0,.0095),(.0165,.0095),(.0185,.0075),(.0185,.006)],x,y,0,BT);lathe([(.0190,.006),(.0190,.0083),(.0222,.0083),(.0230,.006)],x,y,0,LT if t=='12' else RG)
    l=Image.new('L',(160,160),0);ImageDraw.Draw(l).text((80,80),t,font=F('Jost.ttf',92,600),fill=255,anchor='mm');q=Image.new('RGBA',(160,160),(12,12,13,0));q.putalpha(l);q.save(f'tex/t{k}.png');decal(f't{k}',x,y,.024,.024,.0098,.4)
# tutamak
hr=simple('tutamak',(.62,.63,.64),.16,1);o=cyl(0,0,0,.019,3.0,hr,48);o.rotation_euler=(0,math.pi/2,0);o.location=(-1.5,-.600,.062)
o.location=(0,-.600,.062)
for x in(-.50,.47):o=lathe([(.026,0),(.026,.005),(.010,.008),(.010,.062)],x,-.600,0,hr,32)
# tavan ışıkları, karşı duvar
area((-.35,1.25,.75),(-.10,0,0),.16,.16,17,(1,.93,.84));area((.45,1.25,.80),(.15,-.1,0),.16,.16,15,(1,.93,.84));area((0,.7,2.2),(0,-.1,0),1.3,.5,14,(.92,.96,1))
world('lobby.exr',.30,2)
shoot((-.20,-.02,1.47),(.012,.012,0),52,roll=1.2,exp=-.05,fstop=2.6,focus=1.48)
