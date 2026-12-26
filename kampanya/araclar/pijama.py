"""Kareli Pijama Alt: koparmali takvim yapragi. Her renk haftanin bir gunu; zemin urunun kendi kumasi."""
import sys
from ortak import *
D='u12/'
# z: kumas yakini, p: cift fotografi, c: baslik rengi
K={
'siyah':dict(z=('10',(.08,.24,.60)),p=('09',(.08,.05,.88)),t='Monday',s='BLACK',c=(24,24,26)),
'mavi':dict(z=('26',(.08,.22,.60)),p=('25',(.12,.08,.86)),t='Tuesday',s='BLUE',c=(28,52,140)),
'bugday':dict(z=('02',(.08,.22,.60)),p=('01',(.06,.04,.90)),t='Wednesday',s='WHEAT',c=(44,50,82)),
'beyaz':dict(z=('33',(.12,.26,.58)),p=('35',(.05,.05,.95)),t='Thursday',s='WHITE',c=(40,40,42)),
'kirmizi':dict(z=('41',(.08,.23,.60)),p=('42',(.10,.02,.86)),t='Friday',s='RED',c=(166,18,34)),
'sari':dict(z=('20',(.08,.18,.60)),p=('18',(.08,.06,.88)),t='Saturday',s='YELLOW',c=(150,116,16)),
'siyah-beyaz':dict(z=('23',(.08,.26,.60)),p=('22',(.12,.13,.78)),t='Sunday',s='BLACK / WHITE',c=(20,20,22)),
}
def run(n):
    k=K[n];J,_=load(D,k['z'][0],False);C=np.clip(comp.crop(J,*k['z'][1],W,H),0,1).astype('f4')
    y=np.linspace(0,1,H)[:,None,None];C*=1-.62*np.clip((y-.87)/.1,0,1)
    cw,ch,ph=840*S,1080*S,800*S;P=Image.new('RGB',(cw,ch),(250,248,243));d=ImageDraw.Draw(P)
    I,_=load(D,k['p'][0],False);i=np.clip(comp.crop(I,*k['p'][1],cw-64*S,ph),0,1);P.paste(Image.fromarray((i*255+.5).astype('u1')),(32*S,200*S))
    F=txt.F;f=fit('Gloock.ttf',k['t'],cw-90*S);f=font('Gloock.ttf',min(f.size,142*S));b=f.getbbox(k['t'],anchor='ls')
    d.text((34*S,170*S),k['t'],font=f,fill=k['c'],anchor='ls')
    q=Image.new('L',(cw,ch),0);e=ImageDraw.Draw(q);txt.line(e,34*S,1046*S,'KARELİ PİJAMA ALT',F('SemiBold',17*S),3*S,'l');txt.line(e,cw-34*S,1046*S,k['s'],F('SemiBold',17*S),3*S,'r');P.paste((40,40,42),(0,0),q)
    m=Image.new('L',(cw,ch),255);md=ImageDraw.Draw(m)
    for x in(cw*.5,cw*.93): md.ellipse((x-9*S,12*S,x+9*S,30*S),fill=0)
    P=P.convert('RGBA');P.putalpha(m);P=P.rotate(-2.6,expand=True,resample=Image.BICUBIC);x,y0=(W-P.width)//2,(1226*S-P.height)//2+10*S
    a=Image.new('L',(W,H),0);a.paste(P.getchannel('A'),(x,y0+18*S));sh=cv2.GaussianBlur(np.asarray(a,'f4')/255,(0,0),22*S);C*=(1-.55*sh)[...,None]
    im=Image.fromarray((C*255).astype('u1'));im.paste(P.convert('RGB'),(x,y0),P.getchannel('A'));C=np.asarray(im,'f4')/255
    def draw(im): text(im,lambda d:(txt.line(d,40*S,1312*S,'ZAEE',F('SemiBold',21*S),8*S,'l'),txt.line(d,1040*S,1312*S,'zaeegiyim.com.tr',F('SemiBold',20*S),2.5*S,'r')),shadow=1.8,r=8)
    finish(C,f'pijama-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
