"""Vegas Tasli Tisort: gotik baslik, kenari gogusteki baski gibi tas tas dizili."""
import sys
from ortak import *
D='u11/';HT=900*S
K={
'beyaz':dict(h=('00',(.04,.01,.88)),m=('04',(.12,.27,.76)),b=('02',(.16,.03,.70)),t='Desert Sun',s='WHITE'),
'antrasit':dict(h=('05',(.10,.02,.84)),m=('09',(.12,.27,.74)),b=('07',(.12,.03,.72)),t='City Lights',s='ANTHRACITE'),
'siyah':dict(h=('11',(.08,.02,.88)),m=('11',(.355,.335,.36)),b=('13',(.14,.02,.72)),t='Neon Nights',s='BLACK'),
}
def run(n):
    k=K[n];C=np.zeros((H,W,3),'f4')
    for q,x,y,w,h in((k['h'],0,0,W,HT),(k['m'],0,HT,W//2,H-HT),(k['b'],W//2,HT,W//2,H-HT)):
        I,_=load(D,q[0],False);C[y:y+h,x:x+w]=np.clip(comp.crop(I,*q[1],w,h),0,1)
    y=np.linspace(0,1,H)[:,None,None];C*=1-.5*np.clip((y-.9)/.1,0,1)
    f=fit('PirataOne.ttf',k['t'],W-110*S);m=Image.new('L',(W,H),0);ImageDraw.Draw(m).text((W/2,HT+34*S),k['t'],font=f,fill=255,anchor='ms')
    M=np.asarray(m);o=cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19*S,19*S)));sh=cv2.GaussianBlur(o.astype('f4')/255,(0,0),14*S);C*=(1-.55*sh)[...,None]
    for a,c in((o,(.07,.05,.06)),(M,(.70,.04,.10))): a=a.astype('f4')[...,None]/255;C=C*(1-a)+a*np.array(c,'f4')
    mid=cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9*S,9*S)))
    im=Image.fromarray((np.clip(C,0,1)*255).astype('u1'));d=ImageDraw.Draw(im);cs,_=cv2.findContours((mid>127).astype('u1'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
    for c in cs:
        c=c[:,0].astype('f4');L=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[c,c[:1]],axis=0).T))];q=max(3,round(L[-1]/(9.5*S)))
        for v in np.arange(q)*L[-1]/q:
            x,yy=c[min(np.searchsorted(L,v),len(c)-1)];r=2.9*S;d.ellipse((x-r,yy-r,x+r,yy+r),fill=(196,200,208));d.ellipse((x-r*.75,yy-r*.8,x+r*.25,yy+r*.2),fill=(255,255,255))
    C=np.asarray(im,'f4')/255;F=txt.F
    def draw(im):
        text(im,lambda d:(txt.line(d,40*S,60*S,'VEGAS TAŞLI',F('Bold',17*S),2.6*S,'l'),txt.line(d,40*S,84*S,'OVERSIZE TİŞÖRT',F('Bold',17*S),2.6*S,'l'),txt.line(d,1040*S,60*S,k['s'],F('Bold',17*S),4*S,'r')),shadow=1.6)
        text(im,lambda d:(txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),shadow=1.5,r=7)
    finish(C,f'vegas-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
