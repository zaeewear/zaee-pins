from gercek import *
random.seed(88)
duvar('concrete_floor_worn_001',2.0,(.2,.4),.7,1.0,1.,kab=.5)
L=[('akrep-nakisli-premium-oversize-baggy-jean-pantolon',3,(.0,.02,1,.88)),('gridlock-super-baggy-jean',0,(0,.03,1,.89)),('kot-ceket',4,(0,.02,1,.80)),('code-orange-fold-baggy-jean',0,(0,.03,1,.89)),('ds-ekstra-baggy-jean',9,(0,.02,1,.88)),('vintage-wash-nakisli-oversize-baggy-jean-pantolon',6,(0,.02,1,.89))]
for k,(s,i,b) in enumerate(L):
    c,r=k%3,k//3;baski(f'a{k}',foto(s,i,1700,2150,b,60),(c-1)*.306+R(-.008,.008),.375-r*.402+(c-1)*.012+R(-.008,.008),.290,R(-3,3),tuple(R(.001,.010) for _ in range(4)),.001+k*.0005,.36)
im=Image.new('RGB',(3600,1080),(28,44,78));d=ImageDraw.Draw(im);W=(236,228,206);d.text((130,560),'DENIM',font=F('Anton_400Regular.ttf',800),fill=W,anchor='lm');l=logob(760);im.paste(W,(2680,200),l);f=F('SpaceMono_700Bold.ttf',78)
for j,t in enumerate(('kış 26/27','beş jean','bir kot ceket')):d.text((2680,560+j*120),t,font=f,fill=W,anchor='lm')
baski('bas',im,.0,-.395,.900,-.7,(.010,.004,.008,.010),.001,.55)
D=(.66,-.40,-.60);sun(D,5,(1,.91,.78),.53)
isik('courtyard',.65,1.2)
cek((-.04,-.08,2.05),(.0,-.012,0),35.5,roll=-.7,exp=float(os.environ.get('EX','-.1')),f=5.6)
