"""H Baskili Tisort (HRDSTNWYRK Manhattan): sehir haritasi zemini, uzerinde rota ve duraklar."""
import sys
from ortak import *
D='u21/'
K={
'siyah':dict(b=('01',(.10,.02,.80)),f=('00',(.12,.02,.78)),m=('00',(.60,.27,.26)),t='DOWNTOWN',s='BLACK',bg=(30,32,36),ln=(66,70,78),ink=(248,246,240),r=(255,196,40)),
'beyaz':dict(b=('04',(.08,.02,.84)),f=('03',(.10,.02,.80)),m=('05',(.46,.25,.40)),t='UPTOWN',s='WHITE',bg=(232,228,218),ln=(250,249,245),ink=(34,34,36),r=(226,72,40)),
}
def run(n):
    k=K[n];im=Image.new('RGB',(W,H),k['bg']);d=ImageDraw.Draw(im);R=np.random.default_rng(11);th=np.deg2rad(-61);u=np.array([np.cos(th),np.sin(th)]);v=np.array([-u[1],u[0]]);c=np.array([W/2,H/2]);L=2200*S
    for q in range(-9,10): p=c+v*q*168*S;d.line([tuple(p-u*L),tuple(p+u*L)],fill=k['ln'],width=(20 if q%3 else 30)*S)
    for q in range(-30,31): p=c+u*q*62*S;d.line([tuple(p-v*L),tuple(p+v*L)],fill=k['ln'],width=(7 if q%6 else 16)*S)
    p=c+v*40*S;q=c-v*60*S;d.line([tuple(c-v*980*S-u*L),tuple(c+v*760*S+u*L)],fill=k['ln'],width=22*S)
    def card(q,x,y,w,h):
        I,_=load(D,q[0],False);s=Image.new('L',im.size,0);ImageDraw.Draw(s).rectangle((x*S,(y+10)*S,(x+w)*S,(y+h+10)*S),fill=255);im.paste((0,0,0),(0,0),s.filter(ImageFilter.GaussianBlur(16*S)).point(lambda v:int(v*.4)))
        d.rectangle(((x-7)*S,(y-7)*S,(x+w+7)*S-1,(y+h+7)*S-1),fill=(252,251,248));im.paste(Image.fromarray((np.clip(comp.crop(I,*q[1],w*S,h*S),0,1)*255+.5).astype('u1')),(x*S,y*S))
    card(k['b'],47,320,620,770);card(k['f'],713,320,320,430);card(k['m'],713,790,320,300)
    pts=[(150,1090),(150,1178),(873,1178),(873,1090)];d.line([(x*S,y*S) for x,y in pts],fill=k['r'],width=9*S,joint='curve')
    for x,y in pts[1:3]: d.ellipse(((x-15)*S,(y-15)*S,(x+15)*S,(y+15)*S),fill=(255,255,255),outline=k['r'],width=6*S)
    f=fit('BigShouldersDisplay.ttf',k['t'],W-94*S,[900]);b=f.getbbox(k['t'],anchor='ls');cap=-b[1];f=font('BigShouldersDisplay.ttf',f.size*min(1,190*S/cap),[900]);F=txt.F
    def draw(im):
        pl=ImageDraw.Draw(im)
        text(im,lambda d:d.text((44*S,286*S),k['t'],font=f,fill=255,anchor='ls'),k['ink'],0)
        for x,t in((184,'MANHATTAN'),(700,'10001')): pl.rectangle((x*S,1158*S,(x+(190 if x<300 else 110))*S,1198*S),fill=k['bg']);text(im,lambda d:txt.line(d,(x+12)*S,1185*S,t,F('Bold',18*S),4*S,'l'),k['ink'],0)
        pl.rectangle((0,1270*S,W,H),fill=k['ink'])
        text(im,lambda d:(txt.line(d,47*S,62*S,'HRDSTNWYRK OVERSIZE TİŞÖRT',F('Bold',17*S),2.6*S,'l'),txt.line(d,1033*S,62*S,k['s'],F('Bold',17*S),4*S,'r')),k['ink'],0)
        text(im,lambda d:(txt.line(d,47*S,1317*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1033*S,1317*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),k['bg'],0)
    finish(np.asarray(im,'f4')/255,f'harita-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
