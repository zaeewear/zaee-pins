exec(open('k10c.py').read().split("Y='yik")[0])
g=lambda p:[k for k in J if k.startswith(p)][0]
def foto2(S,i,n,v0,v1):
    a=al(S,i)[...,:3];h,w=a.shape[:2];a=a[int(v0*h):int(v1*h)];h=a.shape[0];cw=min(w,h/R);x=(w-cw)/2;q=Image.fromarray(a[:int(cw*R),int(x):int(x+cw)]).resize((W,H),Image.LANCZOS);print(n,a.shape,cw);q.convert('RGBA').save(f'tex/{n}.png');return q
M=g('zaee-denim');N=g('her-mevsim-giyilebilen-vnm');V=g('crinkle-white')
L=[foto2(M,0,'D101',.02,.79),foto2(M,9,'D102',.02,.79),foto2(M,6,'D103',.02,.79),foto2(N,11,'E101',.045,.845),foto2(N,13,'E102',.045,.845),foto2(N,15,'E103',.045,.845),foto(V,0,'F101',0),foto(V,2,'F102',0),foto(V,4,'F103',0)]
O=Image.new('RGB',(2760,420));[O.paste(q.resize((300,414),3),(j*306,0)) for j,q in enumerate(L)];O.save('k13.jpg')
