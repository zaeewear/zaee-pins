from masa import *
random.seed(96)
duvar('oak_veneer_01',1.3,(.5,.1),.55,.95,.5,kab=.08)
# kumaş topları (masanın arkasında) + açılan bordo kumaş
rr=.031
for j,(k,y) in enumerate([(3,.382),(4,.318),(2,.254),(1,.190)]):top(f'k6e{k}',-.42,.42,y,rr,tek=j)
YB=.120;top('k6e0',-.42,.42,YB,.036,tek=5)
m,nt,b=pmat('k6e0',.9,False,.12);[setattr(q,'extension','MIRROR') for q in nt.nodes if q.type=='TEX_IMAGE'];b.inputs['Sheen Weight'].default_value=.25
def zf(px,py):
    d=(YB-.034)-py;q=.0022+.0045*max(0,noise.noise(Vector((px*5,py*7,2))))+.0055*max(0,noise.noise(Vector((px*3+py*2,py*2.2,8)))-.05)
    return q*min(1,max(0,d)/.05)+.0018+(.030*math.exp(-max(0,d)/.012) if d<.08 else 0)
n1,n2=240,170;v=[];uv=[]
for i in range(n1+1):
    for j in range(n2+1):X,Y=-.42+.84*i/n1,YB-.030-(.62)*j/n2;v.append((X,Y,zf(X,Y)));uv.append((X/.30+.2,Y/.30))
obj('acik',v,[(i*(n2+1)+j,i*(n2+1)+j+1,(i+1)*(n2+1)+j+1,(i+1)*(n2+1)+j) for i in range(n1) for j in range(n2)],m,uv,smooth=True)
PW=.300;PH=PW*3350/2700;e=kagit('k6',-.128,-.160,PW,PH,2.2,.0098,(0,.006,.004,.010),.0010)
kr=sheet3('k6k',.176,-.120,.170,.300,-9,.0098,(0,0,0,.004),.0008,.8,True,sp=.15,thick=.0004,nx=60,ny=90)
makas(.150,-.300,24,z=.0105)
for x,y,r_,c in((.118,-.040,40,(.9,.9,.88)),(.236,-.185,-30,(.65,.02,.03)),(.150,-.215,100,(.9,.9,.88))):igne(x,y,r_,c,.0112)
tebesir(.045,-.392,12,(.86,.85,.82),.010) if 0 else None
area((-.95,.70,.55),(0,0,0),.40,.6,24,(1,.93,.84),False);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.42,1.0)
cek2(e,'k6f',(.0,-.245,1.15),(.0,.006,0),35.6,roll=0,exp=float(os.environ.get('EX','0')),f=10)
