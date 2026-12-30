import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='tiger-nakisli-limited-edition-oversize-double-zip-hoodie'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=2700,3150;z=Kagit(W,H,seed=221);a,m,L,R=hazir(S,2,2250,3,seed=2);m=np.uint8(nd.binary_fill_holes(m));L,R=bolge(a,m,3);h,w=m.shape;gx,gy=(W-w)//2,480;print(R,h,w)
z.gecis(a,m,L,R,gx,gy,b1=.10,b2=.205,eg_=.05,seed=8);z.yazi('kaplan & şakayık',150,90,230,rot=2,kal=700,koyu=1);z.cizgi([(160,385),(700,370),(1330,340)],6,.95,tek=2);z.logo(lg,2130,175,410)
A,F_=z.bas();Image.fromarray(A).save('tex/k22.png');Image.fromarray(F_).save('tex/k22f.png')
# aydınger çizimi: nakışın çizgileri kurşun kalemle
b=al(S,2);H0,W0=b.shape[:2];q=b[int(.285*H0):int(.757*H0),int(.24*W0):int(.76*W0)].astype('f4');f=1.9;q=cv2.resize(q,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);v=q.max(2);bg=cv2.GaussianBlur(cv2.erode(v,np.ones((31,31))),(0,0),20);e=v-bg;Y,X=np.mgrid[:v.shape[0],:v.shape[1]].astype('f4');Y/=v.shape[0];X/=v.shape[1]
kap=np.clip((np.abs(X-.497)-(.215-.0*Y)+ (Y-.0)*1.72)*12,0,1);kap=np.where(Y<.20,kap,1);k=np.clip((e-20)/70,0,1)*kap;k[(Y>.985)&((X<.2)|(X>.8))]=0;k[(X<.065)&(Y<.35)]=0;k[(X>.94)&(Y<.12)]=0;k[Y>.995]=0;k=cv2.GaussianBlur(k,(0,0),.9);r=np.random.default_rng(4);g=cv2.GaussianBlur(r.normal(0,1,v.shape).astype('f4'),(0,0),1.1);g/=g.std();k=np.clip(k*(.92+.22*g),0,1)
h,w=k.shape;W,H=w+360,h+520;z=Kagit(W,H,seed=222,pp=(.93,.935,.94));z.koy(k,None,180,330);z.yazi('nakış çizimi',130,70,190,rot=2,kal=700,koyu=1);z.logo(lg,W-480,130,340)
for (x,y) in((70,70),(W-70,70),(70,H-70),(W-70,H-70)):z.cizgi([(x-35,y),(x+35,y)],4,.8);z.cizgi([(x,y-35),(x,y+35)],4,.8)
P,_=z.bas();P=np.uint8(255*(P/255.)**1.8);print(P.shape);Image.fromarray(P).save('tex/k22y.png')
o=Image.new('RGB',(2100,1200));o.paste(Image.fromarray(A).resize((1000,1167)),(0,0));p=Image.fromarray(P);p.thumbnail((1080,1200));o.paste(p,(1010,0));o.save('t5.jpg')
