"""Baskili Oversize Full Zipp serisi: tonal duvar, marker baslik, altta genis baski seridi."""
import sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import comp,txt
S=2;W,H=1080*S,1350*S;HH=1052*S;D='u4/'
K={
'siyah':dict(h='24',b='31',c='30',t='SAY LESS',s='BLACK',bg=(176,176,174),ac=(255,92,40)),
'bordo':dict(h='34',b='38',c='41',t='NO RULES',s='BURGUNDY',bg=(214,150,146),ac=(255,206,196)),
'petrol':dict(h='00',b='06',c='04',t='MAKE NOISE',s='PETROL',bg=(142,180,160),ac=(222,246,120)),
'gece-mavi':dict(h='22',b='23',c='19',p=dict(cc=(.31,.36,.40)),t='AFTER DARK',s='NIGHT BLUE',bg=(142,164,204),ac=(168,216,255)),
'aci-kahve':dict(h='09',b='16',c='12',t='RAW STREET',s='DARK BROWN',bg=(206,172,140),ac=(255,196,120)),
}
P=dict(hy=.03,bb=(.10,.30,.80),cc=(.05,.18,.9))
def load(f):
    i=cv2.imread(f'{D}src/{f}.webp')[:,:,::-1].astype('f4')/255;_o=__import__('os');p=f'{D}m/{f}.png';m=cv2.imread(p,0) if _o.path.exists(p) else None
    return i,(m.astype('f4')/255 if m is not None else None)
def tint(i,m,bg):
    m0=m;m=np.clip((cv2.erode(m,np.ones((5,5)))-.15)/.8,0,1);y=comp.lum(i);w=m0<.05;ref=np.percentile(y[w],75) if w.sum()>500 else .8
    n=np.minimum(y/ref,1.08)[...,None]*np.array(bg,'f4')/255
    n=np.where((m0<.02)[...,None],cv2.GaussianBlur(n,(0,0),3),n)
    fac=np.array(bg,'f4')/255/ref;a=m[...,None]
    return i*a+(1-a)*np.minimum(n,i*fac*1.05+.02)
def run(n):
    k=K[n];q={**P,**k.get('p',{})};C=np.zeros((H,W,3),'f4')
    I,M=load(k['h']);b=(k.get('hx',0),q['hy'],k.get('hw',1.0));i=np.clip(comp.crop(I,*b,W,HH),0,1);m=np.clip(comp.crop(M,*b,W,HH),0,1);C[:HH]=tint(i,m,k['bg'])
    bw=700*S;I,M=load(k['b']);C[HH:,:bw]=tint(np.clip(comp.crop(I,*q['bb'],bw,H-HH),0,1),np.clip(comp.crop(M,*q['bb'],bw,H-HH),0,1),[v*.42 for v in k['bg']])
    I,_=load(k['c']);C[HH:,bw:]=np.clip(comp.crop(I,*q['cc'],W-bw,H-HH),0,1)
    C[-90*S:]*=np.linspace(1,.62,90*S)[:,None,None]
    C=comp.sharpen(C,.4,1.4);g=cv2.GaussianBlur(np.random.default_rng(4).normal(0,1,C.shape[:2]).astype('f4'),(0,0),1.1)
    im=Image.fromarray((np.clip(C+g[...,None]*.012,0,1)*255+.5).astype('u1'))
    # marker baslik: hafif egik, urunun alt kenari ile seridin birlesiminde
    f=ImageFont.truetype('fnt/PermanentMarker-Regular.ttf',100);s=int(100*(W*.90)/f.getlength(k['t']));f=ImageFont.truetype('fnt/PermanentMarker-Regular.ttf',s)
    t=Image.new('L',(W,int(s*1.5)),0);ImageDraw.Draw(t).text((W/2,s*.75),k['t'],font=f,fill=255,anchor='mm');t=t.rotate(3,resample=Image.BICUBIC,expand=False)
    y=HH-t.height//2-10*S
    sh=Image.new('L',im.size,0);sh.paste(t,(0,y));sh=sh.filter(ImageFilter.GaussianBlur(9*S)).point(lambda v:int(v*.65));im.paste((0,0,0),(0,0),sh)
    im.paste(k['ac'],(0,y),t)
    m2=Image.new('L',(W,H),0);d=ImageDraw.Draw(m2);F=txt.F
    txt.line(d,40*S,62*S,'BASKILI OVERSIZE',F('Bold',17*S),2.5*S,'l');txt.line(d,40*S,86*S,'FULL ZIPP HOODIE',F('Bold',17*S),2.5*S,'l')
    txt.line(d,1040*S,62*S,k['s'],F('Bold',17*S),4*S,'r');txt.line(d,1040*S,86*S,'S  M  L  XL',F('Medium',15*S),3*S,'r')
    ink=(24,22,22);im.paste(ink,(0,0),m2)
    m2=Image.new('L',(W,H),0);d=ImageDraw.Draw(m2)
    txt.line(d,40*S,1320*S,'ZAEE',F('SemiBold',19*S),8*S,'l');txt.line(d,1040*S,1320*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')
    sh=m2.filter(ImageFilter.GaussianBlur(8*S)).point(lambda v:min(255,int(v*2)));im.paste((0,0,0),(0,0),sh);im.paste((250,248,244),(0,0),m2)
    im.save(f'fin_grafiti-{n}.png');im.resize((1080,1350),Image.LANCZOS).save(f'fin_grafiti-{n}.jpg',quality=95,subsampling=0)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
