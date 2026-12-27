# 07 ZAEETOWN: graffiti throw-up. kullanım: GEN=3000 YUK=4500 town.py cikti.jpg
from lib import *
K=N/2000
def puff(c,w,h,soft,cut=()):
    """bowlby iskeletinden şişirilmiş, yumuşatılmış harf"""
    g=cv2.resize(glyph(c,'bowlby-one',900),(w,h),interpolation=cv2.INTER_AREA);g=np.pad(g,180);b=gf((g>127).astype('f4'),soft);return aa((b-.40)*soft*2.2)
def main(out):
    sp=noise(700*K,3,4);im=bg('#C9EE3F')*(1+.02*noise(5*K,1,2)+.015*sp)[...,None]
    L=[('Z',500,960,95,740,7,30,.05),('A',520,1010,480,620,-6,28,-.05),('E',440,950,905,740,6,27,.05),('E',480,1060,1270,570,-7,28,-.05)]
    ms=[]
    for c,w,h,x,y,rot,soft,bend in L:
        g=puff(c,int(w*K),int(h*K),soft*K);hh,ww=g.shape;c0=np.zeros((M,N),'f4');A=cv2.getRotationMatrix2D((ww/2,hh/2),rot,1);A[0,2]+=x*K+w*K/2-ww/2;A[1,2]+=y*K+h*K/2-hh/2
        m=cv2.warpAffine(g.astype('f4'),A,(N,M));yy=(Y/K-y-h/2)/h;xx=(X/K-x-w/2)/w
        m=remap(m,X+bend*w*K*np.sin(yy*4.2),Y+.05*h*K*np.sin(xx*3.6+x)-0*X);ms.append(m)
    U=np.maximum.reduce(ms);dU=sdf(U)/K
    # arkada sprey bulutu
    cl=np.zeros((M,N),'f4');r=rng(5)
    for _ in range(26):
        cx,cy,s=r.uniform(180,1820),r.uniform(520,1720),r.uniform(150,330);cl=np.maximum(cl,np.exp(-((X/K-cx)**2+(Y/K-cy)**2)/(2*s*s*.45)))
    dots=np.zeros((M,N),'u1')
    for _ in range(5200):
        a=r.uniform(0,6.28);q=abs(r.normal(0,1));cx=1000+np.cos(a)*(620+q*300);cy=1130+np.sin(a)*(560+q*330);cv2.circle(dots,(int(cx*K*16),int(cy*K*16)),int(r.exponential(2.6)*K*16)+8,int(r.uniform(90,255)),-1,cv2.LINE_AA,4)
    grain=np.clip((cl*1.55-.42)*1.0+noise(2*K,7,1)*.16*(cl<.93),0,1);im=mix(im,'#FFFFFF',np.clip(grain,0,1));im=mix(im,'#FFFFFF',dots/255.*.9)
    # blok gölge: 45 derece uzatma
    ext=U.copy();dep=int(105*K);st=max(1,int(3*K));o=aa((dU+30)*K)
    base=(o*255).astype('u1');E=base.copy()
    n=dep;k=np.zeros((n+1,n+1),'u1');np.fill_diagonal(k,1);E=cv2.dilate(base,k,anchor=(n,n));E=E/255.
    dE=sdf(E)/K
    im=mix(im,'#FFFFFF',aa((dE+40)*K));im=mix(im,'#2A0716',aa((dE+13)*K));tone=.86+.20*np.clip((Y/K-600)/1200,0,1)
    im=mix(im,np.clip(hx('#FF4B33')*tone[...,None],0,1),aa((dE)*K))
    ln=((np.sin((X-Y)/K/13)>.82)&(dE>0))*1.;im=mix(im,'#C21E1E',gf(ln.astype('f4'),.6)*aa(dE*K)*.75)
    im=mix(im,'#2A0716',aa((dU+30)*K))
    for i in(3,2,1,0):
        m=ms[i];d=sdf(m)/K;c,w,h,x,y,rot,_,_=L[i];im=mix(im,'#2A0716',aa((d+24)*K))
        t=np.clip((Y/K-y)/h+.10*np.sin(X/K/120+i),0,1)[...,None];A,B,D=hx('#FFFDF4'),hx('#FFE1EC'),hx('#FF7DB6');fill=np.where(t<.5,A+(B-A)*t*2,B+(D-B)*(t*2-1))
        spray=noise(2.2*K,20+i,1)*.05*np.clip(1-np.abs(t[...,0]-.5)*2,0,1);fill=np.clip(fill+spray[...,None],0,1)
        l,_=light(gf(np.clip(d,0,90),16*K)*K,-40,48);sh=np.clip(1-l/.74,0,1)[...,None];fill=fill*(1-sh)+hx('#FF5FA2')*sh;hi=np.clip(l/.74-1,0,1)[...,None];fill=fill+hi*.5
        q=rng(30+i)                                       # kabarcıklar
        bub=np.zeros((M,N),'u1')
        for _ in range(0):
            bx,by,br=x+q.uniform(.1,.9)*w,y+h*(1-abs(q.normal(0,.22))),q.uniform(8,26);cv2.circle(bub,(int(bx*K*16),int(by*K*16)),int(br*K*16),255,-1,cv2.LINE_AA,4)
        fill=mix(fill,'#FFFFFF',bub/255.*.55);im=mix(im,np.clip(fill,0,1),aa(d*K))
        im=mix(im,'#FFFFFF',aa((d-16)*K)*aa((27-d)*K)*aa((np.roll(d,(int(16*K),int(16*K)),(0,1))*-1+24)*K)*np.clip(t[...,0]*2-.7,0,1)*.95)  # iç ışık çizgisi
        gl=np.zeros((M,N),'u1');gx,gy=x+w*.24,y+h*.12
        hl=cv2.GaussianBlur((aa((np.roll(d,(int(-34*K),int(-34*K)),(0,1))*0+d-34)*K)).astype('f4'),(0,0),1)
        for a,b,s in((0,0,1.),(62,-20,.5)):cv2.ellipse(gl,(int((gx+a)*K*16),int((gy+b)*K*16)),(int(17*s*K*16),int(44*s*K*16)),35,0,360,255,-1,cv2.LINE_AA,4)
        im=mix(im,'#FFFFFF',gl/255.*hl)
    # TOWN: marker el yazısı
    s=T('town','sedgwick-ave-display',300*K,1850*K,1660*K,2330*K,None,rot=7);u=np.zeros((M,N),'u1');blade(u,[(260*K,2460*K),(800*K,2330*K),(1250*K,2390*K),(1800*K,2190*K)],52*K,.3,.5);s=np.maximum(s,u/255.);ds=sdf(s)/K+7
    dry=np.clip(1.25-.5*np.clip(noise(5*K,50,1)*np.clip(noise(260*K,51,2),0,2),0,2),0,1);im=mix(im,'#2A0716',aa(ds*K)*dry)
    im=cv2.resize(np.clip(im,0,1).astype('f4'),(2000,3000),interpolation=cv2.INTER_AREA);im+=rng(9).normal(0,.007,(3000,2000,1));Image.fromarray((np.clip(im,0,1)*255).astype('u1')).save(out,quality=93)
main(sys.argv[1])
