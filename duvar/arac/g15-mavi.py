from gercek import *
random.seed(165)
duvar('white_plaster_02',2.0,(.4,.3),.3,1.5,1.,kab=.5)
SG=[k for k in J if k.startswith('signature-oversize-triko')][0]
L=[('motive-2m-oversize-sweatshirt',13,.002,.030,.392,.6,1.36,(0,.01,1,1)),('2m-motive-tasli-oversize-zip-hoodie',10,-.336,.378,.252,-1.8,1.33,(0,.04,1,.96)),(SG,4,-.342,.008,.252,1.2,1.33,(0,.01,1,1)),('zaee-denim-baggy-kalip-jean-pantolon',7,-.332,-.364,.252,-1.1,1.33,(0,.01,1,1)),('eclipse-baskili-ekstra-oversize-premium-tisort',7,.342,.366,.252,1.5,1.33,(0,.01,1,1)),('star-oversize-premium-zipp-hoodie',12,.336,-.004,.252,-1.4,1.33,(0,.01,1,1)),('her-mevsim-giyilebilen-vnm-nakisli-ayarlanabilir-paca-baggy-esofman-alti',15,.340,-.376,.252,1.0,1.33,(0,.01,1,1)),('zaee-edition-nakisli-premium-oversize-cropped-zipper',14,-.004,-.408,.270,-1.6,1,(0,.17,1,.86))]
for k,(s,i,x,y,w,r,o,b) in enumerate(L):
    W=int(6000*w);baski(f'a{k}',foto(s,i,W,int(W*o),b,int(W*.035)),x,y,w,r,(R(0,.004),R(0,.004),R(.004,.013),R(.004,.013)),.0012,.42);a=math.radians(r);h=w*o/2-.002
    maske(f't{k}',x-h*math.sin(a)+R(-.02,.02),y+h*math.cos(a),R(.060,.080),r+R(-7,7),w=.024,seed=k+77,col=((38,72,160),(236,232,222))[k%2])
im=Image.new('RGB',(2400,1200),(30,62,158));d=ImageDraw.Draw(im);W=(244,240,228);d.text((1200,470),'mavi',font=F('CaveatBrush.ttf',860),fill=W,anchor='mm');l=logob(620);im.paste(W,(890,960),l)
baski('bas',im,.002,.428,.384,-1.2,(.003,.003,.010,.010),.0012,.5)
maske('b0',-.170,.522,.062,42,seed=71,col=(236,232,222));maske('b1',.174,.516,.062,-44,seed=72,col=(236,232,222))
D=(-.62,-.46,-.64);sun(D,2.8,(1,.93,.84),.53)
isik('lythwood_room',.55,1.4)
cek((.05,-.05,2.05),(.0,.0,0),35.5,roll=.5,exp=float(os.environ.get('EX','0')),f=5.6)
