from gercek import *
random.seed(99)
duvar('rough_linen',.55,(.2,.1),.75,1.05,1.,kab=.35)
def band(k,x,y,w,o,r,col,ww=.024):a=math.radians(r);h=w*o/2-.002;maske(f't{k}',x-h*math.sin(a)+R(-.02,.02),y+h*math.cos(a),R(.060,.080),r+R(-7,7),w=ww,seed=k+19,col=col)
L=[('orme-ekstra-kalin-desenli-premium-triko-kazak',4,-.222,.285,.415,-1.1,(0,.02,1,1)),('pixel-fade-oversize-triko',0,.222,.300,.415,.9,(0,.02,1,1)),('zaee-star-premium-oversize-triko-kazak',0,-.337,-.178,.212,1.6,(0,.02,1,1)),('desenli-oversize-premium-triko',6,-.112,-.190,.212,-1.3,(0,.02,1,1)),('studio-stripe-knit-crop-boy-triko-ceket',5,.113,-.172,.212,1.1,(0,.02,1,1)),('clean-heart-oversize-premium-triko-kazak',0,.338,-.186,.212,-1.9,(0,.02,1,1))]
for k,(s,i,x,y,w,r,b) in enumerate(L):
    W=2300 if w>.3 else 1300;baski(f'a{k}',foto(s,i,W,int(W*4/3),b,75 if w>.3 else 45),x,y,w,r,(R(0,.004),R(0,.004),R(.004,.014),R(.004,.014)),.0012,.42);band(k,x,y,w,4/3,r,(238,234,224))
im=Image.new('RGB',(3500,900),(122,30,38));d=ImageDraw.Draw(im);W=(246,238,222);d.text((150,470),'Triko',font=F('InstrumentSerif_400Regular_Italic.ttf',820),fill=W,anchor='lm');l=logob(760);im.paste(W,(2560,190),l);f=F('SpaceMono_400Regular.ttf',80)
for j,t in enumerate(('kış 26/27','altı örgü')):d.text((2560,520+j*115),t,font=f,fill=W,anchor='lm')
baski('bas',im,.0,-.462,.840,.6,(.010,.003,.006,.010),.0012,.5)
maske('b0',-.405,-.362,.066,40,seed=71,col=(238,234,224));maske('b1',.408,-.353,.066,-43,seed=72,col=(238,234,224))
area((-1.7,.9,.95),(.05,0,0),.7,1.3,42,(1,.95,.88),False)
isik('photo_studio_loft_hall',.5,1.0)
cek((.05,-.04,2.05),(.0,.012,0),35.5,roll=.5,exp=float(os.environ.get('EX','0')),f=5.6)
