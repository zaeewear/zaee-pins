from ortak import *
random.seed(209)
duvar('grey_plaster',2.0,(.3,.1),.4,1.15,1.,kab=.5)
V='her-mevsim-giyilebilen-vnm-nakisli-ayarlanabilir-paca-baggy-esofman-alti'
kart(0,'motive-2m-oversize-sweatshirt',12,0,.128,.418,.5,1.42,(0,.01,1,1),(30,30,32))
for k,(s,i,x,y,r) in enumerate([('yikamali-script-baskili-oversize-zip-hoodie',4,-.350,.372,-2.2),('star-oversize-premium-zipp-hoodie',14,.350,.358,1.8),('falling-detail-oversize-triko-kazak',4,-.348,-.070,1.4),(V,10,.350,-.084,-1.9)],1):
    W=1600;baski(f'a{k}',foto(s,i,W,int(W*1.36),(0,.01,1,1),54),x,y,.250,r,(R(0,.004),R(0,.004),R(.003,.009),R(.003,.009)),.0012,.42);bantla(k,x,y,.250,1.36,r,(30,30,32))
im=Image.new('RGB',(3600,860),(168,22,34));d=ImageDraw.Draw(im);W=(248,240,226);d.text((130,440),'KIRMIZI',font=F('Anton_400Regular.ttf',680),fill=W,anchor='lm');l=logob(780);im.paste(W,(2680,190),l);f=F('SpaceMono_700Bold.ttf',80)
for j,t in enumerate(('kış 26/27','beş parça')):d.text((2680,520+j*112),t,font=f,fill=W,anchor='lm')
baski('bas',im,0,-.425,.900,-.7,(.004,.008,.008,.010),.0012,.5)
D=(.64,-.46,-.62);sun(D,2.8,(1,.93,.84),.53);isik('lythwood_room',.55,1.2)
cek((-.05,-.05,2.05),(.0,.010,0),35.5,roll=-.5,exp=float(os.environ.get('EX','0')),f=5.6)
