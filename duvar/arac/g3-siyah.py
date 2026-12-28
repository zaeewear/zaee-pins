from gercek import *
random.seed(33)
duvar('asphalt_02',1.9,(.36,.12),.6,.62,1.)
L=[('a0','a-baskili-oversize-premium-sweatshirt',0,-.330,.235,.292,1.4),('a1','keep-it-real-nakisli-oversize-premium-sweatshirt',0,.000,.205,.292,-1.8),('a2','illusion-nakis-detayli-oversize-deri-ceket',2,.334,.240,.292,.8),('a3','dark-washed-oversize-crop-sweatshirt',0,-.318,-.210,.292,-1.2),('a4','28-nakisli-oversize-sweatshirt',0,.330,-.195,.292,-1.6)]
for k,(n,s,i,x,y,w,r) in enumerate(L):
    baski(n,foto(s,i),x,y,w,r,(.002,.002,.012,.010),.0012,.42);a=math.radians(r);h=w*4/3
    for q in((-1,1),(1,1)) if k%2 else ((-1,1),(1,1),(1,-1),(-1,-1)):
        lx,ly=q[0]*(w/2-.010),q[1]*(h/2-.010);maske(n+f't{q[0]}{q[1]}',x+lx*math.cos(a)-ly*math.sin(a),y+lx*math.sin(a)+ly*math.cos(a),R(.058,.072),r-q[0]*q[1]*45+R(-7,7),w=.026,seed=k*7+q[0]+2*q[1]+5,col=(30,30,32))
im=Image.new('RGB',(1800,2400),(21,21,23));d=ImageDraw.Draw(im);W=(236,235,230);f=F('Anton_400Regular.ttf',760)
d.text((900,560),'SİY',font=f,fill=W,anchor='mm');d.text((900,1390),'AH',font=f,fill=W,anchor='mm');l=logob(560);im.paste(W,(150,2050),l);g=F('SpaceMono_400Regular.ttf',66);d.text((1650,2070),'kış 26/27',font=g,fill=W,anchor='rm');d.text((1650,2160),'beş parça',font=g,fill=W,anchor='rm')
baski('bas',im,.004,-.232,.292,1.2,(.002,.002,.010,.012),.0012,.5)
for q in(-1,1):maske(f'bt{q}',.004+q*.137,-.232+.186+q*.003,.064,1-q*45,w=.026,seed=60+q,col=(30,30,32))
D=(.70,-.42,-.58);sun(D,6.5,(1,.90,.76),.53)
isik('courtyard',.75,1.2)
cek((.05,-.05,2.02),(.002,.004,0),35.5,roll=1.0,exp=float(os.environ.get('EX','-0.22')),f=5.6)
