import sys;sys.path.insert(0,'.')
from kagit import *
S='zaee-camo-nakisli-oversize-premium-hoodie'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
print(al(S,0).shape)
W,H=2700,3150;z=Kagit(W,H,seed=211);a,m,L,R=hazir(S,0,2200,4,seed=2);from scipy import ndimage as nd;f0=nd.binary_fill_holes(m);l,n=nd.label(f0&(m==0));sz=np.bincount(l.ravel());m=np.uint8(f0);L,R=bolge(a,m,5);h,w=m.shape;gx,gy=(W-w)//2,520;print(R,h,w)
z.gecis(a,m,L,R,gx,gy,b1=.135,b2=.235,eg_=.03,seed=8);z.yazi('kamuflaj',150,100,280,rot=2,kal=700,koyu=1);z.cizgi([(160,415),(560,400),(1010,375)],6,.95,tek=2);z.logo(lg,2100,185,420)
A,F_=z.bas();Image.fromarray(A).save('tex/k21.png');Image.fromarray(F_).save('tex/k21f.png');json.dump([[float(v) for v in c] for c in R],open('tex/k21.json','w'))

RK=[(92,96,76),(214,193,170),(76,42,40),(28,28,30)]
W,H=1500,2500;z=Kagit(W,H,seed=212);b=al(S,5);bh,bw=b.shape[:2];q=b[int(bh*.42):int(bh*.42)+900,int(bw*.5)-450:int(bw*.5)+450];q=cv2.resize(q,(1180,1180),interpolation=cv2.INTER_CUBIC);PZ=1180;e=20
r_=list(range(e,PZ-e+1,e));pt=[(x,e if (x//e)%2 else 2) for x in r_]+[(PZ-e if (y//e)%2 else PZ-2,y) for y in r_]+[(x,PZ-e if (x//e)%2 else PZ-2) for x in r_[::-1]]+[(e if (y//e)%2 else 2,y) for y in r_[::-1]];im=Image.new('L',(PZ*2,PZ*2));ImageDraw.Draw(im).polygon([(x*2,y*2) for x,y in pt],fill=255);al_=np.asarray(im.resize((PZ,PZ),Image.LANCZOS))
Q=np.asarray(Image.fromarray(np.dstack([q,al_])).rotate(1.3,Image.BICUBIC));D=np.zeros((H,W,4),'u1');D[300:300+PZ,160:160+PZ]=Q
z.yazi('kumaş',130,70,190,rot=2,kal=700,koyu=1);z.logo(lg,1100,120,270)
for j,c in enumerate(RK):z.boya(150+(j%2)*640,1620+(j//2)*380,500,190,c,seed=j+3);z.yazi(('haki','bej','kahve','siyah')[j],180+(j%2)*640,1830+(j//2)*380,120,rot=1.5,koyu=1)
P,_=z.bas();g=D[...,3]/255.;g1=cv2.GaussianBlur(np.roll(np.roll(g,10,0),-8,1),(0,0),9);P=np.uint8(P*(1-.4*g1)[...,None]*(1-g[...,None])+D[...,:3]*g[...,None]);Image.fromarray(P).save('tex/k21r.png');Image.fromarray(D).save('tex/k21rf.png')
o=Image.new('RGB',(1720,1167));o.paste(Image.fromarray(A).resize((1000,1167)),(0,0));o.paste(Image.fromarray(P).resize((700,1167)),(1010,0));o.save('t5.jpg')
