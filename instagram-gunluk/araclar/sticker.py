from PIL import Image,ImageFilter,ImageDraw,ImageChops
import numpy as np,concurrent.futures as c,sys
def f(k):
  a=Image.open(f'cut/{k}.png');a=a.crop(a.getchannel('A').point(lambda v:255*(v>40)).getbbox());a.thumbnail((1500,1500),Image.LANCZOS)
  # small stray islands are dropped, holes are filled with white paper
  p=26;W=Image.new('RGBA',(a.width+2*p,a.height+2*p));W.paste(a,(p,p))
  m=W.getchannel('A').point(lambda v:255*(v>60))
  s=m.resize((m.width//2,m.height//2)).filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(4)).point(lambda v:255*(v>110))
  inv=s.copy();ImageDraw.floodfill(inv,(0,0),128);
  for q in((inv.width-1,0),(0,inv.height-1),(inv.width-1,inv.height-1)):
    if inv.getpixel(q)==0: ImageDraw.floodfill(inv,q,128)
  n=np.asarray(inv); h=(n==0)
  # fill only small holes (shirt, shoe); keep the big gap between legs/arms
  if h.any():
    t=Image.fromarray((h*255).astype('uint8'));lab=np.zeros(n.shape)
    ys,xs=np.where(h)
    seen=t.copy()
    for y,x in zip(ys[::37],xs[::37]):
      if seen.getpixel((int(x),int(y)))==255:
        b=np.asarray(seen).copy();ImageDraw.floodfill(seen,(int(x),int(y)),1);d=(np.asarray(seen)==1)&(b==255)
        if d.sum()<2500: s=ImageChops.lighter(s,Image.fromarray((d*255).astype('uint8')))
  s=s.resize(m.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(1))
  o=Image.new('RGBA',W.size,(252,251,248,0));o.putalpha(s);o.alpha_composite(W);o.save(f'st/{k}.png');return k,o.size
if __name__=='__main__':
  ks=sys.argv[1:] or 'zip0 zip3 zip2 tri0 tri1 tri2 tri3 mot0 mot3 jean0 jean1 jean2 jean3 kum0 kum1 kum3 kumb0 kumb1 kumb3'.split()
  with c.ProcessPoolExecutor(4) as p:print(*p.map(f,ks))
