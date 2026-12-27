"""Sunset Valley Biyeli Tisort: 70'ler gun batimi; cizgili gunes, el yazisi baslik ve kuyrugu."""
import sys
from ortak import *
D='u29/'
K={
'beyaz':dict(h='00',b=('01',(.10,.02,.82)),t='Golden Hour',s='WHITE',bg=(28,52,96),sun=((255,206,110),(238,96,62)),ink=(255,240,214)),
'kobalt-mavi':dict(h='05',b=('06',(.08,.02,.84)),t='Endless Summer',s='COBALT BLUE',bg=(244,226,192),sun=((250,186,84),(226,84,58)),ink=(24,48,98)),
'bugday':dict(h='09',b=('10',(.08,.02,.80)),t='Last Inning',s='WHEAT',bg=(96,30,34),sun=((250,196,120),(216,92,66)),ink=(252,234,206)),
}
def run(n):
    from motive import cut
    k=K[n];I,M=load(D,k['h']);xs=np.where(M.max(0)>.5)[0]/M.shape[1];ys=np.where(M.max(1)>.5)[0]/M.shape[0];A=I.shape[1]/I.shape[0];w=(xs[-1]-xs[0])*1.24
    i,m=cut(I,M,k['bg'],((xs[0]+xs[-1])/2-w/2,ys[0]-.10*w*A*H/W,w),W,H)
    yy,xx=np.mgrid[0:H,0:W].astype('f4');C=np.empty((H,W,3),'f4');C[:]=np.array(k['bg'],'f4')/255
    R=470*S;cx,cy=W/2,520*S;d=np.hypot(xx-cx,yy-cy);t=np.clip((yy-cy+R)/(2*R),0,1);a,b=[np.array(c,'f4')/255 for c in k['sun']];sun=a*(1-t[...,None])+b*t[...,None]
    p=74*S;fr=((yy-cy)%p)/p;gap=np.where(yy>cy,np.clip((fr-(.10+.42*(yy-cy)/R))*p,0,1),1);al=(np.clip(R-d,0,1)*gap)[...,None];C=C*(1-al)+al*sun
    ms=np.roll(m,14*S,0);ms[:14*S]=0;C*=(1-.30*cv2.GaussianBlur(ms,(0,0),22*S))[...,None];C=C*(1-m[...,None])+i*m[...,None]
    y=np.linspace(0,1,H)[:,None,None];q=np.clip((y-.72)/.16,0,1);C=(C*(1-q)+q*np.array(k['bg'],'f4')/255).astype('f4')
    J,_=load(D,k['b'][0],False);r=122*S;px,py=W-r-44*S,300*S;L=np.zeros_like(C);L[py-r:py+r,px-r:px+r]=np.clip(comp.crop(J,*k['b'][1],2*r,2*r),0,1);dd=np.hypot(xx-px,yy-py);z=np.clip(r+6*S-dd,0,1)[...,None];C=C*(1-z)+z*.985;z=np.clip(r-dd,0,1)[...,None];C=(C*(1-z)+z*L).astype('f4');F=txt.F
    f=fit('Pacifico.ttf',k['t'],W-150*S);f=font('Pacifico.ttf',min(f.size,196*S));tw=f.getlength(k['t'])
    def draw(im):
        T=Image.new('L',(W,520*S),0);d=ImageDraw.Draw(T);d.text((W/2,280*S),k['t'],font=f,fill=255,anchor='ms')
        x0,x1=W/2-tw/2+60*S,W/2+tw/2;u=np.linspace(0,1,80);up=[(x0+(x1-x0)*v,(356-14*np.sin(v*3.1))*S) for v in u];dn=[(x0+(x1-x0)*v,(360+30*np.sin(v**.7*3.14)-14*np.sin(v*3.1))*S) for v in u[::-1]];d.polygon(up+dn,fill=255)
        T=T.rotate(5,resample=Image.BICUBIC,center=(W/2,280*S));m=Image.new('L',im.size,0);m.paste(T,(0,866*S));o=m.filter(ImageFilter.GaussianBlur(12*S)).point(lambda v:int(v*.4));im.paste(tuple(int(v*.4) for v in k['bg']),(0,0),o);im.paste(k['ink'],(0,0),m)
        text(im,lambda d:(txt.line(d,40*S,60*S,'SUNSET VALLEY OVERSIZE TİŞÖRT',F('Bold',17*S),2.6*S,'l'),txt.line(d,1040*S,60*S,k['s'],F('Bold',17*S),4*S,'r'),txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),k['ink'],0)
    finish(C,f'sunset-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
