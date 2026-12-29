from ortak import *
random.seed(223)
duvar('plastered_wall',2.0,(.3,.2),.6,1.05,1.,kab=.5)
L=[('phoenix-kolye',0),('butterfly-kolye',2),('snake-kolye',3),('gold-chain-bileklik',0),('angel-kolye',2),('clover-kolye',0),('midnight-star-bileklik',2),('rope-kolye',2)]
w=.284;o=1.24;K=(24,23,23)
for k in range(9):
    c,r=k%3,k//3;x=(c-1)*.302+R(-.002,.002);y=(1-r)*.370+R(-.002,.002);W=1700;H=int(W*o)
    if k==0:
        im=Image.new('RGB',(W,H),(196,158,84));d=ImageDraw.Draw(im);T=(24,20,16);d.text((W//2,840),'takı',font=F('InstrumentSerif_400Regular_Italic.ttf',860) if os.path.exists('fonts/InstrumentSerif_400Regular_Italic.ttf') else F('BebasNeue_400Regular.ttf',860),fill=T,anchor='mm');l=logob(620);im.paste(T,((W-620)//2,1450),l);d.text((W//2,1760),'sekiz parça',font=F('SpaceMono_400Regular.ttf',80),fill=T,anchor='mm')
    else:
        s,i=L[k-1];im=foto(s,i,W,H,(0,0,1,1),70,.5,K)
    baski(f'a{k}',im,x,y,w,R(-.9,.9),(R(0,.003),R(0,.003),R(.003,.009),R(.003,.009)),.0012,.42);bantla(k,x,y,w,o,0,(228,224,212))
D=(.62,-.48,-.62);sun(D,2.6,(1,.92,.80),.53);isik('lythwood_room',.55,1.2)
cek((.05,-.05,2.05),(0,.0,0),35.5,roll=.4,exp=float(os.environ.get('EX','0')),f=5.6)
