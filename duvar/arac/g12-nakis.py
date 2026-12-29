from gercek import *
random.seed(132)
duvar('white_plaster_02',1.8,(.2,.15),.4,.92,1.,kab=.5)
L=[('samuray-nakisli-oversize-double-zip-hoodie',3),('desert-soul-premium-double-zip-hoodie',3),('sakura-flow-premium-embroidered-zip-hoodie',0),('nmt-cltive-nakisli-oversize-zip-hoodie',3),('zaee-camo-nakisli-oversize-double-zip-hoodie',2),('zaee-edition-nakisli-premium-oversize-cropped-zipper',5)]
for k,(s,i) in enumerate(L):
    c,r=k%2,k//2;x=(-.292,.292)[c]+R(-.006,.006);y=.385-r*.386+(.010,-.010)[c]+R(-.004,.004);a=R(-1.8,1.8);w=.292;h=w*1.25;baski(f'a{k}',foto(s,i,1750,2188,(0,.03,1,.96),58),x,y,w,a,(R(0,.003),R(0,.003),R(.004,.013),R(.004,.013)),.0012,.42);ra=math.radians(a)
    maske(f't{k}',x-(h/2-.002)*math.sin(ra)+R(-.03,.03),y+(h/2-.002)*math.cos(ra),R(.062,.080),a+R(-6,6),w=.023,seed=k+41,col=((34,34,36),(196,52,44))[(k+r)%2])
t=Image.new('L',(4300,960),0);d=ImageDraw.Draw(t);d.text((150,470),'NAKIŞ',font=F('BebasNeue_400Regular.ttf',980),fill=255,anchor='lm');l=logob(860);t.paste(l,(3200,190));f=F('SpaceMono_400Regular.ttf',84)
for j,q in enumerate(('zip hoodie','altı parça','kış 26/27')):d.text((3200,470+j*120),q,font=f,fill=255,anchor='lm')
im=Image.new('RGB',(960,4300),(24,24,26));im.paste((242,238,228),(0,0),t.rotate(-90,expand=True))
baski('bas',im,.0,.0,.232,-.6,(.003,.003,.010,.012),.0012,.5)
maske('b0',.0,.519,.085,-3,seed=71,col=(196,52,44));maske('b1',.004,-.519,.080,4,seed=72,col=(196,52,44))
D=(.64,-.46,-.62);sun(D,2.6,(1,.93,.84),.53)
isik('artist_workshop',.7,1.0)
cek((-.04,-.05,2.05),(.0,-.002,0),35.5,roll=-.5,exp=float(os.environ.get('EX','-.1')),f=5.6)
