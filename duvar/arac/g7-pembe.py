from gercek import *
random.seed(77)
duvar('beige_wall_001',2.2,(.3,.1),.8,1.05,1.,kab=.5)
B=(0,.05,1,.95);P='2m-motive-tasli-oversize-zip-hoodie'
L=[(P,12,-.300,.350,.275,-2.2,4/3,B),('zaee-kapuson-nakisli-oversize-hoodie',11,.005,.372,.270,1.2,4/3,(.03,0,.97,.97)),('yildiz-desenli-oversize-triko-kazak',5,.302,.345,.272,2.4,4/3,B),('star-premium-beanie',7,-.325,.005,.225,2.5,1,(.0,.17,1,.86)),('union-jack-desenli-premium-beanie',0,.328,.010,.225,-3,1,(.0,.17,1,.86)),('ayarlanabilir-paca-baggy-esofman-alti-2',10,-.290,-.340,.272,1.5,4/3,(0,0,1,.89)),('motive-2m-oversize-sweatshirt',9,.010,-.352,.278,-1.6,4/3,(0,0,1,1)),('cherry-kiss-tasli-oversize-tisort',3,.308,-.335,.268,1.8,4/3,B)]
for k,(s,i,x,y,w,r,o,b) in enumerate(L):
    baski(f'a{k}',foto(s,i,1700,int(1700*o),b,60),x,y,w,r,(R(0,.004),R(0,.004),R(.004,.014),R(.004,.014)),.0012,.42);a=math.radians(r);h=w*o/2-.002
    maske(f't{k}',x-h*math.sin(a)+R(-.02,.02),y+h*math.cos(a),R(.058,.078),r+R(-7,7),w=.024,seed=k+9,col=((240,236,226),(232,132,164))[k%2])
im=Image.new('RGB',(2200,1500),(226,84,130));d=ImageDraw.Draw(im);W=(255,248,240);d.text((1100,560),'pembe',font=F('CaveatBrush.ttf',800),fill=W,anchor='mm');l=logob(760);im.paste(W,(720,1130),l)
baski('bas',im,.002,.010,.385,-1.4,(.003,.003,.012,.010),.0014,.5)
maske('b0',-.165,.128,.065,42,seed=71,col=(240,236,226));maske('b1',.172,.120,.065,-44,seed=72,col=(240,236,226))
D=(-.62,-.45,-.64);sun(D,3.0,(1,.92,.82),.53)
isik('lythwood_room',.5,1.4)
cek((.06,-.05,2.05),(.0,.0,0),35.5,roll=.6,exp=float(os.environ.get('EX','0')),f=5.6)
