import json,subprocess,sys,numpy as np
from multiprocessing import Pool
from PIL import Image,ImageOps,ImageDraw,ImageFont,ImageFilter
W,H,F=1080,1920,30
T=json.load(open('zaman2.json'));total=T['total'];end=T['end'];N=int(total*F)
FT='src/logo-seri/fontlar/dergi/Archivo.ttf'
def font(sz,w):
  f=ImageFont.truetype(FT,sz);f.set_variation_by_axes([w if b'eight' in a['name'] else a['default'] for a in f.get_variation_axes()]);return f
fs=font(56,700)
def altyazi(t):
  L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L);ws=t.split();sat=[t]
  if d.textlength(t,fs)>840:
    k=min(range(1,len(ws)),key=lambda k:abs(d.textlength(' '.join(ws[:k]),fs)-d.textlength(' '.join(ws[k:]),fs)));sat=[' '.join(ws[:k]),' '.join(ws[k:])]
  y=1470-36*(len(sat)-1)
  for i,x in enumerate(sat): d.text((W/2,y+i*72),x,font=fs,fill=(0,0,0,200),anchor='mm')
  L=L.filter(ImageFilter.GaussianBlur(12));L=Image.alpha_composite(L,L);L=Image.alpha_composite(L,L);d=ImageDraw.Draw(L)
  for i,x in enumerate(sat): d.text((W/2,y+i*72),x,font=fs,fill=(255,255,255,255),anchor='mm')
  return L
def logo(w):
  m=ImageOps.invert(Image.open('logo.png').convert('L').crop((186,445,896,620)));m=m.resize((m.width*4,m.height*4),Image.LANCZOS).filter(ImageFilter.GaussianBlur(7)).point(lambda v:min(255,max(0,int((v-128)*6+128))))
  return m.resize((w,w*m.height//m.width),Image.LANCZOS)
LM=logo(1000)
def kapanis(u):
  c=Image.new('RGB',(W,H),(10,10,10));w=int(620+30*u);m=LM.resize((w,w*LM.height//LM.width),Image.LANCZOS)
  c.paste((255,255,255),((W-w)//2,900-m.height//2),m);d=ImageDraw.Draw(c)
  d.text((W/2,1060),'Ankara, 2022',font=font(44,500),fill=(205,205,205),anchor='mm');d.text((W/2,1130),'zaeegiyim.com.tr',font=font(40,400),fill=(150,150,150),anchor='mm');return c
def yukle(x):
  f,cx,cy,z,_,g=x;im=ImageOps.exif_transpose(Image.open(f)).convert('RGB')
  if g!=1: im=im.point([int(255*(i/255)**g) for i in range(256)]*3)
  w,h=im.size;ch=min(h,w*H/W)/z;cw=ch*W/H;x=min(max(cx*w-cw/2,0),w-cw);y=min(max(cy*h-ch/2,0),h-ch)
  s=1.25;return im.resize((int(W*s),int(H*s)),Image.LANCZOS,box=(x,y,x+cw,y+ch))
def hareket(k,u,t):
  e=1-(1-u)**1.6
  z={'+':1.0+.07*e,'-':1.08-.07*e,'<':1.09,'>':1.09,'^':1.08,'v':1.08}[k]+.025*np.exp(-t/.09)
  cx=cy=.5;p=.04*(e-.5)*2
  if k=='<': cx=.5-p
  if k=='>': cx=.5+p
  if k=='^': cy=.5-p
  if k=='v': cy=.5+p
  return z,cx,cy
def parca(k):
  a,b,x=T['plan'][k] if k>=0 else (end,total,None)
  n0,n1=round(a*F),round(b*F);im0=yukle(x) if x else None
  subs=[(s,e,altyazi(t)) for s,e,t in T['subs'] if s<b and e>a]
  out=f'p2/{k if k>=0 else 999:03d}.mkv'
  p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-threads','2','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
  for n in range(n0,n1):
    t=n/F
    if im0:
      z,cx,cy=hareket(x[4],(n-n0)/max(1,n1-n0),t-a);w,h=im0.size;cw,ch=w/z,h/z;px=min(max(cx*w-cw/2,0),w-cw);py=min(max(cy*h-ch/2,0),h-ch)
      im=im0.resize((W,H),Image.BICUBIC,box=(px,py,px+cw,py+ch))
    else:
      im=kapanis((t-a)/(b-a));al=min(1,(t-a)/.3,(b-t)/.5)
      if al<1: im=Image.eval(im,lambda v:int(v*max(0,al)))
    for s,e,L in subs:
      if s<=t<e: im.paste(L,(0,0),L)
    if ONLY:
      if n==(n0+n1)//2: im.resize((270,480),Image.LANCZOS).save(f'p2/{k if k>=0 else 999:03d}.jpg')
    else: p.stdin.write(im.tobytes())
  p.stdin.close();p.wait();return out
ONLY=len(sys.argv)>1
if __name__=='__main__':
  import glob,os
  os.makedirs('p2',exist_ok=True);[os.remove(f) for f in glob.glob('p2/*')]
  ks=list(range(len(T['plan'])))+[-1]
  with Pool(4) as p: o=p.map(parca,ks,chunksize=1)
  if ONLY:
    fs2=sorted(glob.glob('p2/*.jpg'));S=Image.new('RGB',(9*200,(len(fs2)+8)//9*360))
    for i,f in enumerate(fs2): S.paste(Image.open(f).resize((198,352)),(i%9*200,i//9*360))
    S.save('on2.jpg')
  else:
    open('p2/l.txt','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in o))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','p2/l.txt','-c','copy','goruntu2.mp4'],check=True)
