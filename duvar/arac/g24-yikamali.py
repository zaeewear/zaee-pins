from ortak import *
random.seed(224)
duvar('worn_plaster_wall',2.0,(.2,.1),.5,1.0,1.,kab=.5)
V='vintage-star-oversize-yikamali-tisort';C=(150,96,190)
L=[(V,10),(V,8),('vintage-washed-tasli-oversize-t-shirt',0),(V,11),(V,9),('washed-grey-boxy-denim-ceket',2)]
for k,(s,i) in enumerate(L):
    c,r=k%2,k//2;kart(k,s,i,(-.066,.284)[c]+R(-.003,.003),(1-r)*.366+R(-.003,.003),.336,R(-1.3,1.3),1.05,(0,.0,1,1),(230,228,220),bias=.04)
im=Image.new('RGB',(4300,800),(86,52,118));d=ImageDraw.Draw(im);W=(240,234,222);d.text((150,415),'YIKAMALI',font=F('Anton_400Regular.ttf',620),fill=W,anchor='lm');l=logob(800);im.paste(W,(3330,220),l);d.text((3330,530),'altı parça',font=F('SpaceMono_700Bold.ttf',84),fill=W,anchor='lm')
im=im.rotate(90,expand=True)
baski('bas',im,-.366,0,.196,-.6,(.003,.006,.006,.006),.0012,.5)
area((1.7,.9,.95),(-.05,0,0),.7,1.3,42,(1,.95,.88),False);isik('photo_studio_loft_hall',.5,1.0)
cek((-.05,-.05,2.05),(0,.0,0),35.5,roll=-.4,exp=float(os.environ.get('EX','0')),f=5.6)
