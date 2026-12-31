from kagit import *
R=1.38;W=1800;H=int(W*R)
def foto(S,i,n,dy=.5,z=1.):
    a=al(S,i)[...,:3];h,w=a.shape[:2];cw=w/z;ch=cw*R
    if ch>h:ch=h;cw=h/R
    x=(w-cw)/2;y=(h-ch)*dy;q=Image.fromarray(a[int(y):int(y+ch),int(x):int(x+cw)]).resize((W,H),Image.LANCZOS);print(n,a.shape,W/cw);q.convert('RGBA').save(f'tex/{n}.png');return q
Y='yikamali-script-baskili-oversize-zip-hoodie';K='kelebek-pullu-oversize-zip-hoodie'
L=[foto(Y,4,'y101',0),foto(Y,0,'y102',0),foto(Y,5,'y103',0),foto(K,4,'l101',0),foto(K,3,'l102',0),foto(K,0,'l103',0)]
O=Image.new('RGB',(1840,560));[O.paste(q.resize((300,414),3),(j*306,0)) for j,q in enumerate(L)];O.save('p1.jpg')
