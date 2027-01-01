import json,subprocess,sys,numpy as np
from PIL import Image,ImageOps,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H,F=1080,1920,30
G='src/gorseller/kendi-cekim-2026-12-31/';M='src/magaza/';K='src/kendi-cekimler/'
T=json.load(open('zaman_en.json')) # lines: [{start,end,chunks:[[t0,t1,text]]}], total, cuts
# sahne: (dosya, (cx,cy,zoom) bas, (cx,cy,zoom) son, ek)   zoom 1 = kadraji dolduran en buyuk kesit
S=[
 [(G+'929c78c5.jpg',(.40,.5,1.05),(.86,.5,1.05),{'g':.62}),(G+'nakis-numune.jpg',(.60,.46,1.15),(.60,.46,1.35),{})],
 [(G+'cephe-ninja.jpg',(.5,.45,1.0),(.5,.38,1.12),{}),(G+'08f67510.jpg',(.52,.5,1.12),(.52,.5,1.0),{}),(G+'IMG_6405.jpg',(.49,.5,1.0),(.49,.5,1.1),{})],
 [(G+'15042d01.jpg',(.5,.0,1.15),(.5,.75,1.15),{}),(G+'509a1460.jpg',(.25,.5,1.0),(.62,.5,1.0),{}),(K+'v1-godbless.mp4',(.5,.0,1.28),(.5,.0,1.28),{'ss':.3}),(G+'bant-dokuma-foto.jpg',(.5,.3,1.12),(.5,.6,1.12),{})],
 [(G+'10d98d1f.jpg',(.46,.30,1.1),(.46,.30,1.35),{}),(G+'IMG_8397.jpg',(.5,.4,1.15),(.56,.5,1.0),{}),(G+'IMG_8400.jpg',(.62,.55,1.0),(.62,.5,1.14),{})],
 [(G+'8cacc8d8.jpg',(.45,.5,1.0),(.45,.5,1.1),{}),(G+'IMG_0206.jpg',(.5,.7,1.15),(.5,.6,1.0),{}),(G+'6c5f1066.jpg',(.55,.6,1.0),(.55,.6,1.1),{})],
 [(K+'27-ulus.jpg',(.55,.0,1.22),(.68,.0,1.3),{'g':.85}),(M+'K-114_4.jpg',(.46,.5,1.0),(.52,.5,1.08),{'g':.9}),(M+'gunesevler.jpg',(.5,.5,1.0),(.5,.45,1.1),{'g':.75})],
 [(G+'2ae7fb3b.jpg',(.5,.5,1.0),(.5,.45,1.15),{}),(G+'IMG_0204.jpg',(.5,.3,1.1),(.5,.7,1.1),{}),],
 [(G+'6e125097.jpg',(.56,.62,1.12),(.56,.55,1.22),{}),(G+'IMG_9171.jpg',(.48,.6,1.0),(.48,.66,1.2),{})],
]
def ease(u): return u*u*(3-2*u)*.5+u*.5
class Foto:
  def __init__(s,f,a,b,e):
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGB')
    if 'g' in e: im=im.point([int(255*(i/255)**e['g']) for i in range(256)]*3)
    s.im,s.a,s.b=im,a,b
  def kare(s,u,_):
    w,h=s.im.size;cx,cy,z=[p+(q-p)*ease(u) for p,q in zip(s.a,s.b)]
    ch=min(h,w*H/W)/z;cw=ch*W/H
    x=min(max(cx*w-cw/2,0),w-cw);y=min(max(cy*h-ch/2,0),h-ch)
    return s.im.resize((W,H),Image.BICUBIC,box=(x,y,x+cw,y+ch),reducing_gap=None)
class Video:
  def __init__(s,f,a,b,e):
    s.p=Foto.__new__(Foto);s.a=a
    cmd=['ffmpeg','-v','error','-ss',str(e.get('ss',0)),'-i',f,'-vf',f'fps={F},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}','-t','8','-f','rawvideo','-pix_fmt','rgb24','-']
    b=subprocess.run(cmd,capture_output=True).stdout
    s.k=np.frombuffer(b,'u1').reshape(-1,H,W,3)
  def kare(s,u,n):
    s.p.im=Image.fromarray(s.k[min(n,len(s.k)-1)]);s.p.a=s.p.b=s.a
    return s.p.kare(0,0)
FT='src/logo-seri/fontlar/dergi/Archivo.ttf'
def font(sz,w=600):
  f=ImageFont.truetype(FT,sz)
  try:
    ax=f.get_variation_axes();f.set_variation_by_axes([w if b'eight' in a['name'] else a['default'] for a in ax])
  except Exception as ex: print('font',ex)
  return f
fs=font(50)
def altyazi(t):
  L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
  ws,sat,c=t.split(),[],''
  if d.textlength(t,fs)>820:
    k=min(range(1,len(ws)),key=lambda k:abs(d.textlength(' '.join(ws[:k]),fs)-d.textlength(' '.join(ws[k:]),fs)))
    sat.append(' '.join(ws[:k]));c=' '.join(ws[k:])
  else: c=t
  sat.append(c);y=1480-33*(len(sat)-1)
  for i,x in enumerate(sat): d.text((W/2,y+i*66),x,font=fs,fill=(0,0,0,210),anchor='mm')
  L=L.filter(ImageFilter.GaussianBlur(10));L=Image.alpha_composite(L,L);L=Image.alpha_composite(L,L);d=ImageDraw.Draw(L)
  for i,x in enumerate(sat): d.text((W/2,y+i*66),x,font=fs,fill=(255,255,255,255),anchor='mm')
  return L
def logo(w):
  m=ImageOps.invert(Image.open('logo.png').convert('L').crop((186,445,896,620)))
  m=m.resize((m.width*4,m.height*4),Image.LANCZOS).filter(ImageFilter.GaussianBlur(7)).point(lambda v:min(255,max(0,int((v-128)*6+128))))
  return m.resize((w,w*m.height//m.width),Image.LANCZOS)
def kapanis():
  c=Image.new('RGB',(W,H),(10,10,10));m=logo(640)
  c.paste((255,255,255),((W-640)//2,820),m);d=ImageDraw.Draw(c)
  d.text((W/2,1060),'Ankara, 2022',font=font(44,500),fill=(200,200,200),anchor='mm')
  d.text((W/2,1130),'zaeegiyim.com.tr',font=font(40,400),fill=(150,150,150),anchor='mm');return c
total=T['total'];N=int(total*F)
plan=[]
for i,sc in enumerate(S):
  c=T['cuts'][i]
  for j,x in enumerate(sc): plan.append((c[j],c[j+1],x))
end=plan[-1][1];K0=kapanis()
subs=[(a,b,altyazi(t)) for a,b,t in T['subs']]
only=[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None
out=None if only else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','goruntu_en.mp4'],stdin=subprocess.PIPE)
cur=None;ob=None
for n in ([int(t*F) for t in only] if only else range(N)):
  t=n/F
  k=next((i for i,(a,b,_) in enumerate(plan) if a<=t<b),None)
  if k is None: im=K0
  else:
    a,b,x=plan[k]
    if k!=cur: ob=(Video if x[0].endswith('mp4') else Foto)(*x);cur=k
    im=ob.kare((t-a)/(b-a),int((t-a)*F))
  for a,b,L in subs:
    if a<=t<b: im.paste(L,(0,0),L)
  al=min(1,t/.4,(total-t)/.6)
  if k is None: al=min(al,(t-end)/.4)
  elif k==len(plan)-1: al=min(al,(end-t)/.35)
  if al<1: im=Image.eval(im,lambda v:int(v*max(0,al)))
  if only: im.resize((360,640)).save(f'karen_{t:05.1f}.jpg')
  else: out.stdin.write(im.tobytes())
if out: out.stdin.close();out.wait()
