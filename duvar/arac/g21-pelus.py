from ortak import *
random.seed(221)
duvar('dark_wood',1.6,(.15,.2),.14,1.1,1.,kab=.45)
C=(236,234,226)
kart(0,'renkli-oversize-premium-pelus-mont',0,-.232,.296,.425,1.1,1.16,(0,.0,1,1),C,bias=.1)
kart(1,'desenl-ozel-seri-yuksek-kalite-pelus-mont',0,.230,.288,.425,-1.3,1.16,(0,.0,1,1),C,bias=.1)
for k,(s,i) in enumerate([('oversize-premium-pelus-ceket',0),('oversize-premium-yarim-fermuarli-pelus-mont',0),('oversize-pelus-ceket',4),('oversize-premium-pelus-mont-1',6)],2):
    kart(k,s,i,(k-3.5)*.228,-.346+(.008 if k%2 else -.008),.214,R(-1.6,1.6),1.36,(0,.0,1,1),C,ww=.022,bias=.1)
im=Image.new('RGB',(3700,640),(238,228,206));d=ImageDraw.Draw(im);W=(58,34,24);d.text((130,265),'peluş',font=F('InstrumentSerif_400Regular_Italic.ttf',500) if os.path.exists('fonts/InstrumentSerif_400Regular_Italic.ttf') else F('BebasNeue_400Regular.ttf',620),fill=W,anchor='lm');l=logob(760);im.paste(W,(2800,120),l);f=F('SpaceMono_400Regular.ttf',78)
for j,t in enumerate(('kış 26/27','altı ceket')):d.text((2800,390+j*105),t,font=f,fill=W,anchor='lm')
baski('bas',im,0,-.075,.885,-.5,(.004,.007,.006,.008),.0012,.5)
D=(-.60,-.50,-.62);sun(D,2.6,(1,.93,.84),.53);isik('courtyard',.6,1.2)
cek((.04,-.05,2.05),(0,.012,0),35.5,roll=.4,exp=float(os.environ.get('EX','0')),f=5.6)
