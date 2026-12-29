from gercek import *
random.seed(143)
duvar('concrete_wall_008',2.0,(.3,.2),.5,1.0,1.,kab=.5)
L=[('deri-ceket',3,-.232,.262,.450,-.8,1.32),('vintage-oversize-parlak-deri-ceket',0,.242,.372,.350,1.2,1.10),('illusion-nakis-detayli-oversize-deri-ceket',3,.236,-.034,.350,-1.3,1.10),('biker-premium-deri-i-ceket',3,-.306,-.410,.284,1.3,1.10),('deri-ceket',6,-.001,-.418,.284,-1.0,1.10),('biker-premium-deri-i-ceket',2,.304,-.408,.284,1.6,1.10)]
for k,(s,i,x,y,w,r,o) in enumerate(L):
    W=int(5400*w);baski(f'a{k}',foto(s,i,W,int(W*o),(0,.01,1,.98),int(W*.035),.15),x,y,w,r,(R(0,.004),R(0,.004),R(.003,.012),R(.003,.012)),.0012,.42);a=math.radians(r);h=w*o/2-.002
    maske(f't{k}',x-h*math.sin(a)+R(-.03,.03),y+h*math.cos(a),R(.062,.084),r+R(-6,6),w=.025,seed=k+51,col=(28,28,30))
im=Image.new('RGB',(2500,820),(168,112,62));d=ImageDraw.Draw(im);W=(26,20,16);d.text((120,400),'Deri',font=F('InstrumentSerif_400Regular.ttf',820),fill=W,anchor='lm');l=logob(700);im.paste(W,(1660,170),l);f=F('SpaceMono_400Regular.ttf',76)
for j,t in enumerate(('kış 26/27','altı ceket')):d.text((1660,480+j*110),t,font=f,fill=W,anchor='lm')
baski('bas',im,-.232,-.135,.450,.7,(.004,.004,.008,.010),.0012,.5)
D=(.66,-.44,-.60);sun(D,3.2,(1,.92,.82),.53)
isik('de_balie',.6,1.2)
cek((-.05,-.05,2.05),(.0,.004,0),35.5,roll=-.5,exp=float(os.environ.get('EX','0')),f=5.6)
