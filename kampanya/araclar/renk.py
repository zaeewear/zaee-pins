import sys,numpy as np,cv2,comp
from PIL import Image
import txt
K={
'siyah':dict(wall=(166,161,154),tgt=(11.5,.4,.6),alim=9,cmax=14,lw=30,lc=42,mix=(.6,.6),
  p=[('04',(.17,.10,.50),0),('06',(.02,.085,1.02),0),('01',(.18,.13,.62),1),
     [('03',(-.055,0,1.12)),('02',(-.063,0,1.12)),('07',(-.055,0,1.12))],
     ('05',(.27,.548,.50),0),('00',(-.03,.085,1.02),0),('01',(.26,.56,.40),1)],
  t=('QUIET TAILORING','DEEP BLACK',204)),
'gece-mavi':dict(wall=(156,160,166),tgt=(16.5,2.5,-13.5),alim=11,cmax=34,lw=38,lc=52,mix=(.75,.6),
  p=[('23',(.18,.095,.50),0),('17',(-.05,.085,1.02),0),('22',(.36,.06,.46),1),
     [('20',(-.055,0,1.12)),('18',(-.063,0,1.12)),('21',(-.02,0,1.12))],
     ('19',(.03,.07,.76),1),('23',(.0,.107,1.0),0),('22',(.10,.50,.42),1)],
  t=('SOFT STRUCTURE','MIDNIGHT NAVY',212)),
}
def run(n):
    k=K[n];comp.WALL=np.array(k['wall'],'f4')/255;comp.TGT=np.array(k['tgt'])
    def trouser(i,m,close=False):
        lab=cv2.cvtColor(np.clip(i,0,1).astype('f4'),cv2.COLOR_RGB2LAB);b=cv2.GaussianBlur(lab,(0,0),3)
        L,a,B=b[...,0],b[...,1],b[...,2];lim=k['lc'] if close else k['lw']
        t=np.clip((lim-L)/6,0,1)*np.clip((k['alim']-a)/3,0,1)*np.clip((k['cmax']-np.hypot(a,B))/4,0,1)*(m>.5)
        if n=='gece-mavi': t=t*np.clip((2-B)/3,0,1)
        t=cv2.morphologyEx(t.astype('f4'),cv2.MORPH_OPEN,np.ones((9,9)));t=cv2.morphologyEx(t,cv2.MORPH_CLOSE,np.ones((21,21)))
        c,lb,st,_=cv2.connectedComponentsWithStats((t>.35).astype('u1'))
        if c>1:
            big=st[1:,4].max();keep=np.isin(lb,[q for q in range(1,c) if st[q,4]>.12*big]).astype('f4');t=t*cv2.dilate(keep,np.ones((5,5)))
        return cv2.GaussianBlur(t,(0,0),2)*m*np.clip((lim+16-lab[...,0])/10,0,1),lab
    comp.trouser=trouser
    CW,CH=720,900;C=np.zeros((2700,2160,3),'f4');p=k['p']
    for j,(r,c) in zip((0,1,2,4,5,6),((0,0),(0,1),(0,2),(2,0),(2,1),(2,2))):
        f,b,close=p[j];C[r*CH:r*CH+CH,c*CW:c*CW+CW]=comp.studio(f,b,mix=k['mix'][close],moire=bool(close),con=1.1 if close else 1)[0]
    ov=120;row=np.zeros((CH,2160,3),'f4');wt=np.zeros((CH,2160,1),'f4')
    for c,(f,(x0,y0,w)) in enumerate(p[3]):
        ex=ov/2/CW*w;i,_=comp.studio(f,(x0-ex,y0,w+2*ex),CW+ov,CH,mix=k['mix'][0])
        r=np.ones(CW+ov,'f4');q=np.linspace(0,1,ov);q=q*q*(3-2*q)
        if c>0:r[:ov]=q
        if c<2:r[-ov:]=1-q
        a=c*CW-ov//2;s=max(0,-a);e=min(CW+ov,2160-a)
        row[:,a+s:a+e]+=i[:,s:e]*r[None,s:e,None];wt[:,a+s:a+e]+=r[None,s:e,None]
    C[CH:2*CH]=row/wt;C=comp.sharpen(C);C=C+.018*np.sin((C-.5)*2*np.pi)
    g=cv2.GaussianBlur(np.random.default_rng(7).normal(0,1,C.shape[:2]).astype('f4'),(0,0),.9)
    C=np.clip(C+g[...,None]*.011,0,1)
    Image.fromarray((C*255+.5).astype('u1')).save(f'base_{n}.png')
    txt.make(f'base_{n}.png','fin_'+n,k['t'][0],k['t'][1],'BAGGY KUMAŞ PANTOLON','S  M  L  XL  XXL',size=k['t'][2])
for n in sys.argv[1:]: run(n)
