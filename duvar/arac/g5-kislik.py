from gercek import *
random.seed(55)
duvar('oak_veneer_01',1.3,(.1,.3),.7,1.1,.6,kab=.05)
AE='alpine-eagle-nakisli-premium-baggy-ayarlanabilir-esofman-alti';AR='anatolia-rug-oversize-ayarlanabilir-paca-esofman-alti';DN='desert-nomad-nakisli-baggy-esofman-alti';DR='dragon-nakisli-premium-oversize-baggy-esofman-alti';FA='falling-angel-nakisli-premium-esofman';AL='alone-sovalye-baggy-esofman-alti'
L=[('a4',FA,3,-.300,-.420,.245,-4,(.13,0,.74,1)),('a5',AL,0,.300,-.420,.255,3,(0,.03,1,1)),('a2',AR,3,.305,.050,.255,2.5,(.10,0,.86,1)),('a3',DR,3,.005,-.455,.250,1.5,(.09,0,.88,1)),('a1',DN,0,-.330,.020,.245,-2.5,(0,.03,1,1)),('a0',AE,3,-.015,-.020,.345,-.8,(.13,0,.85,1))]
for k,(n,s,i,x,y,w,r,b) in enumerate(L):
    W=2200 if w>.3 else 1700;baski(n,foto(s,i,W,int(W*4/3),b),x,y,w,r,tuple(R(.001,.011) for _ in range(4)),.0008+k*.0042,.30)
im=Image.new('RGB',(3300,860),(26,44,38));d=ImageDraw.Draw(im);W=(238,230,208);d.text((140,440),'Kışlık',font=F('InstrumentSerif_400Regular_Italic.ttf',760),fill=W,anchor='lm');l=logob(560);im.paste(W,(2600,150),l);f=F('InstrumentSerif_400Regular.ttf',100)
for j,t in enumerate(('nakışlı eşofman','altı desen')):d.text((3160,570+j*118),t,font=f,fill=W,anchor='rm')
baski('bas',im,.010,.405,.700,1.2,(.003,.010,.006,.010),.003,.6)
area((-1.5,1.2,.9),(.05,-.05,0),.6,1.0,44,(1,.93,.83),True)
isik('brown_photostudio_02',.36,.9)
cek((.05,-.12,2.02),(.0,-.055,0),36.5,roll=.7,exp=float(os.environ.get('EX','0')),f=4.5)
