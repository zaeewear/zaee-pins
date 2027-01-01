exec(open('k10c.py').read().split("Y='yik")[0])
g=lambda p:[k for k in J if k.startswith(p)][0]
Y=g('star-baskili-oversize-t');K=g('zaee-balloon');Z=g('kislik-kumas-oversize-p')
L=[foto(Y,7,'s101',0),foto(Y,0,'s102',0),foto(Y,6,'s103',0),foto(K,6,'t101',.10,1.14),foto(K,5,'t102',.10,1.14),foto(K,8,'t103',.10,1.14),foto(Z,8,'u101',0),foto(Z,6,'u102',0),foto(Z,5,'u103',0)]
O=Image.new('RGB',(2760,420));[O.paste(q.resize((300,414),3),(j*306,0)) for j,q in enumerate(L)];O.save('p2.jpg')
