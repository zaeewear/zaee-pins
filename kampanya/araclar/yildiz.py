"""Star Tasli Zipp serisi: solda boydan kare, sagda tas detayi + arka, altta genis baslik."""
import sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import comp,txt
from grafiti import tint
S=2;W,H=1080*S,1350*S;LW=700*S;D='u5/'
K={
'siyah':dict(h=('03',(.150,0,.754)),c=('03',(.36,.30,.30)),b=('05',(.09,.03,.82)),t='STARSTRUCK',s='BLACK',bg=(172,178,190)),
'beyaz':dict(h=('10',(.145,0,.767)),c=('10',(.33,.33,.28)),b=('16',(.06,.03,.80)),t='STARLIGHT',s='WHITE',bg=(150,148,172)),
'bordo':dict(h=('27',(.150,0,.754)),c=('33',(.28,.08,.48)),b=('30',(.05,.03,.84)),t='RED GIANT',s='BLACK / RED',bg=(196,150,150)),
'kirmizi':dict(h=('36',(.120,0,.77)),c=('42',(.53,.28,.46)),b=('43',(.0,.03,.60)),t='SUNBURST',s='RED',bg=(222,190,182)),
'mavi':dict(h=('19',(.100,0,.787)),c=('26',(.20,.34,.55)),b=('25',(.345,.03,.655)),t='SUPERNOVA',s='BLUE',bg=(176,198,226)),
}
def load(f):
    i=cv2.imread(f'{D}src/{f}.webp')[:,:,::-1].astype('f4')/255;m=cv2.imread(f'{D}m/{f}.png',0)
    return i,(m.astype('f4')/255 if m is not None else None)
def star(cx,cy,r,rot):
    a=[rot+k*np.pi/5 for k in range(10)];return [(cx+(r if k%2==0 else r*.4)*np.sin(t),cy-(r if k%2==0 else r*.4)*np.cos(t)) for k,t in enumerate(a)]
def pn(p,w,h,bg,stars=None,plain=False):
    f,b=p;I,M=load(f);i=np.clip(comp.crop(I,*b,w,h),0,1)
    if plain: return i
    m=np.clip(comp.crop(M,*b,w,h),0,1);o=tint(i,m,bg)
    if stars:
        t=Image.new('L',(w,h),0);d=ImageDraw.Draw(t)
        for cx,cy,r,ro in stars:
            q=star(cx*w,cy*h,r*w,ro);d.line(q+q[:2],fill=255,width=3*S,joint='curve')
        a=np.asarray(t,'f4')/255*(1-m)*.85;o=o*(1-a[...,None])+a[...,None]
    return o
def run(n):
    k=K[n];C=np.zeros((H,W,3),'f4');ch=600*S
    C[:,:LW]=pn(k['h'],LW,H,k['bg'],[(.5,.30,.62,.18),(.5,.30,.72,.18),(.5,.30,.83,.18)])
    C[:ch,LW:]=pn(k['c'],W-LW,ch,k['bg'],plain=True);C[ch:,LW:]=pn(k['b'],W-LW,H-ch,k['bg'])
    y=np.arange(H)[:,None,None]/H;C*=1-.62*np.clip((y-.80)/.2,0,1)
    C=comp.sharpen(C,.4,1.4);g=cv2.GaussianBlur(np.random.default_rng(5).normal(0,1,C.shape[:2]).astype('f4'),(0,0),1.1)
    im=Image.fromarray((np.clip(C+g[...,None]*.010,0,1)*255+.5).astype('u1'))
    def U(s,w=800):
        f=ImageFont.truetype('fnt/Unbounded.ttf',s);f.set_variation_by_axes([w]);return f
    s=int(100*(W-80*S)/U(100).getlength(k['t']));m2=Image.new('L',(W,H),0);d=ImageDraw.Draw(m2);F=txt.F
    d.text((40*S,1262*S),k['t'],font=U(s),fill=255,anchor='ls')
    txt.line(d,40*S,1312*S,'ZAEE',F('SemiBold',19*S),8*S,'l');txt.line(d,540*S,1312*S,k['s'],F('Regular',19*S),9*S,'c');txt.line(d,1040*S,1312*S,'zaeegiyim.com.tr',F('Medium',18*S),2.5*S,'r')
    sh=m2.filter(ImageFilter.GaussianBlur(14*S)).point(lambda v:int(v*.5));im.paste((0,0,0),(0,0),sh);im.paste((250,250,252),(0,0),m2)
    m2=Image.new('L',(W,H),0);d=ImageDraw.Draw(m2)
    for j,t in enumerate(('STAR TAŞLI','OVERSIZE','PREMIUM','ZIPP')): txt.line(d,36*S,(56+24*j)*S,t,F('Bold',16*S),2.2*S,'l')
    im.paste((24,24,30),(0,0),m2)
    im.save(f'fin_yildiz-{n}.png');im.resize((1080,1350),Image.LANCZOS).save(f'fin_yildiz-{n}.jpg',quality=95,subsampling=0)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
