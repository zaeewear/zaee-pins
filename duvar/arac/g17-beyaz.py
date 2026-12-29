from ortak import *
random.seed(187)
duvar('aerial_asphalt_01',2.4,(.2,.3),.5,.62,1.,kab=.4)
X=.212;C=(28,28,30)
L=[('motive-2m-oversize-sweatshirt',5,-X,.396),('star-oversize-premium-zipp-hoodie',11,X,.388),('oversize-premium-pelus-ceket',2,X,-.004),('hrs-sanatsal-sarmasik-premium-tisort',2,-X,-.394),('2m-motive-tasli-oversize-t-shirt',5,X,-.398)]
for k,(s,i,x,y) in enumerate(L):kart(k,s,i,x,y,.398,R(-1.1,1.1),.965,(0,0,1,1),C,True,.06)
im=Image.new('RGB',(2310,2229),(245,243,236));d=ImageDraw.Draw(im);W=(20,20,22);d.text((1155,860),'beyaz',font=F('InstrumentSerif_400Regular_Italic.ttf',960),fill=W,anchor='mm');l=logob(820);im.paste(W,(745,1560),l);d.text((1155,1880),'beyaz ve krem, beş parça',font=F('SpaceMono_400Regular.ttf',88),fill=W,anchor='mm')
baski('bas',im,-X,.002,.398,-.9,(.003,.003,.010,.010),.0012,.5);bantla(9,-X,.002,.398,.965,-.9,C,True)
D=(-.62,-.46,-.62);sun(D,5,(1,.92,.80),.53);isik('courtyard',.65,1.6)
cek((.05,-.05,2.05),(.0,.0,0),35.5,roll=.5,exp=float(os.environ.get('EX','-.15')),f=5.6)
