from ortak import *
random.seed(198)
duvar('painted_brick',2.2,(.2,.2),.8,1.0,1.,kab=.5)
V='her-mevsim-giyilebilen-vnm-nakisli-ayarlanabilir-paca-baggy-esofman-alti';A=-.014;B=.020
L=[('desenli-oversize-triko-hirka',3,-.306,.372+A),('2m-motive-tasli-oversize-zip-hoodie',9,-.306,A-.008),(V,0,-.306,-.388+A),('pixel-fade-oversize-triko',8,0,.372+B),('drape-baggy-kumas-pantolon',7,0,-.388+B),('leopar-desenli-premium-oversize-fermuarli-ceket',0,.306,.372+A),('nmt-cltive-nakisli-oversize-zip-hoodie',4,.306,A-.008),('star-nakisli-premium-oversize-cropped-zipper',4,.306,-.388+A)]
for k,(s,i,x,y) in enumerate(L):kart(k,s,i,x+R(-.004,.004),y,.284,R(-1.6,1.6),1.26,(0,.02,1,.98),(240,238,230))
im=Image.new('RGB',(1700,2142),(58,60,64));d=ImageDraw.Draw(im);W=(240,238,232);d.text((850,860),'GRİ',font=F('Anton_400Regular.ttf',1000),fill=W,anchor='mm');l=logob(760);im.paste(W,(150,1700),l);d.text((150,1950),'sekiz parça',font=F('SpaceMono_400Regular.ttf',92),fill=W,anchor='lm')
baski('bas',im,0,B-.008,.284,1.2,(.003,.003,.010,.010),.0012,.5);bantla(9,0,B-.008,.284,1.26,1.2,(240,238,230))
area((1.8,.8,1.0),(-.05,0,0),.8,1.2,40,(1,.95,.88),False);isik('artist_workshop',.7,2.0)
cek((-.05,-.05,2.05),(.0,-.004,0),35.5,roll=-.5,exp=float(os.environ.get('EX','0')),f=5.6)
