"""Keten Baggy Pantolon: uc uzun serit basamak basamak; on, durus, arka."""
import sys
from ortak import *
D='u33/'
K={
'bugday':dict(a=('00',.24),b=('01',.24),c=('05',.24),t='Oat',s='WHEAT',bg=(236,228,210),ink=(92,74,48)),
'siyah':dict(a=('07',.24),b=('08',.24),c=('12',.24),t='Coal',s='BLACK',bg=(214,212,208),ink=(24,24,26)),
'beyaz':dict(a=('13',.24),b=('14',.22),c=('19',.24),t='Shell',s='WHITE',bg=(210,216,222),ink=(56,66,80)),
'kobalt-mavi':dict(a=('21',.24),b=('22',.24),c=('27',.24),t='Harbor',s='COBALT BLUE',bg=(212,218,234),ink=(36,42,92)),
'haki-yesil':dict(a=('31',.24),b=('32',.24),c=('35',.24),t='Olive',s='KHAKI GREEN',bg=(220,224,210),ink=(62,70,48)),
'koyu-kahverengi':dict(a=('37',.24),b=('38',.24),c=('40',.24),t='Walnut',s='DARK BROWN',bg=(230,218,206),ink=(84,58,42)),
}
def run(n):
    k=K[n];C=np.empty((H,W,3),'f4');C[:]=np.array(k['bg'],'f4')/255;w,h=320,880
    for q,x,y in((k['a'],40,376),(k['b'],380,226),(k['c'],720,96)):
        I,_=load(D,q[0],False);A=I.shape[1]/I.shape[0];hh=min(.90,880/320*.50*A);cw=hh/(880/320*A);C[y*S:(y+h)*S,x*S:(x+w)*S]=np.clip(comp.crop(I,.5-cw/2,.03,cw,w*S,h*S),0,1)
    F=txt.F;f=font('Bricolage.ttf',164*S,[96,800,75]);lw=f.getlength(k['t']);f=font('Bricolage.ttf',164*S*min(1,640*S/lw),[96,800,75])
    def draw(im):
        text(im,lambda d:(d.text((W-36*S,1252*S),k['t'],font=f,fill=255,anchor='rs'),txt.line(d,40*S,64*S,'KETEN BAGGY PANTOLON',F('SemiBold',16*S),3*S,'l'),txt.line(d,1040*S,64*S,k['s'],F('SemiBold',16*S),4*S,'r'),txt.line(d,40*S,1316*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1040*S,1316*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),k['ink'],0)
    finish(C,f'merdiven-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
