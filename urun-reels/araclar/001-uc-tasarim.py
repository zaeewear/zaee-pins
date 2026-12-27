import numpy as np,sys
from PIL import Image,ImageDraw,ImageFilter
from multiprocessing import Pool
N='n/'; Z=1.5; W,H=1620,2880
import os; I={k:Image.open(N+'x_'+k+'.png').convert('RGBA') for k in ['on','ar','F1','F2','F3'] if os.path.exists(N+'x_'+k+'.png')}
def bg(base,tint,hor,pool,vig):
    y,x=np.mgrid[0:H,0:W].astype(np.float32); u=x/W; v=y/H; e=1/(1+np.exp(-(v-hor)/.022))
    w=base+pool*np.exp(-(((u-.5)/.65)**2+((v-.38)/.42)**2)); f=base-3+pool*.8*np.exp(-(((u-.5)/.8)**2+((v-.93)/.16)**2))
    L=w*(1-e)+f*e-vig*(((u-.5)*2)**2*.5+((v-.5)*2)**2*.5)+np.random.default_rng(3).normal(0,.9,x.shape).astype(np.float32)
    return Image.fromarray(np.clip(np.dstack([L+t for t in tint]),0,255).astype('u1')).convert('RGBA')
def shade(B,m): B.paste(Image.new('RGBA',(W,H),(30,30,32,255)),(0,0),m)
def el(b,r,o):
    q=Image.new('L',(W,H),0); ImageDraw.Draw(q).ellipse([c*Z for c in b],fill=int(o)); return q.filter(ImageFilter.GaussianBlur(r*Z))
def put(B,k,cx,y,h=None,w=None,st=1.,fig=False):
    im=I[k]; s=h*Z/im.height if h else w*Z/im.width; im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS); im=im.filter(ImageFilter.UnsharpMask(1.1,45,2))
    X=round(cx*Z-im.width/2); Y=round(y*Z)
    if fig:
        a=np.asarray(im.getchannel('A')); hh=im.height; band=a[int(hh*.965):].max(0)>128; idx=np.where(band)[0]; sp=np.split(idx,np.where(np.diff(idx)>8)[0]+1)
        by=(Y+hh)/Z; l=(X)/Z; r=(X+im.width)/Z
        shade(B,el((l-10,by-26,r+26,by+16),20,80*st))
        for q in sp:
            if len(q)<20: continue
            x0,x1=(X+q[0])/Z,(X+q[-1])/Z; 
            # her ayağın gerçek tabanı
            sub=a[:,q[0]:q[-1]]; b=(Y+np.where((sub>128).any(1))[0][-1])/Z
            shade(B,el((x0-6,b-15,x1+14,b+7),7,130*st)); shade(B,el((x0+4,b-9,x1-2,b+3),2.5,170*st))
    else:
        for rr,o,dx,dy in((26,.17,9,20),(6,.16,2,4)):
            m=Image.new('L',(W,H),0); m.paste(im.getchannel('A').point(lambda q:int(q*o*st)),(X+round(dx*Z),Y+round(dy*Z))); shade(B,m.filter(ImageFilter.GaussianBlur(rr*Z)))
    B.alpha_composite(im,(X,Y)); return im.width/Z,im.height/Z
def A(_=0):
    B=bg(229,(0,0,1),.80,8,7); w=452; h1=w*I['on'].height/I['on'].width; h2=w*I['ar'].height/I['ar'].width; gap=58; t=250+(1340-(h1+h2+gap))/2
    put(B,'on',290,t,w=w); put(B,'ar',290,t+h1+gap,w=w); put(B,'F1',805,240,h=1360,fig=True); return B
def Bb(_=0):
    B=bg(188,(-1,0,3),.77,26,24); put(B,'F2',300,262,h=1330,fig=True,st=1.25); put(B,'F3',780,262,h=1330,fig=True,st=1.25); return B
def C(_=0):
    B=bg(222,(3,1,-4),.79,13,9); w=440; h1=w*I['on'].height/I['on'].width; h2=w*I['ar'].height/I['ar'].width; gap=62; t=250+(1340-(h1+h2+gap))/2
    put(B,'ar',285,t,w=w); put(B,'on',285,t+h2+gap,w=w); put(B,'F2',800,240,h=1360,fig=True); return B
def run(k):
    im={'A':A,'B':Bb,'C':C}[k]().convert('RGB'); im.save(N+f'{k}.png',compress_level=3); im.resize((1080,1920),3).save(N+f'{k}_k.png')
if __name__=='__main__':
    with Pool(3) as p: p.map(run,'ABC')
    s=Image.new('RGB',(2160,1280))
    for i,k in enumerate('ABC'): s.paste(Image.open(N+k+'_k.png').resize((720,1280),3),(i*720,0))
    s.save(N+'abc.png')
    f=Image.open(N+'x_F2.png'); z=Image.new('RGB',(2100,1400),(222,222,221))
    def c(k,b,p,w):
        q=I[k].crop(b); q=q.resize((w,int(q.height*w/q.width)),3); z.paste(q,p,q)
    c('F2',(150,0,770,700),(0,0),690); c('on',(0,1350,1253,1783),(700,0),690); c('ar',(0,850,900,1238),(1400,0),690)
    c('F1',(0,1500,914,2050),(0,800),690); c('ar',(0,0,900,650),(700,400),690); c('on',(250,0,1000,450),(1400,400),690); c('F1',(0,2900,914,3255),(700,1000),690); c('F3',(0,2900,925,3266),(1400,1000),690)
    z.save(N+'z2.png')
