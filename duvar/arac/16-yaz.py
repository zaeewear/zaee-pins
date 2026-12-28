from atolye import *
random.seed(163)
for o in [o for o in sc.objects if o.name.split('.')[0]=='box']:bpy.data.objects.remove(o)
# fayans duvar + mozaik başlık
G=.1;m_=.025;X0,X1,Y0,Y1=-.6,.6,.4,.7
GL={'Y':["11....11","11....11","11....11",".11..11.",".11..11.","..1111..","...11...","...11...","...11...","...11..."],'A':["..1111..",".111111.","11....11","11....11","11....11","11111111","11111111","11....11","11....11","11....11"],'Z':["11111111","11111111",".....11.","....11..","...11...","..11....",".11.....","11......","11111111","11111111"]}
cells=[[0]*48 for _ in range(12)]
for k,ch in enumerate('YAZ'):
    for r_ in range(10):
        for c in range(8):
            if GL[ch][r_][c]=='1':cells[r_+1][9+k*11+c]=1
for r_,row in enumerate(["...11...","..1..1..",".1....1.","..1..1..","...11..."]):
    for x0 in(0,40):
        for c in range(8):
            if row[c]=='1':cells[r_+3][x0+c]=2
T=[];M=[]
for i in range(-10,11):
    for j in range(-12,13):
        x,y=(i+.5)*G,(j+.5)*G
        if X0<x<X1 and Y0<y<Y1:continue
        v=R(.93,1.03);T.append((x,y,G-.0032,(.80*v,.815*v,.80*v),.0075))
BL=[(.010,.055,.30),(.014,.085,.38),(.008,.040,.22),(.02,.12,.45)];AQ=[(.36,.66,.70),(.46,.74,.76),(.28,.58,.66),(.62,.82,.82),(.40,.70,.68)];CO=[(.80,.15,.055),(.85,.22,.07)]
for r_ in range(12):
    for c in range(48):k=cells[r_][c];M.append((X0+(c+.5)*m_,Y1-(r_+.5)*m_,m_-.0026,random.choice(BL if k==1 else CO if k==2 else AQ),.0072))
tiles(T);tiles(M,'mozaik',.08)
gm=simple('derz',(.50,.49,.46),.95);nt=gm.node_tree;b=nt.nodes['Principled BSDF'];nt.links.new(mixc(nt,ramp(nt,noisen(nt,5,8),.35,.7,0,1),(.56,.55,.51),(.30,.28,.24)),b.inputs['Base Color']);bumps(nt,b,[(noisen(nt,500,3),.5,.0006)])
grid('derz',0,0,2.4,2.6,0,lambda u,t,px,py:.0052,gm,2,2)
Z0=.0088
# çamaşır ipi ve şortlar
RP,nt,b=mat('ip');nt.links.new(mixc(nt,ramp(nt,noisen(nt,90,2),.45,.55,0,1),(.80,.78,.72),(.10,.24,.52)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.8;bumps(nt,b,[(noisen(nt,600,3),.6,.0008)])
yr=lambda x:.345+.045*(x/.7)**2+.010*x
for s in(0,1):strand([(x+.0*s,yr(x)+.0016*math.cos(i*.7+s*math.pi),.030+.0016*math.sin(i*.7+s*math.pi)) for i,x in enumerate(np.linspace(-.95,.95,500))],.0021,RP)
def clean(slug,i):
    # kenarda kalan beyaz stüdyo gölgesini at
    p=cut(slug,i);a=np.array(p);c=a[...,:3].astype(int);wh=np.uint8((c.min(2)>205)&(c.max(2)-c.min(2)<14));al=a[...,3]>100;ring=al&~(cv2.erode(np.uint8(al),np.ones((3,3),np.uint8),iterations=16)>0);k=np.uint8(al&~((cv2.dilate(wh,np.ones((3,3),np.uint8))>0)&ring));k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));n,lb,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(lb==1+st[1:,4].argmax());k=cv2.erode(k,np.ones((3,3),np.uint8));a[...,3]=cv2.GaussianBlur(k*255,(0,0),.9);p=Image.fromarray(a);return p.crop(p.getbbox())
for n,(s,i,x,w,rot) in enumerate((('r-drop-premium-keten-sort',3,-.405,.300,1.6),('destroyed-pink-layer-denim-shorts',2,0,.300,-1.2),('r-drop-premium-keten-sort',4,.405,.300,1.0))):
    im=clean(s,i);im.save(f'tex/s{n}.png');h=w*im.height/im.width;top=yr(x)+.006;sheet3(f's{n}',x,top-h/2,w,h,rot,.020,(0,0,.006,.010),.0065,.9,True,sp=.1,thick=.0016)
    for q in(-1,1):px=x+q*w*.27;peg(px,yr(px)+.004,0,.027)
# kartpostallar ve renkli su geçirmez bant
RE=(196,40,24);BU=(24,86,170)
K=[('p0','resort-desenli-oversize-gomlek',0,-.395,-.135,.275,1000,1260,'RESORT GÖMLEK','selamlar!',RE,(.02,.02,.98,.98),-4,(34,96,190)),
('p1','classic-wash-baggy-denim-short',0,-.070,-.165,.290,1100,1240,'CLASSIC WASH','deniz iyi mi?',BU,(.10,.03,.90,.665),3,(236,92,40)),
('p2','coastal-club-baskili-oversize-tisort',8,.330,-.150,.300,1000,1200,'COASTAL CLUB','özledik',RE,(.02,.02,.98,.95),-2,(246,200,50)),
('p3','camo-core-shorts',2,-.345,-.520,.320,1200,1130,'CAMO CORE','yaz geliyor',BU,(.05,.02,.95,.72),3,(246,200,50)),
('p4','resort-desenli-oversize-gomlek-1',0,.020,-.555,.285,1000,1260,'RESORT ŞERİT','güneş bol',RE,(.02,.02,.98,.98),-3,(34,150,140)),
('p5','utility-baggy-kargo-short',5,.375,-.520,.290,1100,1240,'UTILITY KARGO','sahildeyiz',BU,(.10,.03,.90,.665),4,(236,92,40))]
for k,(n,s,i,x,y,w,pw,ph,nm,hi,ink,b_,rot,tc) in enumerate(K):
    postcard(n,s,i,pw,ph,nm,hi,b_,ink,seed=k+1);h=w*ph/pw;sheet3(n,x,y,w,h,rot,Z0+.0008,(0,0,R(.004,.012),R(.004,.014)),.0012,.32,True,sp=.5,thick=.0005)
    a=math.radians(rot);tx,ty=x-math.sin(a)*h*.485,y+math.cos(a)*h*.485
    im=Image.new('RGB',(520,150),tc);q=np.array(im).astype('f4');nz=cv2.GaussianBlur(np.random.default_rng(k).normal(0,1,(150,520)).astype('f4'),(0,0),sigmaX=2,sigmaY=30);q*=(1+.05*nz/nz.std())[...,None];Image.fromarray(q.clip(0,255).astype(np.uint8)).save(f'tex/b{k}.png')
    sheet3(f'b{k}',tx,ty,.092,.0265,rot+R(-9,9),Z0+.0022,(0,0,0,0),.0007,.34,False,sp=.5,thick=.0002)

D=(.62,-.40,-.56);sun(D,10,(1,.93,.80),.30)
palm(D,-.70,.62,-.35,1.05,.95,34,2);palm(D,.80,-.10,3.55,.80,1.05,30,5);palm(D,-.85,-.62,.35,.62,.85,28,7)
world('sky.exr',.48,1.2)
shoot((-.07,-.12,1.62),(.0,-.005,0),52.5,roll=1.5,exp=-.62,fstop=3.2,focus=1.62)
