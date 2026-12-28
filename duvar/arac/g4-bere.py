from gercek import *
random.seed(44)
duvar('whitewashed_brick',2.3,(.1,.2),.75,1.25,1.,kab=.5)
C=[('star-premium-beanie',0),('zstudio-premium-beanie',0),('union-jack-desenli-premium-beanie',2),('dis-desenli-premium-beanie',0),('bere',7),('star-premium-beanie',4),('union-jack-desenli-premium-beanie',0),('star-premium-beanie',8),('zstudio-premium-beanie',2)]
for k,(s,i) in enumerate(C):
    c,r=k%3,k//3;x=(c-1)*.268+R(-.007,.007);y=.085-r*.272+R(-.007,.007);a=R(-1.8,1.8);w=.236;baski(f'a{k}',foto(s,i,1700,1700,(.0,.17,1,.86),60,.5),x,y,w,a,(R(0,.003),R(0,.003),R(.003,.010),R(.003,.010)),.0012,.42)
    maske(f't{k}',x+R(-.03,.03),y+w/2-.001,R(.060,.082),a+R(-6,6),w=.022,seed=k+3,col=((226,208,164),(196,52,44),(38,84,150))[(k*2+r)%3])
im=Image.new('RGB',(3300,820),(196,38,36));d=ImageDraw.Draw(im);W=(246,241,230);d.text((130,430),'BERE',font=F('Anton_400Regular.ttf',640),fill=W,anchor='lm');l=logob(820);im.paste(W,(2330,170),l);f=F('SpaceMono_700Bold.ttf',78)
for j,t in enumerate(('kış 26/27','dokuz bere')):d.text((2330,500+j*112),t,font=f,fill=W,anchor='lm')
baski('bas',im,.004,.372,.770,-.6,(.002,.002,.012,.010),.0012,.5)
maske('b0',-.372,.468,.07,40,seed=71);maske('b1',.380,.460,.07,-44,seed=72)
area((1.8,.9,1.0),(-.1,-.1,0),.7,1.1,40,(1,.95,.88),False)
isik('artist_workshop',.9,2.2)
cek((-.05,-.06,2.05),(.003,-.022,0),35.5,roll=-.5,exp=float(os.environ.get('EX','0')),f=5.6)
