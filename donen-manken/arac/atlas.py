import numpy as np
from PIL import Image,ImageDraw,ImageFilter
import json
from scipy.ndimage import gaussian_filter as gf
R=2200
def noise(shape,cells,seed,oct=4):
    r=np.random.default_rng(seed);o=np.zeros(shape,'f4');a=1;s=0
    for k in range(oct):
        c=(max(2,int(cells*shape[0]/max(shape)*2**k)+2),max(2,int(cells*shape[1]/max(shape)*2**k)+2))
        o+=a*np.asarray(Image.fromarray(r.random(c).astype('f4')).resize(shape[::-1],Image.BICUBIC));s+=a;a*=.5
    return o/s
def line(sh,pts,w,box):
    im=Image.new('L',(sh[1],sh[0]),0);d=ImageDraw.Draw(im)
    for p in pts: d.line([((x-box[0])*R,(box[3]-z)*R) for x,z in p],fill=255,width=max(1,int(w*R)),joint='curve')
    return np.asarray(im,'f4')/255
bl=lambda a,s:gf(a.astype('f4'),s*R,truncate=3)
def samp(T,u,v):
    """T [0-1], u saga v asagi 0..1"""
    H,W=T.shape;ok=(u>0)&(u<1)&(v>0)&(v<1);x=np.clip(u*(W-1),0,W-2);y=np.clip(v*(H-1),0,H-2);i=y.astype(int);j=x.astype(int);a=x-j;b=y-i
    return ok*((T[i,j]*(1-a)+T[i,j+1]*a)*(1-b)+(T[i+1,j]*(1-a)+T[i+1,j+1]*a)*b)
# --- baskilar
G=np.asarray(Image.open('p/BH.webp').convert('L'),'f4')/255;k=2043/714
def vec(c,lo,hi,up=4,b=2.2):
    i=Image.fromarray(c.astype('f4')).resize((c.shape[1]*up,c.shape[0]*up),Image.LANCZOS);return np.clip((gf(np.asarray(i),b)-lo)/(hi-lo),0,1)
star=vec(G[int(400*k):int(452*k),int(333*k):int(388*k)],.42,.6)
y0,y1=int(466*k),int(800*k);ws=int(112*k);sl=np.zeros((y1-y0,ws),'f4')
ed=np.array([np.where(G[y,:int(660*k)]<.75)[0].max() for y in range(y0,y1)],float);ed=np.polyval(np.polyfit(np.arange(len(ed)),ed,4),np.arange(len(ed)))
for i,y in enumerate(range(y0,y1)):
    sl[i]=np.interp(ed[i]-np.arange(ws)[::-1],np.arange(G.shape[1]),G[y])      # sag kenar = dis dikis
sl[:, -int(3*k):]=0; sl=vec(sl,.38,.62,3,1.6);sl[int(sl.shape[0]*.9):,:int(sl.shape[1]*.5)]=0
diff=np.asarray(Image.open('t_diff.png'),'f4')/255; diff[-120:,-60:]=0;diff[:40,200:420]=0
Image.fromarray((np.hstack([sl,np.zeros((sl.shape[0],40))])*255).astype('uint8')).save('t_sl.png');Image.fromarray((star*255).astype('uint8')).save('t_star.png')
z=np.load('hoodie0.npz');q=json.load(open('kal.json'));U=np.array(q['U']);c0=np.array(q['c0']);Lc=q['Lc'];Nn=np.array([-U[1],U[0]]);Nn*=np.sign(Nn[1])
def hoodie():
    box=(-.88,.82,.88,1.86);H,W=int((box[3]-box[1])*R),int((box[2]-box[0])*R)
    xx,zz=np.meshgrid((np.arange(W)+.5)/R+box[0],box[3]-(np.arange(H)+.5)/R)
    ax=lambda t,s:tuple(c0+U*t+Nn*s);mr=lambda L:[(-x,y) for x,y in L]
    for sd in (0,1):
        ax_=np.abs(xx);t=(ax_-c0[0])*U[0]+(zz-c0[1])*U[1];s=(ax_-c0[0])*Nn[0]+(zz-c0[1])*Nn[1]
        n=noise((H,W),7,11,5);f=noise((H,W),400,3+sd,2)
        alb=.028+.050*np.clip((n-.42)*2.8,0,1)+.008*(f-.5)
        hem=(ax_<.42)&(zz<1.135);cuf=(ax_>.4)&(t>Lc-.075);rib=hem|cuf
        arm=[ax(.085,.15),ax(.09,.04),(.338,1.45),(.362,1.37),(.39,1.27)];seams=[arm,mr(arm)]
        hl=[[(-.4,1.135),(.4,1.135)]];cl=[[ax(Lc-.075,-.12),ax(Lc-.075,.12)]];cl=cl+[mr(cl[0])]
        pk=[(-.195,1.135),(-.215,1.215),(-.15,1.38),(.15,1.38),(.215,1.215),(.195,1.135)]
        S=line((H,W),seams+hl+cl,.0016,box);S2=line((H,W),[[(x+.008*np.sign(x),y) for x,y in L] for L in seams],.001,box)
        ht=-1.2*bl(S,.0014)-.45*bl(S2,.0006)+.0
        w=bl(S,.006)*2.2+bl(S,.02)*2.5
        fr=bl(line((H,W),hl+cl,.004,box),.001)*np.clip((noise((H,W),260,8+sd,2)-.42)*6,0,1)   # sokuk kenar
        if sd==0:
            P=line((H,W),[pk],.0016,box);inn=[(x*.955,1.38-(1.38-y)*.97-.006) for x,y in pk[1:5]];P2=line((H,W),[pk[:3],pk[3:],],.001,box)
            inn2=[(-.137,1.372),(-.200,1.217)];P2=line((H,W),[inn2,mr(inn2),[(-.15,1.372),(.15,1.372)]],.0009,box)
            ht+=-.8*bl(P,.0012)-.4*bl(P2,.0005);w+=bl(P,.004)*1.6+bl(P2,.003)*.8
            m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon([((x-box[0])*R,(box[3]-y)*R) for x,y in pk],fill=255);ht+=.55*bl(np.asarray(m,'f4')/255,.0012)
        alb=alb+.11*np.clip(w,0,1.2)*(.4+n)+.30*np.clip(fr,0,1)
        # ribana
        co=np.where(cuf,s,xx);ht=np.where(rib,ht+.55*np.abs(np.sin(co*np.pi/.0042)),ht+.25);alb=np.where(rib,alb*.8,alb)
        pr=np.zeros((H,W),'f4')
        if sd==0:
            wd=.092;hh=wd*star.shape[0]/star.shape[1];pr=np.maximum(pr,samp(star,(xx+wd/2)/wd,(1.640+hh/2-zz)/hh))
            L=.375;wS=L*sl.shape[1]/sl.shape[0]*1.08;edge=.124
            m=samp(sl,1-(edge-s)/wS,(t-.106)/L)*(xx>.2);pr=np.maximum(pr,m)
        yield alb,pr,ht
def pants():
    box=(-.42,.01,.42,1.29);H,W=int((box[3]-box[1])*R),int((box[2]-box[0])*R)
    xx,zz=np.meshgrid((np.arange(W)+.5)/R+box[0],box[3]-(np.arange(H)+.5)/R)
    xo=np.interp(zz,[.025,.45,.75,1.02,1.15,1.27],[.398,.388,.365,.335,.300,.235])
    for sd in (0,1):
        n=noise((H,W),7,31,5);f=noise((H,W),400,5+sd,2)
        d=xo-np.abs(xx);sig=d if sd==0 else -d
        alb=.028+.050*np.clip((n-.42)*2.8,0,1)+.008*(f-.5)+.06*np.exp(-((np.abs(xx)-.17)/.05)**2)*np.exp(-((zz-.78)/.16)**2)*(sd==0)*np.where(xx<0,1.6,.9)
        alb=alb+(.30*np.exp(-((xx+.165)/.036)**2)*np.exp(-((zz-.80)/.12)**2)*(.62+.55*noise((H,W),320,77,3))*.62*(.5+n)+.07*np.exp(-((xx-.12)/.03)**2)*np.exp(-((zz-.80)/.1)**2))*(sd==0)
        pc=[(.140,1.215),(.180,1.13),(.262,1.03)];S=line((H,W),[[(0,1.27),(0,.880)]]+([pc,[(-x,y) for x,y in pc]] if sd==0 else []),.0016,box);e=np.exp(-(d/.0022)**2);h=np.exp(-((zz-.055)/.0014)**2)
        ht=.25-1.1*bl(S,.0012)-1.1*e-.6*h;alb=alb+.09*np.clip(bl(S,.006)*2+np.exp(-(d/.01)**2)*.7+np.exp(-((zz-.035)/.02)**2)*.8,0,1)
        L=.67;w=L*sl.shape[1]/sl.shape[0]*1.3
        pr=samp(sl,1-(sig-np.interp(zz,[.38,1.02],[.095,.052]))/w,(1.02-zz)/L)*(xx>0)
        yield alb,pr,ht
for nm,g in(('hoodie',hoodie),('pants',pants)):
    A,P,H=[np.vstack(x) for x in zip(*g())]
    P=P*np.clip(1.12-.35*np.clip((noise(P.shape,300,77,3)-.55)*4,0,1),0,1)
    Image.fromarray((np.clip(A,0,1)*65535).astype('uint16')).save(f'a_{nm}.png');Image.fromarray((np.clip(P,0,1)*255).astype('uint8')).save(f'p_{nm}.png')
    H=(H+1.5)/3;Image.fromarray((np.clip(H,0,1)*65535).astype('uint16')).save(f'h_{nm}.png')
    v=np.clip(A*4+P*.8,0,1);v[:]=np.clip(v+(H-.58)*1.2,0,1);i=Image.fromarray((v*255).astype('uint8'));i.thumbnail((1000,1400));i.save(f'pv_{nm}.png');print(nm,A.shape)
