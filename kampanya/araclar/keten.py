"""Oversize Keten Gomlek: bol bosluklu sade sayfa, zemin kagit dokusu yerine kumasin acik tonu."""
import sys
from ortak import *
D='u32/'
K={
'beyaz':dict(h=('00',(.08,.02,.84)),m=('03',(.42,.42,.50)),b=('06',(.10,.02,.80)),t='Salt',s='WHITE',bg=(232,234,232),ink=(40,48,58)),
'siyah':dict(h=('10',(.08,.02,.84)),m=('09',(.42,.42,.50)),b=('11',(.10,.02,.80)),t='Ink',s='BLACK',bg=(222,216,208),ink=(28,26,26)),
'kobalt-mavi':dict(h=('16',(.08,.02,.84)),m=('19',(.47,.42,.52)),b=('22',(.10,.02,.80)),t='Aegean',s='COBALT BLUE',bg=(220,226,238),ink=(26,44,102)),
'bugday':dict(h=('24',(.08,.02,.84)),m=('26',(.44,.42,.50)),b=('31',(.10,.02,.80)),t='Dune',s='WHEAT',bg=(238,230,214),ink=(88,70,44)),
'baby-blue':dict(h=('32',(.10,.02,.76)),m=('35',(.20,.40,.60)),b=('34',(.06,.02,.80)),t='Breeze',s='BABY BLUE',bg=(218,230,242),ink=(34,72,120)),
'koyu-kahverengi':dict(h=('37',(.08,.02,.84)),m=('40',(.38,.40,.30)),b=('40',(.10,.02,.80)),t='Cocoa',s='DARK BROWN',bg=(234,222,212),ink=(74,42,34)),
'pembe':dict(h=('43',(.08,.02,.84)),m=('45',(.44,.42,.50)),b=('47',(.10,.02,.80)),t='Blush',s='PINK',bg=(246,226,230),ink=(146,60,86)),
'bordo':dict(h=('51',(.08,.02,.84)),m=('55',(.10,.30,.60)),b=('54',(.10,.02,.80)),t='Fig',s='BURGUNDY',bg=(238,220,220),ink=(104,20,36)),
}
def run(n):
    k=K[n];C=np.empty((H,W,3),'f4');C[:]=np.array(k['bg'],'f4')/255
    for q,x,y,w,h in((k['h'],330,96,710,900),(k['m'],40,470,250,330),(k['b'],790,1036,250,240)):
        I,_=load(D,q[0],False);p=np.clip(comp.crop(I,*q[1],w*S,h*S),0,1).astype('f4')
        if x==40: # yakin cekimin rengini gomlegin on karedeki rengine esitle
            G,_=load(D,k['h'][0],False);gh,gw=G.shape[:2];g=G[int(gh*.45):int(gh*.62),int(gw*.56):int(gw*.70)];lp=cv2.cvtColor(p,cv2.COLOR_RGB2LAB);lg=cv2.cvtColor(np.ascontiguousarray(g),cv2.COLOR_RGB2LAB)
            lp+=np.median(lg,(0,1))-np.median(lp,(0,1));p=np.clip(cv2.cvtColor(lp,cv2.COLOR_LAB2RGB),0,1)
        C[y*S:(y+h)*S,x*S:(x+w)*S]=p
    F=txt.F;f=font('DMSerifI.ttf',268*S);b=f.getbbox(k['t'],anchor='ls')
    if b[2]-b[0]>710*S: f=font('DMSerifI.ttf',268*S*700*S/(b[2]-b[0]))
    def draw(im):
        # baslik fotografin altina tasar: resmin ustunde kalan kismi beyaz, sayfada murekkep
        m=Image.new('L',im.size,0);ImageDraw.Draw(m).text((40*S,1206*S),k['t'],font=f,fill=255,anchor='ls');im.paste(k['ink'],(0,0),m)
        box=(330*S,96*S,1040*S,996*S);im.paste((252,250,246),box,m.crop(box))
        text(im,lambda d:(txt.line(d,40*S,64*S,'OVERSIZE KETEN GÖMLEK',F('SemiBold',16*S),3*S,'l'),txt.line(d,1040*S,64*S,k['s'],F('SemiBold',16*S),4*S,'r'),txt.line(d,40*S,1316*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1040*S,1316*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),k['ink'],0)
    finish(C,f'keten-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
