from ortak import *
random.seed(222)
duvar('white_bricks',1.8,(.1,.3),.6,1.0,1.,kab=.45)
C=(64,120,92)
L=[('404-baskili-kareli-oversize-gomlek',3),('dokulu-cizgili-kisa-kollu-gomlek',0),('legends-baskili-oversize-gomlek',2),('crinkle-white-oversize-gomlek',8),('zaee-shadow-pattern-oversize-gomlek',8),('cizgili-oversize-gomlek',3)]
for k,(s,i) in enumerate(L):
    c,r=k%3,k//3;kart(k,s,i,(c-1)*.308+R(-.003,.003),(.122,-.296)[r]+R(-.005,.005),.290,R(-1.5,1.5),1.36,(0,.0,1,1),C,bias=.1)
im=Image.new('RGB',(3700,680),(30,74,56));d=ImageDraw.Draw(im);W=(244,238,220);d.text((130,350),'GÖMLEK',font=F('Anton_400Regular.ttf',500),fill=W,anchor='lm');l=logob(760);im.paste(W,(2800,140),l);f=F('SpaceMono_700Bold.ttf',80);d.text((2800,470),'altı model',font=f,fill=W,anchor='lm')
baski('bas',im,0,.434,.900,.5,(.004,.007,.006,.008),.0012,.5)
area((-1.7,.9,.95),(.05,0,0),.7,1.3,42,(1,.95,.88),False);isik('de_balie',.5,1.0)
cek((-.05,-.05,2.05),(0,.012,0),35.5,roll=-.4,exp=float(os.environ.get('EX','0')),f=5.6)
