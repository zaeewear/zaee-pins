"""Migrants Nakisli Tisort: goc eden turna; gokyuzu, gotik baslik ve kemerli pencerede on yuz."""
import sys
from ortak import *
D='u20/'
K={
'beyaz':dict(h='01',f=('00',(.22,.02,.62)),m=('01',(.30,.29,.40)),t='Homeward',s='WHITE',g=((78,112,150),(214,186,164))),
'siyah':dict(h='05',f=('04',(.16,.02,.72)),m=('05',(.26,.28,.46)),t='Northbound',s='BLACK',g=((150,164,178),(232,206,176))),
}
def arch(C,q,x,y,w,h):
    I,_=load(D,q[0],False);p=np.clip(comp.crop(I,*q[1],w,h),0,1)
    def mk(e):
        m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);X,Y,ww=x-e,y-e*1.3,w+2*e;a=Image.new('L',(W,H),0);ImageDraw.Draw(a).ellipse((X,Y,X+2*ww,Y+2*ww),fill=255);b=Image.new('L',(W,H),0);ImageDraw.Draw(b).ellipse((X-ww,Y,X+ww,Y+2*ww),fill=255)
        t=np.minimum(np.asarray(a),np.asarray(b)).copy();k=int(Y+ww);t[k:]=0;t[k:int(y+h+e),int(X):int(X+ww)]=255;return t.astype('f4')/255
    o=mk(6*S);C*=(1-.4*cv2.GaussianBlur(np.roll(o,10*S,0),(0,0),14*S))[...,None];C[:]=C*(1-o[...,None])+o[...,None]*.985;a=mk(0)[y:y+h,x:x+w,None];C[y:y+h,x:x+w]=C[y:y+h,x:x+w]*(1-a)+a*p
def run(n):
    from motive import cut
    k=K[n];I,M=load(D,k['h']);xs=np.where(M.max(0)>.5)[0]/M.shape[1];ys=np.where(M.max(1)>.5)[0]/M.shape[0];A=I.shape[1]/I.shape[0];w=(xs[-1]-xs[0])*1.16
    y=np.linspace(0,1,H)[:,None,None];a,b=[np.array(c,'f4')/255 for c in k['g']];C=np.broadcast_to(a*(1-y)+b*y,(H,W,3)).astype('f4').copy()
    z=sum(cv2.resize(np.random.default_rng(q).normal(0,1,(6*2**q,4*2**q)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)*.55**q for q in range(6));z=np.clip((z-.35)/2.2,0,1);C=C*(1-.55*z[...,None])+.55*z[...,None]*np.array([.98,.96,.94],'f4')
    f=fit('PirataOne.ttf',k['t'],W-76*S);f=font('PirataOne.ttf',min(f.size,300*S));m=Image.new('L',(W,H),0);ImageDraw.Draw(m).text((W/2,304*S),k['t'],font=f,fill=255,anchor='ms');t=np.asarray(m,'f4')[...,None]/255;C=C*(1-t)+t*np.array([.99,.98,.96],'f4')
    i,mm=cut(I,M,(170,170,175),((xs[0]+xs[-1])/2-w/2,ys[0]-.222*w*A*H/W,w),W,H)
    ms=np.roll(mm,14*S,0);ms[:14*S]=0;C*=(1-.32*cv2.GaussianBlur(ms,(0,0),24*S))[...,None];C=(C*(1-mm[...,None])+i*mm[...,None]).astype('f4');C*=1-.5*np.clip((y-.88)/.12,0,1)
    arch(C,k['f'],44*S,948*S,214*S,310*S);arch(C,k['m'],W-(44+214)*S,948*S,214*S,310*S);F=txt.F
    def draw(im):
        text(im,lambda d:(txt.line(d,40*S,60*S,'MIGRANTS NAKIŞLI OVERSIZE TİŞÖRT',F('Bold',17*S),2.6*S,'l'),txt.line(d,1040*S,60*S,k['s'],F('Bold',17*S),4*S,'r'),txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),shadow=1.2,r=7)
    finish(C,f'turna-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
