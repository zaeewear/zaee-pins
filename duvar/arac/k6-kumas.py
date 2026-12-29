import sys;sys.path.insert(0,'.')
from kagit import *
S='ekose-oversize-ic-tisort-detayli-gomlek'
W,H=2700,3350;z=Kagit(W,H,seed=23);a,m,L,R=hazir(S,4,2250,2,seed=2);ff=cv2.copyMakeBorder(m,1,1,1,1,cv2.BORDER_CONSTANT);cv2.floodFill(ff,None,(0,0),2);dl=np.uint8(ff[1:-1,1:-1]!=2)&(1-m);bey=int(np.argmax([sum(q) for q in R]));m=np.maximum(m,dl);L[dl>0]=bey;L=np.where(m>0,L,255).astype(np.uint8);kb=1-bey if len(R)==2 else 0;R[kb]=(126,20,40);h,w=m.shape;print(h,w,R);gx,gy=(W-w)//2,620
z.cizgi([(W/2,430),(W/2,gy+h+130)],3,.4);z.gecis(a,m,L,R,gx,gy,b1=.30,b2=.50,eg_=.10,seed=5)
z.yazi('ekose gömlek',130,100,260,rot=2,kal=700,koyu=1);z.cizgi([(140,390),(700,370),(1390,345)],6,.95,tek=2)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();z.logo(lg.crop(b_),2130,170,420)
z.yazi('içi tişört\ndetaylı',2060,440,120,rot=-3,koyu=1);z.cizgi([(2050,560),(1850,620),(1672,850)],5,.85)
z.yazi('büzgülü etek',160,gy+h+60,130,rot=2,koyu=1);z.cizgi([(620,gy+h+70),(720,gy+h+50),(860,gy+h*.985)],5,.85,ok=True)
A,F_=z.bas();Image.fromarray(A).save('tex/k6.png');Image.fromarray(F_).save('tex/k6f.png')
# --- ekose kumaşlar: renkler gömleğin kendi fotoğraflarından ölçülü
N=2700;MM=N/300.
def ekose(k,i):
    q=al(S,i);H_,W_=q.shape[:2];c=q[int(.45*H_):int(.62*H_),int(.27*W_):int(.44*W_)].reshape(-1,3).astype('f4');l=c.mean(1);o=np.argsort(l);n=len(o);koyu=c[o[int(n*.04):int(n*.2)]].mean(0);ort=c[o[int(n*.4):int(n*.62)]].mean(0);ac=c[o[int(n*.965):]].mean(0)
    r=np.random.default_rng(k);y,x=np.mgrid[:N,:N].astype('f4');p=N/30;wx=cv2.GaussianBlur(r.normal(0,1,(N,N)).astype('f4'),(0,0),30)*30*1.2;wy=cv2.GaussianBlur(r.normal(0,1,(N,N)).astype('f4'),(0,0),30)*30*1.2
    u=((x+wx)%p)/p;v=((y+wy)%p)/p;t=N/300/9*9;th=9.;wv=(np.floor((x+y)/ (th/2))%2);kx=np.exp(-((u-.75)/.20)**2);ky=np.exp(-((v-.75)/.20)**2);k_=np.clip(.55*kx+.55*ky,0,1)
    im=ort*(1-k_[...,None]*.80)+koyu*k_[...,None]*.80
    lx=np.clip((.045-np.abs(u-.25))*40,0,1);ly=np.clip((.045-np.abs(v-.25))*40,0,1);dx=(np.sin(y*2*np.pi/th)>-.1);dy=(np.sin(x*2*np.pi/th)>-.1);ln=np.maximum(lx*(.35+.65*dx),ly*(.35+.65*dy));im=im*(1-ln[...,None]*.9)+ac*ln[...,None]*.9
    tx=np.sin(x*2*np.pi/th)*np.sin(y*2*np.pi/th);g=cv2.GaussianBlur(r.normal(0,1,(N,N)).astype('f4'),(0,0),1.1)*2.6;im=im*(1+.13*tx+.10*g)[...,None];Image.fromarray(np.uint8(im.clip(0,255))).save(f'tex/k6e{k}.png');return im
o=Image.new('RGB',(2050,1250));o.paste(Image.fromarray(A).resize((1007,1250)),(0,0))
for k,i in enumerate((4,0,5,6,7)):o.paste(Image.fromarray(np.uint8(ekose(k,i).clip(0,255)[:900,:900])).resize((330,330),3),(1020+(k%3)*340,(k//3)*340))
# --- kraft kalıp: ön beden
P=5200;KW,KH=int(.17*P),int(.30*P);r=np.random.default_rng(6);kr=np.array([196,160,115],'f4')*(1+gur(1,(KH,KW),1.2)*.035+gur(2,(KH,KW),60)*.02)[...,None];im=Image.fromarray(np.uint8(kr.clip(0,255)));d=ImageDraw.Draw(im)
def bz(p0,p1,p2,n=40):t=np.linspace(0,1,n)[:,None];p0,p1,p2=map(np.array,(p0,p1,p2));return [tuple(q) for q in p0*(1-t)**2+2*p1*t*(1-t)+p2*t*t]
X=lambda u,v:(u*KW,v*KH);pol=[X(.04,.985),X(.04,.20)]+bz(X(.04,.20),X(.26,.17),X(.33,.02))+[X(.80,.085)]+bz(X(.80,.085),X(.70,.30),X(.96,.40))+[X(.96,.985)]
f=lambda s:ImageFont.truetype('fonts/Caveat.ttf',s);c=(46,40,36);d.line(pol+[pol[0]],fill=c,width=12);ic=[(KW*.5+(x-KW*.5)*.90,KH*.52+(y-KH*.52)*.945) for x,y in pol]
for i in range(len(ic)):
    p,q=np.array(ic[i]),np.array(ic[(i+1)%len(ic)]);n=max(1,int(np.linalg.norm(q-p)/26))
    for j in range(n):
        if j%2==0:d.line([tuple(p+(q-p)*j/n),tuple(p+(q-p)*(j+1)/n)],fill=c,width=4)
d.line([X(.20,.50),X(.20,.90)],fill=c,width=5);d.polygon([X(.20,.485),X(.175,.515),X(.225,.515)],fill=c);d.polygon([X(.20,.915),X(.175,.885),X(.225,.885)],fill=c);d.text(X(.36,.50),'ön beden',font=f(150),fill=c);d.text(X(.36,.60),'2 adet kes',font=f(110),fill=c);d.text(X(.36,.68),'ekose, L',font=f(110),fill=c)
al_=Image.new('L',im.size,0);da=ImageDraw.Draw(al_);da.polygon(pol,fill=255);cx,cy=X(.55,.14);da.ellipse((cx-40,cy-40,cx+40,cy+40),fill=0);im.putalpha(al_);im.save('tex/k6k.png');o.paste(im.convert('RGB').resize((320,565)),(1040,690));o.save('t5.jpg')
