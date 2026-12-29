from masa import *
import json
random.seed(140)
duvar('grey_plaster',1.5,(.3,.25),.35,.55,.6,kab=.12)
TW,TH=.108,.253;RN=[[(v/255)**2.2 for v in c] for c in json.load(open('tex/k10.json'))]
R0,HK,HS=.064,.030,.0205;DX,DY=.200,.372
m,nt,b=pmat('k10w',.93,False,.1);bumps(nt,b,[(noisen(nt,900,3),.25,.0004),(noisen(nt,60,4),.2,.0010)])
V=[];U=[];F_=[];nx,ny=40,420
def ss(t):t=min(1,max(0,t));return t*t*(3-2*t)
for j in range(6):
    cx=(j%3-1)*DX+R(-.004,.004);cy=(.075 if j<3 else .075-DY);rot=math.radians((2.5,-3,1.5,-2,3,-1.5)[j]);B0=len(V);rim=cy+R0;y1=rim-.056
    for a in range(ny+1):
        t=a/ny;y=y1+TH*(1-t);d=y-rim;tri=abs(((y/.0042)%1)*2-1);hw=TW/2-.0017*tri
        if d>=0:z=.0012+(HK+.0012)*max(0,1-d/.085)**2.1
        else:z=.0012+(HK+.0012)-(HK-.004)*ss(-d/.060)
        for k in range(nx+1):
            u=k/nx;x=(u-.5)*2*hw;zz=z+max(0,1-abs(d)/.004 if d<0 else 1)*.0035*max(0,noise.noise(Vector((x*22+j*9,y*16,j))))*ss(d/.03)
            # kenara değen kumaş, kabın yuvarlağına oturur
            yy=y+(.0012*(1-abs(((x/.0042)%1)*2-1)) if a==0 else 0);X=cx+x*math.cos(rot)-(yy-rim)*math.sin(rot);Y=rim+x*math.sin(rot)+(yy-rim)*math.cos(rot);V.append((X,Y,zz));U.append(((j+u)/6 if 0<k<nx else (j+(.002 if k==0 else .998))/6,1-t))
    for a in range(ny):
        for k in range(nx):p=B0+a*(nx+1)+k;F_.append((p,p+nx+1,p+nx+2,p+1))
    emay=simple('emaye%d'%j,(.80,.80,.77),.14,0,Coat_Weight=.8);T=.0018
    lathe([(0,.0005),(R0*.62,.0005),(R0*.80,.004),(R0*.95,.020),(R0,HK-.001),(R0+.002,HK),(R0+.0005,HK+.0009),(R0-T,HK-.0005),(R0*.95-T,.020),(R0*.80-T,.0055),(R0*.6,.0025),(0,.0025)],cx,cy,0,emay,120)
    lathe([(R0+.0002,HK+.0010),(R0+.0022,HK+.0009),(R0+.0030,HK-.0002),(R0+.0022,HK-.0012),(R0+.001,HK-.0014)],cx,cy,0,simple('kenar%d'%j,(.012,.018,.05),.2,0),120)
    c=np.array(RN[j]);g=c.mean();c=np.clip(g+(c-g)*(1.35 if j!=4 else .95),0,1)*(.62 if j!=2 else .88);s_,ns,bs=mat('boya%d'%j);ns.links.new(mixc(ns,ramp(ns,noisen(ns,34,5,1,1.6),.35,.7,0,1),tuple(c*.78),tuple(c*1.12)),bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.045;bs.inputs['Specular IOR Level'].default_value=.5;bumps(ns,bs,[(noisen(ns,26,2),.22,.0022),(noisen(ns,80,2),.10,.0007)])
    n=70;v=[(0,0,HS)];ff=[]
    for a in range(1,14):
        for k in range(n):q=2*math.pi*k/n;r_=(R0*.957-T)*a/13;v.append((r_*math.cos(q),r_*math.sin(q),HS+(.0009*(a/13)**14)))
    ff=[(0,1+k,1+(k+1)%n) for k in range(n)]+[(1+a*n+k,1+(a+1)*n+k,1+(a+1)*n+(k+1)%n,1+a*n+(k+1)%n) for a in range(12) for k in range(n)];o=obj('sivi',v,ff,s_);o.location=(cx,cy,0)
    # kaptan sıçrayan damlalar
    dm=simple('damla%d'%j,tuple(c),.06)
    for q in range(9):
        an=R(0,2*math.pi);rr_=R0+R(.008,.030);x,y=cx+rr_*math.cos(an),cy+rr_*math.sin(an)
        if abs(x-cx)<TW/2+.006 and y>cy:continue
        r_=R(.0006,.0026)*R(.5,1);lathe([(r_,0),(r_*.93,r_*.16),(r_*.65,r_*.27),(r_*.3,r_*.32),(0,r_*.33)],x,y,0,dm,24)
    kagit(f'k10e{j}',cx+(-.012,.010,-.006,.012,-.010,.004)[j],rim+TH-.056+.0235,.088,.0338,(-3,2.5,-1.5,3,-2.5,1.5)[j],.0008,(.002,0,.001,.002),.0003)
e=obj('kumaslar',V,F_,m,U,smooth=True)
# tahta karıştırma çubuğu, ucu boyalı
th,na,ba=mat('cubuk');na.links.new(mixc(na,ramp(na,noisen(na,80,6,.2,3),.3,.72,0,1),(.50,.32,.17),(.68,.48,.28)),ba.inputs['Base Color']);ba.inputs['Roughness'].default_value=.6
o=box(0,.215,-.0065,.0065,-.0012,.0012,th,.0011)
from mathutils import Matrix
o.matrix_world=Matrix.Translation((DX+.012,.075-.020,HS-.004))@Matrix.Rotation(math.radians(-38),4,'Z')@Matrix.Rotation(math.radians(-7.5),4,'Y')
area((-.95,.70,.55),(0,0,0),.40,.6,24,(1,.95,.88),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,5,(1,.97,.93),False);isik('photo_studio_loft_hall',.42,1.0)
cek2(e,'k10f',(.0,-.27,1.28),(.0,-.005,0),34.8,roll=0,exp=float(os.environ.get('EX','0')),f=10)
