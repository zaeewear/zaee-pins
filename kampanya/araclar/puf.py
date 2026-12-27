"""Puffer Mont: sisme harfler montun dolgusu gibi kabarik; mont ortada, altta yastik koseli iki kare."""
import sys
from ortak import *
D='u18/'
K={
'yanik-turuncu':dict(h=('01',.10,.90),r=('02',(.10,.02,.80)),d=('03',(.05,.30,.50)),t=('HEAT','WAVE'),s='BURNT ORANGE',bg=(250,196,168),c=(236,74,30)),
'cam-yesili':dict(h=('07',.08,.92),r=('13',(.06,.02,.88)),d=('10',(.10,.62,.60)),t=('EVER','GREEN'),s='PINE GREEN',bg=(190,224,200),c=(18,140,78)),
}
def puffy(t,w,c):
    """harfi sisir: mesafe donusumunden yukseklik, isikla golgele"""
    f=fit('Unbounded.ttf',t,w-60*S,[900]);b=f.getbbox(t,anchor='ls');h=int(-b[1]+b[3])+70*S
    m=Image.new('L',(w,h),0);ImageDraw.Draw(m).text((w/2,h-35*S-b[3]),t,font=f,fill=255,anchor='ms')
    M=np.asarray(m);M=cv2.GaussianBlur(cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17*S,17*S))),(0,0),5*S);M=np.clip((M.astype('f4')/255-.5)*12+.5,0,1)
    d=cv2.distanceTransform((M>.5).astype('u1'),cv2.DIST_L2,5);R=np.percentile(d[d>0],97);z=np.sqrt(np.clip(1-(1-np.clip(d/R,0,1))**2,0,1))*R*.95;z=cv2.GaussianBlur(z,(0,0),5*S)
    gx=cv2.Sobel(z,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(z,cv2.CV_32F,0,1,ksize=3)/8;n=np.dstack([-gx,-gy,np.ones_like(gx)]);n/=np.linalg.norm(n,axis=2,keepdims=True)
    L=np.array([-.45,-.65,.62]);L/=np.linalg.norm(L);df=np.clip((n@L),0,1);hv=L+[0,0,1];hv/=np.linalg.norm(hv);sp=np.clip(n@hv,0,1)
    C=np.array(c,'f4')/255*(.42+.78*df[...,None])+(sp**38*.55+sp**9*.10)[...,None]
    return np.clip(C,0,1).astype('f4'),M
def pillow(C,q,x,y,w,h):
    I,_=load(D,q[0],False);p=np.clip(comp.crop(I,*q[1],w,h),0,1);m=Image.new('L',(W,H),0);ImageDraw.Draw(m).rounded_rectangle((x,y,x+w,y+h),42*S,fill=255);o=Image.new('L',(W,H),0);ImageDraw.Draw(o).rounded_rectangle((x-7*S,y-7*S,x+w+7*S,y+h+7*S),49*S,fill=255)
    a=np.asarray(o,'f4')/255;C*=(1-.35*cv2.GaussianBlur(np.roll(a,10*S,0),(0,0),14*S))[...,None];C[:]=C*(1-a[...,None])+a[...,None]*.985;a=(np.asarray(m,'f4')/255)[y:y+h,x:x+w,None];C[y:y+h,x:x+w]=C[y:y+h,x:x+w]*(1-a)+a*p
def run(n):
    from motive import cut
    k=K[n];f,x0,x1=k['h'];I,M=load(D,f);ys=np.where(M.max(1)>.5)[0];top=ys[0]/M.shape[0];w=(x1-x0)*1.10;A=I.shape[1]/I.shape[0]
    i,m=cut(I,M,k['bg'],(x0-(w-x1+x0)/2,top-.205*w*A*H/W,w),W,H)
    yy,xx=np.mgrid[0:H,0:W].astype('f4');C=np.clip(np.array(k['bg'],'f4')/255*(1.12-.34*np.hypot((xx-W/2)/W,(yy-H*.4)/H))[...,None],0,1).astype('f4')
    y=92*S
    for t in k['t']:
        p,a=puffy(t,W-20*S,k['c']);h=p.shape[0];sh=np.zeros((H,W),'f4');sh[y:y+h,10*S:W-10*S]=a;C*=(1-.38*cv2.GaussianBlur(np.roll(sh,14*S,0),(0,0),14*S))[...,None]
        C[y:y+h,10*S:W-10*S]=C[y:y+h,10*S:W-10*S]*(1-a[...,None])+a[...,None]*p;y+=h-52*S
    ms=np.roll(m,14*S,0);ms[:14*S]=0;C*=(1-.34*cv2.GaussianBlur(ms,(0,0),24*S))[...,None];C=(C*(1-m[...,None])+i*m[...,None]).astype('f4')
    y=np.linspace(0,1,H)[:,None,None];C*=1-.5*np.clip((y-.88)/.12,0,1)
    pillow(C,k['r'],40*S,1000*S,220*S,266*S);pillow(C,k['d'],820*S,1000*S,220*S,266*S);F=txt.F
    def draw(im):
        text(im,lambda d:(txt.line(d,40*S,60*S,'PUFFER PREMIUM OVERSIZE MONT',F('Bold',17*S),2.6*S,'l'),txt.line(d,1040*S,60*S,k['s'],F('Bold',17*S),4*S,'r')),(30,26,26),0)
        text(im,lambda d:(txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),shadow=1.5,r=7)
    finish(C,f'puf-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
