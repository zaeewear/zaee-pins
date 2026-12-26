"""Seriler icin ortak yardimcilar."""
import os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import comp,txt
from grafiti import tint
S=2;W,H=1080*S,1350*S
def load(D,f,mask=True):
    i=cv2.imread(f'{D}src/{f}.webp')[:,:,::-1].astype('f4')/255
    p=f'{D}m/{f}.png'
    if not mask: return i,None
    assert os.path.exists(p),p
    return i,cv2.imread(p,0).astype('f4')/255
def crop0(a,x0,y0,w,cw,ch):
    """crop, ama fotografin disi bos (0) kalir"""
    h_,w_=a.shape[:2];pw=w*w_;s=pw/cw
    if s>1.2: a=cv2.GaussianBlur(a,(0,0),.42*s)
    M=np.array([[1/s,0,-x0*w_/s],[0,1/s,-y0*h_/s]],'f4');return cv2.warpAffine(a,M,(cw,ch),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
def finish(C,out,draw):
    C=comp.sharpen(C,.4,1.4);g=cv2.GaussianBlur(np.random.default_rng(6).normal(0,1,C.shape[:2]).astype('f4'),(0,0),1.1)
    im=Image.fromarray((np.clip(C+g[...,None]*.011,0,1)*255+.5).astype('u1'));draw(im)
    im.save(f'fin_{out}.png');im.resize((1080,1350),Image.LANCZOS).save(f'fin_{out}.jpg',quality=95,subsampling=0)
def text(im,fn,ink=(250,249,247),shadow=.5,r=10):
    m=Image.new('L',im.size,0);fn(ImageDraw.Draw(m))
    if shadow: im.paste((0,0,0),(0,0),m.filter(ImageFilter.GaussianBlur(r*S)).point(lambda v:min(255,int(v*shadow))))
    im.paste(ink,(0,0),m)
def font(p,s,ax=None):
    f=ImageFont.truetype('fnt/'+p,int(s))
    if ax: f.set_variation_by_axes(ax)
    return f
def fit(p,t,w,ax=None): return font(p,100*w/font(p,100,ax).getlength(t),ax)
