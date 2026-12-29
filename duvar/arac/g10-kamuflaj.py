from gercek import *
random.seed(110)
duvar('concrete_wall_006',2.1,(.3,.2),.6,.95,1.,kab=.6)
K='kamuflaj-desenli-ekstra-baggy-kargo-pantolon'
L=[('zaee-camo-nakisli-oversize-premium-hoodie',0,(0,.03,1,.95)),('kamuflaj-desenli-oversize-zip-hoodie-baggy-esofman-takimi',2,(0,0,1,1)),(K,2,(0,.02,1,1)),('kamuflaj-baggy-kadin-pantolon',0,(0,.02,1,1)),('on-siparis-kamuflaj-uzun-kollu-oversize-tisort',0,(0,.03,1,.95)),('kamuflaj-desenli-crop-zip-hoodie-ve-oversize-balon-paca-esofman-takimi',3,(0,.02,1,1))]
T_=(74,80,52)
for k,(s,i,b) in enumerate(L):
    c,r=k%3,k//3;x=(c-1)*.300+R(-.005,.005);y=(.362 if r==0 else -.368)+(.012,-.010,.006)[c]*(1-2*r);a=R(-2,2);w=.284;h=w*1.42;baski(f'a{k}',foto(s,i,1700,2414,b,58),x,y,w,a,(R(0,.003),R(0,.003),R(.004,.013),R(.004,.013)),.0012,.42);ra=math.radians(a)
    for q in(-1,1):
        lx,ly=q*(w/2-.010),h/2-.010;maske(f't{k}{q}',x+lx*math.cos(ra)-ly*math.sin(ra),y+lx*math.sin(ra)+ly*math.cos(ra),R(.054,.066),a-q*45+R(-6,6),w=.024,seed=k*5+q+9,col=T_)
im=Image.new('RGB',(3700,760),(214,205,178));d=ImageDraw.Draw(im);W=(38,42,28);d.text((130,390),'KAMUFLAJ',font=F('SairaStencilOne.ttf',520),fill=W,anchor='lm');l=logob(640);im.paste(W,(2930,170),l);f=F('SpaceMono_700Bold.ttf',72)
for j,t in enumerate(('kış 26/27','altı parça')):d.text((2930,460+j*105),t,font=f,fill=W,anchor='lm')
baski('bas',im,-.004,-.004,.890,-.8,(.004,.010,.010,.004),.0014,.5)
D=(-.66,-.42,-.60);sun(D,4,(1,.92,.80),.53)
isik('courtyard',.6,2.0)
cek((-.05,-.05,2.05),(.0,-.004,0),35.5,roll=-.6,exp=float(os.environ.get('EX','-.1')),f=5.6)
