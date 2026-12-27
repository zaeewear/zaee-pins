"""Sarmasik nakisli tisortler (24 ve 31): botanik levha. Cift cerceve, oval ana kare, altta latince etiket gibi baslik."""
import sys
from ortak import *
K={
'24-siyah':dict(D='u24/',h=('00',(.12,.03,.76)),m=('02',(.38,.04,.50)),b=('01',(.10,.03,.80)),t='Overgrown',p='SARMAŞIK NAKIŞLI PREMIUM TİŞÖRT',s='BLACK',bg=(228,222,206),ink=(40,40,34)),
'31-beyaz':dict(D='u31/',h=('00',(.12,.03,.72)),m=('00',(.26,.30,.40)),b=('01',(.12,.03,.76)),t='In Bloom',p='HRS SANATSAL SARMAŞIK TİŞÖRT',s='WHITE',bg=(206,218,196),ink=(34,58,38)),
'31-siyah':dict(D='u31/',h=('04',(.12,.03,.76)),m=('06',(.16,.36,.76)),b=('05',(.14,.03,.70)),t='Night Garden',p='HRS SANATSAL SARMAŞIK TİŞÖRT',s='BLACK',bg=(30,48,38),ink=(232,226,204)),
}
def run(n):
    k=K[n];D=k['D'];im=Image.new('RGB',(W,H),k['bg']);d=ImageDraw.Draw(im)
    for e,w in((26,4),(38,1.5)): d.rectangle((e*S,e*S,W-e*S,H-e*S),outline=k['ink'],width=int(w*S))
    def oval(q,x0,y0,x1,y1):
        w,h=(x1-x0)*S,(y1-y0)*S;I,_=load(D,q[0],False);P=Image.fromarray((np.clip(comp.crop(I,*q[1],w,h),0,1)*255+.5).astype('u1'));m=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(m).ellipse((0,0,w*2-1,h*2-1),fill=255);m=m.resize((w,h),Image.LANCZOS)
        d.ellipse(((x0-16)*S,(y0-16)*S,(x1+16)*S,(y1+16)*S),fill=k['bg'],outline=k['ink'],width=2*S);im.paste(P,(x0*S,y0*S),m)
    oval(k['h'],180,110,900,1010);oval(k['m'],70,776,350,1056);oval(k['b'],730,776,1010,1056)
    F=txt.F;f=fit('Gloock.ttf',k['t'],W-190*S);f=font('Gloock.ttf',min(f.size,150*S))
    def draw(im):
        text(im,lambda d:(d.text((W/2,1204*S),k['t'],font=f,fill=255,anchor='ms'),txt.line(d,70*S,86*S,k['p'],F('SemiBold',16*S),2.6*S,'l'),txt.line(d,1010*S,86*S,k['s'],F('SemiBold',16*S),4*S,'r'),txt.line(d,70*S,1286*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1010*S,1286*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),k['ink'],0)
    finish(np.asarray(im,'f4')/255,f'botanik-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
