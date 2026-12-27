"""HRDSTQG Tisort: forma gibi egik, konturlu yazi satirlari ust uste; tek satir dolu."""
import sys
from ortak import *
D='u22/'
K={
'fume':dict(h='00',b=('01',(.10,.02,.80)),t='ALL IN',s='SMOKE',bg=(236,206,206),c=(222,70,96)),
'beyaz':dict(h='06',b=('07',(.14,.02,.74)),t='NO SLEEP',s='WHITE',bg=(44,46,50),c=(240,240,236)),
'kobalt-mavi':dict(h='11',b=('12',(.10,.02,.78)),t='GAME DAY',s='COBALT BLUE',bg=(206,212,232),c=(40,50,112)),
}
def run(n):
    from motive import cut
    k=K[n];bg=np.array(k['bg'],'f4')/255;col=np.array(k['c'],'f4')/255;C=np.empty((H,W,3),'f4');C[:]=bg
    f=fit('BigShouldersDisplay.ttf',k['t'],W-150*S,[900]);b=f.getbbox(k['t'],anchor='ls');cap=-b[1];rh=205*S;T=Image.new('L',(W,int(cap+40*S)),0);ImageDraw.Draw(T).text((W/2,cap+20*S),k['t'],font=f,fill=255,anchor='ms');T=T.resize((W,int((cap+40*S)*(rh-34*S)/cap)),Image.LANCZOS)
    for j in range(6):
        y=88*S+j*rh;L=np.zeros((H,W),'u1');t=np.asarray(T);e=min(H,y+t.shape[0]);L[y:e]=t[:e-y];M=np.array([[1,-.20,.20*(y+t.shape[0]/2)],[0,1,0]],'f4');L=cv2.warpAffine(L,M,(W,H),flags=cv2.INTER_CUBIC)
        o=cv2.dilate(L,np.ones((3,3)),iterations=2*S)-cv2.erode(L,np.ones((3,3)),iterations=S//2);a=((L if j==0 else o).astype('f4')/255*(1 if j==0 else .75))[...,None];C=C*(1-a)+a*col
    I,M=load(D,k['h']);xs=np.where(M.max(0)>.5)[0]/M.shape[1];ys=np.where(M.max(1)>.5)[0]/M.shape[0];A=I.shape[1]/I.shape[0];w=(xs[-1]-xs[0])*1.22;i,m=cut(I,M,k['bg'],((xs[0]+xs[-1])/2-w/2,ys[0]-.215*w*A*H/W,w),W,H)
    ms=np.roll(m,14*S,0);ms[:14*S]=0;C*=(1-.32*cv2.GaussianBlur(ms,(0,0),24*S))[...,None];C=C*(1-m[...,None])+i*m[...,None];y=np.linspace(0,1,H)[:,None,None];C=(C*(1-.55*np.clip((y-.86)/.14,0,1))).astype('f4')
    J,_=load(D,k['b'][0],False);x,y,w,h=824*S,968*S,216*S,280*S;e=6*S;C[y-e:y+h+e,x-e:x+w+e]=col if n!='beyaz' else .97;C[y:y+h,x:x+w]=np.clip(comp.crop(J,*k['b'][1],w,h),0,1);F=txt.F;ink=(30,28,30) if sum(k['bg'])>380 else (248,246,242)
    def draw(im):
        text(im,lambda d:(txt.line(d,40*S,60*S,'HRDSTQG OVERSIZE TİŞÖRT',F('Bold',17*S),2.6*S,'l'),txt.line(d,1040*S,60*S,k['s'],F('Bold',17*S),4*S,'r')),ink,0)
        text(im,lambda d:(txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),shadow=1.4,r=7)
    finish(C,f'tribun-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
