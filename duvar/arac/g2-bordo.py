from gercek import *
random.seed(21)
duvar('wood_table_001',1.15,(.22,.05),.62,1.0,.45,kab=.05)
L=[('a3','a-baskili-oversize-premium-sweatshirt',8,-.285,-.395,.245,-6),('a5','heaven-jj-oversize-parcali-sweatshirt',8,.262,-.520,.225,-4,(.06,.03,.94,.80)),('a1','deri-ceket',6,.255,.140,.270,3.5),('a2','hoolywood-nakisli-oversize-sweatshirt',0,.245,-.215,.265,-2),('a4','kislik-kumas-oversize-premium-basic-fermuarli-sweatshirt',6,-.015,-.455,.225,4),('a0','premium-nakisli-shadow-oversize-zipp-hoodie',8,-.150,.015,.380,-1.8)]
for k,(n,s,i,x,y,w,r,*c) in enumerate(L):baski(n,foto(s,i,2200 if w>.3 else 1700,2933 if w>.3 else 2267,*c),x,y,w,r,tuple(R(.001,.012) for _ in range(4)),.0008+k*.0042,.30)
im=Image.new('RGB',(2700,1000),(239,231,214));d=ImageDraw.Draw(im);d.text((130,520),'Bordo',font=F('InstrumentSerif_400Regular.ttf',900),fill=(92,14,28),anchor='lm');l=logob(420);im.paste((92,14,28),(2130,150),l);f=F('InstrumentSerif_400Regular_Italic.ttf',84)
for j,t in enumerate(('altı parça','kış 26/27')):d.text((2130,740+j*96),t,font=f,fill=(92,14,28),anchor='lm')
baski('bas',im,-.085,.425,.560,1.6,(.004,.010,.006,.012),.003,.6)
area((-1.6,1.0,.85),(.05,-.05,0),.6,1.0,46,(1,.90,.78),True)
isik('brown_photostudio_02',.30,.6)
cek((.07,-.12,2.02),(.0,-.062,0),36.5,roll=-.8,exp=float(os.environ.get('EX','0.1')),f=4.5)
