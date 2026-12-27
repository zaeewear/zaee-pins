"""HRS Tasli Tisort: 70'ler harfleri, icleri tisorttaki gibi sira sira tasla dolu."""
import sys
from ortak import *
D='u26/';HT=880*S
K={
'siyah':dict(h=('01',(.0,.01,1.0)),b=('00',(.10,.02,.80)),m=('01',(.36,.33,.32)),t='After Party',s='BLACK',base=(26,26,30),lo=(150,152,164)),
'beyaz':dict(h=('04',(.0,.0,1.0)),b=('03',(.12,.02,.78)),m=('07',(.38,.38,.44)),t='Disco Dust',s='WHITE',base=(52,52,60),lo=(176,180,194)),
}
def run(n):
    k=K[n];C=np.zeros((H,W,3),'f4')
    for q,x,y,w,h in((k['h'],0,0,W,HT),(k['m'],0,HT,W//2,H-HT),(k['b'],W//2,HT,W//2,H-HT)):
        I,_=load(D,q[0],False);C[y:y+h,x:x+w]=np.clip(comp.crop(I,*q[1],w,h),0,1)
    y=np.linspace(0,1,H)[:,None,None];C*=1-.5*np.clip((y-.9)/.1,0,1)
    f=fit('Shrikhand.ttf',k['t'],W-96*S);m=Image.new('L',(W,H),0);ImageDraw.Draw(m).text((W/2,HT+66*S),k['t'],font=f,fill=255,anchor='ms');M=np.asarray(m);o=cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13*S,13*S))).astype('f4')/255
    C*=(1-.6*cv2.GaussianBlur(o,(0,0),16*S))[...,None];C=C*(1-o[...,None])+o[...,None]*np.array(k['base'],'f4')/255;im=Image.fromarray((np.clip(C,0,1)*255).astype('u1'));d=ImageDraw.Draw(im);R=np.random.default_rng(3);g=8.4*S;r=3.6*S;dt=cv2.distanceTransform((M>127).astype('u1'),cv2.DIST_L2,5);spark=[]
    for j in range(int(H/g/.87)):
        for i in range(int(W/g)+1):
            x,yy=(i+.5*(j%2))*g,j*g*.87
            if yy>=H or x>=W or dt[int(yy),int(x)]<r*.7: continue
            v=R.random()**1.6;c=tuple(int(a+(255-a)*v) for a in k['lo']);d.ellipse((x-r,yy-r,x+r,yy+r),fill=c);d.polygon([(x-r*.5,yy),(x,yy-r*.6),(x+r*.4,yy-r*.1),(x,yy+r*.4)],fill=tuple(min(255,q+45) for q in c))
            if v>.985: spark.append((x,yy))
    for x,yy in spark[:26]:
        L=R.uniform(12,26)*S
        for a,b in((L,1.3*S),(1.3*S,L)): d.polygon([(x-a,yy),(x,yy-b),(x+a,yy),(x,yy+b)],fill=(255,255,255))
    C=np.asarray(im,'f4')/255;F=txt.F
    def draw(im):
        text(im,lambda d:(txt.line(d,40*S,60*S,'HRS TAŞLI OVERSIZE PREMIUM TİŞÖRT',F('Bold',17*S),2.6*S,'l'),txt.line(d,1040*S,60*S,k['s'],F('Bold',17*S),4*S,'r')),shadow=1.6)
        text(im,lambda d:(txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),shadow=1.5,r=7)
    finish(C,f'disko-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
