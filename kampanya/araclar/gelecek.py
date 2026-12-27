"""Parcali From The Future: capraz dilimler (on / arka), tarama cizgili baslik."""
import sys
from ortak import *
D='u27/'
K={
'kobalt-mavi':dict(h=('00',(.04,.0,.84)),b=('01',(.20,.03,.62)),y=('03',(.20,.02,.62)),t='NEXT ERA',s='COBALT BLUE',c=(190,214,255)),
'siyah':dict(h=('05',(.08,.0,.84)),b=('06',(.16,.02,.72)),y=('08',(.22,.02,.66)),t='ZERO HOUR',s='BLACK',c=(250,250,250)),
'beyaz':dict(h=('10',(.08,.0,.86)),b=('11',(.16,.02,.72)),y=('14',(.20,.02,.70)),t='NEW WAVE',s='WHITE',c=(250,250,250)),
'gumus-gri':dict(h=('18',(.06,.0,.88)),b=('19',(.12,.02,.72)),y=('21',(.18,.02,.74)),t='SILVER AGE',s='SILVER GREY',c=(236,246,248)),
}
def run(n):
    k=K[n];yy,xx=np.mgrid[0:H,0:W].astype('f4');C=np.zeros((H,W,3),'f4');sl=.16
    def part(q,x,y,w,h):
        I,_=load(D,q[0],False);L=np.zeros((H,W,3),'f4');L[y:y+h,x:x+w]=np.clip(comp.crop(I,*q[1],w,h),0,1);return L
    e=xx-(700*S-(yy-H/2)*sl);v=yy-(600*S-(xx-W)*-.0-(xx-870*S)*sl)
    Hh=part(k['h'],0,0,820*S,H);B=part(k['b'],580*S,0,500*S,680*S);Y=part(k['y'],560*S,560*S,520*S,790*S);g=4*S
    a=np.clip(-e-g,0,1)[...,None];r=np.clip(e-g,0,1)[...,None];u=np.clip(-v-g,0,1)[...,None];dn=np.clip(v-g,0,1)[...,None]
    C[:]=.98;C=C*(1-a)+a*Hh;C=C*(1-r*u)+r*u*B;C=C*(1-r*dn)+r*dn*Y
    f=fit('Michroma-Regular.ttf',k['t'],W-84*S);m=Image.new('L',(W,H),0);ImageDraw.Draw(m).text((W/2,1176*S),k['t'],font=f,fill=255,anchor='ms');M=cv2.dilate(np.asarray(m),np.ones((5*S,5*S))).astype('f4')/255
    ys=np.where(M.max(1)>0)[0];t=(yy-ys[0])/(ys[-1]-ys[0]);p=15*S;fr=((yy-ys[0])%p)/p;cut=np.where(t>.38,np.clip((fr-(t-.38)*.62)*p,0,1),1);sh=cv2.GaussianBlur(M,(0,0),26*S)
    y=np.linspace(0,1,H)[:,None,None];C*=1-.62*np.clip((y-.66)/.2,0,1);C*=(1-.35*sh)[...,None];a=(M*cut)[...,None];C=C*(1-a)+a*np.array(k['c'],'f4')/255;F=txt.F
    def draw(im):
        text(im,lambda d:(txt.line(d,40*S,60*S,'PARÇALI OVERSIZE TİŞÖRT',F('Bold',17*S),2.6*S,'l'),txt.line(d,1040*S,60*S,k['s'],F('Bold',17*S),4*S,'r'),txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,540*S,1318*S,'FROM THE FUTURE',F('Medium',16*S),5*S,'c'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),shadow=1.4,r=7)
    finish(C.astype('f4'),f'gelecek-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
