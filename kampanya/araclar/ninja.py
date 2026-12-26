import sys,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import comp,txt
S=2;W,H=1080*S,1350*S;HH=900*S
D='u2/'
K={
'beyaz':dict(hero=('00',(.09,.185,1.0),'kes'),alt=[('00',(.36,.50,.42),2),('01',(.03,.03,.94),2),('02',(.19,.21,.74),2)],t='SNOW   FALL',s='WHITE',ac=(206,208,214),bg=(52,56,64),pb=(66,70,80),noy=1),
'lacivert':dict(hero=('06',(.0,.19,1.0),'kes'),alt=[('06',(.34,.40,.44),2),('07',(.08,.10,.84),2),('11',(.52,.42,.42),2)],t='DEEP   BLUE',s='NAVY',ac=(232,236,244),bg=(104,120,150),pb=(120,136,166),lift=6),
'siyah':dict(hero=('12',(.0,.0,1.0),'studyo'),alt=[('14',(.30,.27,.44),1),('15',(.18,.12,.68),0),('16',(.16,.13,.74),0)],t='UNSEEN',s='BLACK',ac=(236,234,230),bg=(58,60,66)),
'kirmizi':dict(hero=('24',(.0,.135,1.0),'gece'),alt=[('23',(.10,.18,.80),1),('21',(.14,.25,.76),0),('22',(.22,.17,.62),0)],t='RED   HOT',s='RED',ac=(240,236,230),bg=None),
'baby-blue':dict(hero=('29',(.0,.265,1.0),'gece'),alt=[('26',(.16,.10,.74),1),('28',(.14,.20,.74),0),('27',(.14,.12,.72),0)],t='SKY    HIGH',wb=-6,s='BABY BLUE',ac=(176,212,232),bg=None),
}
WB=0
def load(f):
    i=cv2.imread(f'{D}src/{f}.webp')[:,:,::-1].astype('f4')/255;m=cv2.imread(f'{D}m/{f}.png',0).astype('f4')/255
    if WB: # sokak lambasinin sariligini al, kol arasindaki renkli arka plan kirintilarini at
        l=lab(i);w=np.clip((l[...,0]-45)/15,0,1)*np.clip((9-l[...,1])/4,0,1)*m;w=cv2.GaussianBlur(w,(0,0),2)
        l[...,2]+=w*WB;l[...,1]-=w*1.0
        for x,y,r in {'29':[(384,1060,26),(750,1034,30)]}.get(f,[]):
            p=l[y-r:y+r,x-r:x+r];c=((p[...,1]>14)|(p[...,2]>12)).astype('f4');c=cv2.GaussianBlur(cv2.dilate(c,np.ones((3,3))),(0,0),1.2)
            p[...,1:]*=(1-.95*c[...,None]);p[...,0]*=(1-.6*c)
        i=rgb(l)
    return i,m
def lab(i): return cv2.cvtColor(np.clip(i,0,1).astype('f4'),cv2.COLOR_RGB2LAB)
def rgb(l): return np.clip(cv2.cvtColor(l.astype('f4'),cv2.COLOR_LAB2RGB),0,1)
def denoise(i):
    u=(np.clip(i,0,1)*255).astype('u1');return cv2.fastNlMeansDenoisingColored(u,None,2,6,5,15).astype('f4')/255
def grade(i,m,dark=.62):
    l=lab(i);a=m[...,None]
    b=l.copy();b[...,0]=np.minimum(b[...,0],70)*dark;b[...,1]*=.06;b[...,2]=b[...,2]*.06-1.5
    return rgb(l*a+b*(1-a))
# kumas olmayan yerler (gozluk, yuz, eller): renk duzeltmesinden korunur
KORU={'00':[[(.530,.275),(.553,.262),(.562,.246),(.585,.242),(.625,.246),(.650,.256),(.654,.272),(.647,.285),(.617,.294),(.590,.291),(.572,.291),(.549,.298),(.533,.290)],
 [(.345,.765),(.375,.757),(.402,.762),(.428,.80),(.437,.825),(.44,.855),(.41,.865),(.39,.862),(.335,.82)],
 [(.600,.786),(.598,.80),(.628,.82),(.645,.85),(.650,.862),(.63,.885),(.55,.885),(.52,.86),(.52,.84),(.56,.80)]],
'02':[[(.530,.305),(.545,.302),(.57,.288),(.585,.283),(.62,.288),(.65,.298),(.67,.315),(.664,.335),(.62,.344),(.585,.336),(.557,.330),(.545,.336),(.531,.325)],
 [(.372,.308),(.43,.30),(.53,.318),(.53,.332),(.47,.327),(.475,.375),(.455,.37),(.445,.35),(.39,.345)]]}
def bacak(m):
    H_,W_=m.shape;p=np.array([(.50,.85),(.66,.86),(.69,.822),(.765,.824),(.777,.87),(.773,1),(.40,1),(.42,.86)])*[W_,H_]
    q=np.zeros(m.shape,'f4');cv2.fillPoly(q,[p.astype('i4')],1.);return np.maximum(m,cv2.GaussianBlur(q,(0,0),1))
def fix(i,m,k,f):
    """Gece lambasinin rengini kumastan alir; kivrim ve golge fotograftan kalir."""
    B=lambda x,s:cv2.GaussianBlur(x.astype('f4'),(0,0),s)
    st=lambda x,lo,hi:np.clip((x-lo)/(hi-lo),0,1)
    if k.get('noy') and f!='01':
        l=lab(i);a=B(l[...,1],3);bb=B(l[...,2],3);L=B(l[...,0],3)
        H_,W_=m.shape;q=np.zeros(m.shape,'f4')
        for p in KORU[f]: cv2.fillPoly(q,[(np.array(p)*[W_,H_]).astype('i4')],1.)
        w=(1-B(q,1.5))*st(L,10,20)
        e=np.zeros_like(q)
        for p in KORU[f][1:]: cv2.fillPoly(e,[(np.array(p)*[W_,H_]).astype('i4')],1.)
        w=np.maximum(w,e*st(l[...,0],38,48))
        w=B(w*(m>.02),2)
        base=B(l[...,0]*w,60)/(B(w,60)+1e-3)
        l[...,1]=l[...,1]*(1-w)+w*(l[...,1]*.08+.3);l[...,2]=l[...,2]*(1-w)+w*(l[...,2]*.10+1)
        l[...,0]+=w*((80-base)*.75+4);l[...,0]=np.where(l[...,0]>88,88+9*np.tanh((l[...,0]-88)/9),l[...,0]);i=rgb(l)
    if k.get('lift') and f!='07':
        l=lab(i);a=B(l[...,1],5);bb=B(l[...,2],5);L=B(l[...,0],5)
        w=B((1-st(L,34,46))*(1-st(a+.5*bb,12,20))*(m>.3),5)
        l[...,1]=l[...,1]*(1-w)+w*(a*.25+3);l[...,2]=l[...,2]*(1-w)+w*(bb*.35-13);l[...,0]=l[...,0]+w*k['lift'];c=st(a,8,18)*(1-w)*.35;l[...,1:]*=(1-c)[...,None]
        if f=='06':
            H_,W_=m.shape;p=l[int(.185*H_):int(.222*H_),int(.46*W_):int(.60*W_)];z=B(cv2.dilate((p[...,0]>32).astype('f4'),np.ones((7,7))),2)[...,None];p[:]=p*(1-z)+z*np.array([17,3,-13],'f4')
        i=rgb(l)#;i=rgb(l)
    return np.clip(i,0,1).astype('f4')
def kes(i,m,base,w,h):
    yy,xx=np.mgrid[0:h,0:w].astype('f4');r=np.hypot((xx-w/2)/w,(yy-h*.42)/h*.9)
    bg=np.array(base,'f4')/255*np.clip(1.5-1.3*r,.4,1.5)[...,None];a=np.clip((cv2.erode(m,np.ones((5,5)))-.25)/.7,0,1)[...,None]
    sh=cv2.GaussianBlur(m,(0,0),18*S)[...,None];return i*a+bg*(1-.3*sh)*(1-a)
def panel(f,box,close,k):
    if close==2:
        I,M=load(f);M=bacak(M) if f=='00' else M;I=fix(I,M,k,f);w,h=360*S,450*S;i=np.clip(comp.crop(I,*box,w,h),0,1);m=np.clip(comp.crop(M,*box,w,h),0,1);return kes(denoise(i),m,k['pb'],w,h)
    I,M=load(f);i=np.clip(comp.crop(I,*box,360*S,450*S),0,1);m=np.clip(comp.crop(M,*box,360*S,450*S),0,1)
    i=denoise(i)
    if f=='14':
        y=comp.lum(i);l=lab(i);w=np.clip((38-l[...,0])/8,0,1);l[...,0]+=w*5;i=rgb(l)
    return grade(i,m,.55)
def run(n):
    global WB
    k=K[n];WB=k.get('wb',0);f,box,kind=k['hero'];I,M=load(f);M=bacak(M) if f=='00' else M;I=fix(I,M,k,f)
    i=np.clip(comp.crop(I,*box,W,HH),0,1);m=np.clip(comp.crop(M,*box,W,HH),0,1);i=denoise(i)
    m=np.clip((cv2.erode(m,np.ones((3,3)))-.2)/.75,0,1)
    if kind=='kes':
        m=np.clip((cv2.erode(m,np.ones((5,5)))-.25)/.7,0,1)
        yy,xx=np.mgrid[0:HH,0:W].astype('f4');r=np.hypot((xx-W/2)/W,(yy-HH*.42)/HH*.9);bg=np.array(k['bg'],'f4')/255*np.clip(1.6-1.5*r,.35,1.6)[...,None];edge=i
    elif kind=='studyo':
        yy,xx=np.mgrid[0:HH,0:W].astype('f4');r=np.hypot((xx-W/2)/W,(yy-HH*.42)/HH*.9)
        base=np.array(k['bg'],'f4')/255;bg=base*np.clip(1.75-1.75*r,.35,1.75)[...,None]
        l=lab(i);w=np.clip((36-l[...,0])/8,0,1);l[...,0]+=w*4;fg=rgb(l)
        y=comp.lum(i);fac=bg/np.maximum(i,.05);edge=fg*(m[...,None]+(1-m[...,None])*np.minimum(fac,1))
    else:
        g=grade(i,m,.60);bg=cv2.GaussianBlur(g*(1-m[...,None]),(0,0),7)/(cv2.GaussianBlur(1-m,(0,0),7)[...,None]+1e-2);bg=bg*.45+g*.55
        yy=np.linspace(0,1,HH)[:,None,None];bg=bg*(.62+.38*yy);fg=i;edge=i
    # baslik: fonun onunde, urunun arkasinda
    t=Image.new('L',(W,HH),0);d=ImageDraw.Draw(t);s=100
    fo=lambda s:ImageFont.truetype('fnt/Anton-Regular.ttf',s)
    while d.textlength(k['t'],font=fo(s))<W-2*34*S: s+=4
    x0,y0,x1,y1=d.textbbox((0,0),k['t'],font=fo(s));TH=y1-y0
    ty=30*S;d.text(((W-(x1-x0))/2-x0,ty-y0),k['t'],font=fo(s),fill=255)
    a=np.asarray(t,'f4')[...,None]/255;ac=np.array(k['ac'],'f4')/255
    bg=bg*(1-a)+ac*a
    # urunun basliga dusen yumusak golgesi
    sh=cv2.GaussianBlur(np.roll(m,14*S,0),(0,0),20*S)[...,None];bg=bg*(1-.45*sh)
    A=m[...,None];hero=edge*A+bg*(1-A)
    yy=np.linspace(0,1,HH)[:,None,None];hero=hero*(1-.35*np.clip((yy-.72)/.28,0,1))
    C=np.zeros((H,W,3),'f4');C[:HH]=hero
    for q,(f,b,c) in enumerate(k['alt']): C[HH:,q*360*S:(q+1)*360*S]=panel(f,b,c,k)
    C[-130*S:]*=np.linspace(1,.55,130*S)[:,None,None]
    C=comp.sharpen(C,.5,1.6);g=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,C.shape[:2]).astype('f4'),(0,0),1.1)
    im=Image.fromarray((np.clip(C+g[...,None]*.014,0,1)*255+.5).astype('u1'))
    m2=Image.new('L',(W,H),0);d=ImageDraw.Draw(m2);F=txt.F
    # detay etiketleri: urun sayfasindaki bilgiler
    L=[('01','ÇİFT KAPÜŞON',40,560,'l'),('02','3 İPLİK ŞARDON',40,640,'l'),('03','OVERSIZE KALIP',1040,560,'r'),('04','UNISEX',1040,640,'r')]
    for no,tx,x,y,al in L:
        txt.line(d,x*S,y*S,no,F('Regular',11*S),2*S,al);txt.line(d,x*S,(y+20)*S,tx,F('SemiBold',14*S),2*S,al)
        d.rectangle([(x if al=='l' else x-120)*S,(y+32)*S,(x+120 if al=='l' else x)*S,(y+32)*S+1],fill=170)
    txt.line(d,40*S,866*S,'NINJA PREMIUM ZIPP',F('Bold',19*S),3*S,'l');txt.line(d,1040*S,866*S,k['s'],F('Regular',19*S),7*S,'r')
    txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l');txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('Medium',18*S),2.5*S,'r')
    sh=m2.filter(ImageFilter.GaussianBlur(12*S)).point(lambda v:min(255,int(v*1.2)));im.paste((0,0,0),(0,0),sh.point(lambda v:int(v*.6)))
    im.paste((248,246,242),(0,0),m2);im.save(f'fin_ninja-{n}.png');im.resize((1080,1350),Image.LANCZOS).save(f'fin_ninja-{n}.jpg',quality=95,subsampling=0)
for n in sys.argv[1:]: run(n)
