"""Desenli Oversize Premium Triko: dergi sayfasi; solda orgu dokusu ve serif baslik, sagda boydan kare."""
import sys
from ortak import *
D='u6/';LW=372*S
K={
'siyah':dict(h=('00',.135),a=('00',(.45,.42,.26)),b=('02',(.40,.44,.36)),t=('Night','Flight'),s='BLACK',bg=(196,194,190),cell=(30,30,32)),
'antrasit':dict(h=('03',.20),a=('06',(.14,.12,.74)),b=('07',(.32,.36,.36)),t=('Storm','Grey'),s='ANTHRACITE',bg=None,cell=(66,70,76)),
'bordo':dict(h=('09',.135),a=('09',(.42,.43,.34)),b=('09',(.20,.38,.30)),t=('Deep','Wine'),s='BURGUNDY',bg=(214,196,188),cell=(88,20,30)),
'gece-mavi':dict(h=('10',.135),a=('10',(.42,.43,.34)),b=('10',(.18,.38,.30)),t=('Midnight','Tide'),s='NIGHT BLUE',bg=(186,196,210),cell=(20,26,48)),
}
def run(n):
    k=K[n];C=np.zeros((H,W,3),'f4');f,x0=k['h'];rw=W-LW;I,M=load(D,f,k['bg'] is not None);A=I.shape[1]/I.shape[0];w=rw/H/A
    i=np.clip(comp.crop(I,x0,0,w,rw,H),0,1)
    C[:,LW:]=tint(i,np.clip(comp.crop(M,x0,0,w,rw,H),0,1),k['bg']) if k['bg'] else i
    a0,a1=500*S,850*S
    for q,y0,y1 in((k['a'],0,a0),(k['b'],a1,H)): J,_=load(D,q[0],False);C[y0:y1,:LW]=np.clip(comp.crop(J,*q[1],LW,y1-y0),0,1)
    C[a0:a1,:LW]=np.array(k['cell'],'f4')/255
    y=np.linspace(0,1,H)[:,None,None];C*=1-.5*np.clip((y-.9)/.1,0,1)
    def draw(im):
        F=txt.F;ff=min((fit('BodoniModa.ttf',t,LW-72*S,[28,500]) for t in k['t']),key=lambda f:f.size);ff=font('BodoniModa.ttf',min(ff.size,96*S),[28,500])
        def T(d):
            y=a0+64*S;txt.line(d,36*S,y,k['s'],F('Medium',14*S),4*S,'l')
            d.text((34*S,a0+150*S),k['t'][0],font=ff,fill=255,anchor='ls');d.text((34*S,a0+150*S+ff.size*.98),k['t'][1],font=ff,fill=255,anchor='ls')
            for j,t in enumerate(('DESENLİ OVERSIZE','PREMIUM TRİKO')): txt.line(d,36*S,a1-(42-19*j)*S,t,F('Medium',12.5*S),2.4*S,'l')
        text(im,T,(244,240,234),0)
        text(im,lambda d:(txt.line(d,36*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),shadow=1.4,r=7)
    finish(C,f'triko-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
