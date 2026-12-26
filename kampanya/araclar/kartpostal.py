"""Turkey Cappadocia Nakisli Tisort: gokyuzu renginde kartpostal, fotograflar tirtikli posta pulu."""
import sys
from ortak import *
D='u13/'
K={
'beyaz':dict(h=('03',(.02,.02,.96)),m=('05',(.30,.25,.56)),b=('04',(.16,.02,.78)),t='First Light',s='WHITE',g=((116,164,206),(246,190,150)),ink=(38,44,66)),
'siyah':dict(h=('00',(.08,.01,.86)),m=('00',(.375,.33,.25)),b=('02',(.10,.0,.80)),t='After Sunset',s='BLACK',g=((26,32,72),(214,110,84)),ink=(252,244,234)),
}
def stamp(q,w,h,rot):
    b=16*S;r=7*S;I,_=load(D,q[0],False);P=Image.new('RGB',(w+2*b,h+2*b),(251,249,244));P.paste(Image.fromarray((np.clip(comp.crop(I,*q[1],w,h),0,1)*255+.5).astype('u1')),(b,b))
    m=Image.new('L',P.size,255);d=ImageDraw.Draw(m);X,Y=P.size
    for L,f in((X,lambda v:((v,0),(v,Y))),(Y,lambda v:((0,v),(X,v)))):
        c=round(L/(20*S))
        for j in range(c+1):
            for x,y in f(j*L/c): d.ellipse((x-r,y-r,x+r,y+r),fill=0)
    P=P.convert('RGBA');P.putalpha(m);return P.rotate(rot,expand=True,resample=Image.BICUBIC)
def run(n):
    k=K[n];y=np.linspace(0,1,H)[:,None,None]**1.15;a,b=[np.array(c,'f4')/255 for c in k['g']];im=Image.fromarray((np.broadcast_to(a*(1-y)+b*y,(H,W,3))*255).astype('u1'))
    def put(P,cx,cy):
        nonlocal im
        x,y=int(cx*S-P.width/2),int(cy*S-P.height/2);s=Image.new('L',im.size,0);s.paste(P.getchannel('A'),(x,y+12*S));im.paste((20,18,30),(0,0),s.filter(ImageFilter.GaussianBlur(16*S)).point(lambda v:int(v*.42)));im.paste(P.convert('RGB'),(x,y),P.getchannel('A'))
    put(stamp(k['h'],610*S,860*S,1.4),364,560);put(stamp(k['b'],306*S,390*S,-2),870,806);put(stamp(k['m'],306*S,390*S,2.4),862,344)
    F=txt.F;f=fit('DMSerifI.ttf',k['t'],W-90*S);f=font('DMSerifI.ttf',min(f.size,205*S))
    def draw(im):
        # posta damgasi
        L=Image.new('L',(300*S,170*S),0);d=ImageDraw.Draw(L);d.ellipse((6*S,10*S,156*S,160*S),outline=255,width=3*S);d.ellipse((26*S,30*S,136*S,140*S),outline=255,width=2*S)
        txt.line(d,81*S,82*S,'ZAEE',F('Bold',20*S),3*S,'c');txt.line(d,81*S,104*S,'TÜRKİYE',F('SemiBold',12*S),2*S,'c')
        for j in range(5):
            p=[(x*S,(38+j*24+7*np.sin((x-150)/16))*S) for x in range(158,298,2)];d.line(p,fill=255,width=3*S)
        L=L.rotate(9,expand=True,resample=Image.BICUBIC);m=Image.new('L',im.size,0);m.paste(L,(560*S,934*S));im.paste(k['ink'],(0,0),m.point(lambda v:int(v*.85)))
        text(im,lambda d:d.text((44*S,1226*S),k['t'],font=f,fill=255,anchor='ls'),k['ink'],0)
        text(im,lambda d:(txt.line(d,46*S,62*S,'CAPPADOCIA NAKIŞLI OVERSIZE TİŞÖRT',F('Bold',17*S),2.6*S,'l'),txt.line(d,1034*S,62*S,k['s'],F('Bold',17*S),4*S,'r'),txt.line(d,46*S,1314*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1034*S,1314*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),k['ink'],0)
    finish(np.asarray(im,'f4')/255,f'kartpostal-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
