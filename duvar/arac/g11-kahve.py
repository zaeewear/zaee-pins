from gercek import *
random.seed(121)
duvar('plywood',1.6,(.15,.35),.75,1.0,.8,kab=.15)
L=[('desert-landscape-kadife-oversize-bomber-ceket',0,.140,.215,.580,.7,1.22,(0,.01,1,1)),('amore-nakisli-oversize-premium-triko-kazak',0,-.315,.050,.262,-1.8,4/3,(0,.02,1,1)),('pieli-baggy-premium-kadife-pantolon',6,-.337,-.348,.214,1.4,4/3,(0,.02,1,1)),('velvet-code-premium-kadife-desen-mevsimlik-ceket',8,-.110,-.362,.214,-1.5,4/3,(0,.02,1,1)),('drape-baggy-kumas-pantolon',3,.116,-.346,.214,1.0,4/3,(0,.02,1,1)),('reborn-nakisli-premium-oversize-zip-hoodie',8,.342,-.360,.214,-1.2,4/3,(0,.02,1,1))]
for k,(s,i,x,y,w,r,o,b) in enumerate(L):
    W=2900 if w>.3 else 1500;baski(f'a{k}',foto(s,i,W,int(W*o),b,85 if w>.3 else 50),x,y,w,r,(R(.001,.004),R(.001,.004),R(.004,.012),R(.004,.012)),.0012,.42);a=math.radians(r);h=w*o/2-.002
    for q in((-.36,.36) if k==0 else (0,)):lx=q*w+R(-.01,.01);maske(f't{k}{q}',x+lx*math.cos(a)-h*math.sin(a),y+lx*math.sin(a)+h*math.cos(a),R(.058,.076),r+90*(k==0)+R(-6,6),w=.024,seed=k+int(q*9)+29)
im=Image.new('RGB',(1600,1500),(70,44,30));d=ImageDraw.Draw(im);W=(240,224,198);d.text((130,480),'Kahve',font=F('InstrumentSerif_400Regular.ttf',620),fill=W,anchor='lm');d.text((130,860),'ve bej, altı parça',font=F('InstrumentSerif_400Regular_Italic.ttf',190),fill=W,anchor='lm');l=logob(620);im.paste(W,(140,1170),l)
baski('bas',im,-.317,.410,.262,1.3,(.003,.003,.010,.008),.0012,.5)
maske('b0',-.317,.531,.070,3,seed=71)
area((1.8,.8,1.0),(-.05,0,0),.8,1.2,40,(1,.93,.84),False)
isik('lythwood_room',.5,.4)
cek((.04,-.06,2.05),(.002,.018,0),35.5,roll=.4,exp=float(os.environ.get('EX','0')),f=5.6)
