"""Fitilli Atlet: fitil cizgileri gibi dikey kurgu; solda boy, sagda kumas ve ikinci aci, baslik dikey."""
import sys
from ortak import *
AX=[96,800,75];D='u17/';LW=660*S
K={
'beyaz':dict(h=('00',(.19,.0,.52)),m=('01',(.30,.30,.34)),b=('02',(.10,.05,.86)),t='PURE LINE',s='WHITE',c=(214,208,204)),
'lacivert':dict(h=('04',(.21,.0,.50)),m=('05',(.10,.56,.62)),b=('05',(.30,.05,.62)),t='DEEP LINE',s='NAVY',c=(24,40,92)),
'tas':dict(h=('06',(.21,.0,.50)),m=('07',(.10,.56,.62)),b=('08',(.22,.08,.66)),t='STONE LINE',s='STONE',c=(188,186,176)),
'bej':dict(h=('15',(.18,.0,.52)),m=('15',(.36,.30,.28)),b=('16',(.24,.03,.54)),t='SAND LINE',s='BEIGE',c=(206,190,168)),
'gri':dict(h=('17',(.18,.0,.52)),m=('17',(.36,.30,.28)),b=('18',(.24,.03,.54)),t='FOG LINE',s='GREY',c=(150,152,172)),
'fume':dict(h=('19',(.20,.0,.52)),m=('20',(.20,.48,.50)),b=('21',(.18,.02,.68)),t='SMOKE LINE',s='SMOKE',c=(74,64,64)),
'siyah':dict(h=('10',(.21,.0,.53)),m=('11',(.30,.45,.50)),b=('12',(.18,.0,.66)),t='DARK LINE',s='BLACK',c=(44,38,38)),
}
def run(n):
    k=K[n];C=np.empty((H,W,3),'f4');C[:]=np.array(k['c'],'f4')/255;x=LW+92*S;hh=690*S
    for q,X,y,w,h in((k['h'],0,0,LW,H),(k['m'],x,0,W-x,H-hh),(k['b'],x,H-hh,W-x,hh)):
        I,_=load(D,q[0],False);C[y:y+h,X:X+w]=np.clip(comp.crop(I,*q[1],w,h),0,1)
    y=np.linspace(0,1,H)[:,None,None];C*=1-.5*np.clip((y-.9)/.1,0,1)
    ink=(34,32,32) if sum(k['c'])>380 else (248,246,242);F=txt.F
    def draw(im):
        f=font('Bricolage.ttf',92*S,AX);L=Image.new('L',(1140*S,92*S),0);d=ImageDraw.Draw(L)
        g=(1130*S-f.getlength(k['t']))/(len(k['t'])-1);xx=0
        for c in k['t']: d.text((xx,80*S),c,font=f,fill=255,anchor='ls');xx+=f.getlength(c)+g
        L=L.rotate(90,expand=True);m=Image.new('L',im.size,0);m.paste(L,(LW,56*S));im.paste(ink,(0,0),m)
        text(im,lambda d:(txt.line(d,40*S,60*S,'FİTİLLİ ATLET',F('Bold',17*S),2.8*S,'l'),txt.line(d,1040*S,60*S,k['s'],F('Bold',17*S),4*S,'r'),txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),shadow=1.4,r=7)
    finish(C,f'atlet-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
