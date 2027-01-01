import sys,subprocess,os,numpy as np,cv2,json
from multiprocessing import Pool
from PIL import Image,ImageOps,ImageDraw,ImageFont,ImageFilter
from plan import *
cv2.setNumThreads(1)
W,H,BT=1080,1920,200;PH=H-2*BT;PV=os.environ.get('PV')
FT=S+'src/logo-seri/fontlar/dergi/Archivo.ttf'
def font(sz,w):
  f=ImageFont.truetype(FT,sz);f.set_variation_by_axes([w if b'eight' in a['name'] else a['default'] for a in f.get_variation_axes()]);return f
def yazi(satir,y,sz,w,renk):
  L=Image.new('L',(W,H),0);d=ImageDraw.Draw(L);f=font(sz,w)
  k=[satir]
  if d.textlength(satir,f)>880:
    q=satir.split();i=min(range(1,len(q)),key=lambda i:abs(d.textlength(' '.join(q[:i]),f)-d.textlength(' '.join(q[i:]),f)));k=[' '.join(q[:i]),' '.join(q[i:])]
  for i,x in enumerate(k): d.text((W/2,y+(i-(len(k)-1)/2)*sz*1.3),x,font=f,fill=255,anchor='mm')
  g=np.asarray(L.filter(ImageFilter.GaussianBlur(9)),'f4')/255
  return np.asarray(L,'f4')/255*renk,np.clip(g*1.5,0,.75)
def bas(a,y,k): # yazi bindir
  m,g=y;return a*(1-g*k)[...,None]*(1-(m*k)[...,None])+(m*k)[...,None]*240
def oku(c,n):
  _,f,t0,hz=c[:4]
  w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2])
  p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(t0),'-t',str(n/F*hz+.3),'-i',f,'-vf',f'setpts=(PTS-STARTPTS)/{hz},fps={F}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
  son=None
  for i in range(n):
    b=p.stdout.read(w*h*3)
    if len(b)==w*h*3: son=np.frombuffer(b,'u1').reshape(h,w,3)
    yield son
  p.stdout.close();p.wait()
Y,X=np.mgrid[0:PH,0:W].astype('f4');R=np.hypot((X-W/2)/W,(Y-PH/2)/PH*1.05)
VIN=1-.45*np.clip((R-.33)/.42,0,1)**1.5
def film(a,g): # a: bgr u1 -> f4 ; film rengi
  a=a.astype('f4')/255;a=np.power(a,1/g if g>1 else 1)*g if g<1 else a
  l=a@np.array([.114,.587,.299],'f4')
  a=l[...,None]+(a-l[...,None])*.88
  a=np.clip(a,0,1);a=a+.16*(a*a*(3-2*a)-a)*2           # hafif S egrisi
  s=np.clip(1-l*2.2,0,1)[...,None];p=np.clip(l*1.6-.6,0,1)[...,None]
  a=a+s*np.array([.020,.010,-.006],'f4')+p*np.array([-.030,.004,.022],'f4')   # golge soguk, parlak sicak
  k=cv2.resize(np.clip(l-.62,0,1),(W//8,PH//8),interpolation=cv2.INTER_AREA);k=cv2.resize(cv2.GaussianBlur(k,(0,0),5),(W,PH))
  return a+k[...,None]*np.array([.16,.26,.55],'f4')      # isik hâlesi
def sahne(i):
  t0=C[i-1][0] if i else 0;c=C[i];n0,n1=round(t0*F),round(c[0]*F);n=n1-n0
  rng=np.random.default_rng(i);out=f'p/{i:02d}.mkv'
  alt=[(t,t+b-a+.35,yazi(y,1555,50,500,1)) for s,a,b,t,y in V+EK if y and t<c[0] and t+b-a+.35>t0]
  p=subprocess.Popen(['cat'] if PV else ['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
  foto=c[1] and c[1].endswith('.jpg')
  if foto:
    im=cv2.cvtColor(np.asarray(ImageOps.exif_transpose(Image.open(c[1])).convert('RGB')),cv2.COLOR_RGB2BGR);dp=np.load('d/'+os.path.basename(c[1])+'.npy')
    im=cv2.resize(im,None,fx=min(1,2600/max(im.shape)),fy=min(1,2600/max(im.shape)),interpolation=cv2.INTER_AREA);dp=cv2.GaussianBlur(cv2.resize(dp,im.shape[1::-1]),(0,0),im.shape[1]/90)
  it=oku(c,n) if c[1] and not foto and c[1]!='LOGO' else None
  if c[1]=='LOGO': LG=logo(1000)
  if i==0: ilk=yazi('bir ZAEE filmi',960,40,400,.9)
  for j in range(n):
    if PV and j not in (n//6,n//2,n*5//6):
      if it: next(it)
      continue
    u=j/max(1,n-1);t=t0+j/F;a=np.zeros((H,W,3),'f4')
    if c[1]=='LOGO':
      w=int(600+40*u);m=cv2.resize(LG,(w,w*LG.shape[0]//LG.shape[1]),interpolation=cv2.INTER_AREA)
      k=min(1,(j/F)/.8)*min(1,max(0,(n-1-j)/F)/.9)
      y=930-m.shape[0]//2;x=(W-w)//2;a[y:y+m.shape[0],x:x+w]=m[...,None]*238*k
      if 'son' not in locals(): son=yazi('Ankara, 2022',1075,36,400,.8),yazi('zaeegiyim.com.tr',1135,32,400,.62)
      for q in son: a=bas(a,q,k*min(1,max(0,j/F-.6)/.6))
    elif c[1] is None:
      if i==0: a=bas(a,ilk,min(1,max(0,t-.25)/.35)*min(1,max(0,1.5-t)/.3))
    else:
      _,f,_,_,cx,cy,z0,z1,g,ek=c;z=z0+(z1-z0)*(u*u*(3-2*u)*.5+u*.5)
      b=im if foto else next(it);h,w=b.shape[:2]
      s=max(W/w,H/h)*z                                   # kaynak -> cikti
      el=np.array([np.sin(t*1.1+i)+.5*np.sin(t*2.3+2*i),np.cos(t*.9+i)+.5*np.sin(t*1.9)])*(2.2 if z0>1.03 or foto else .0) # elde kamera
      x0=np.clip(cx*w*s-W/2+el[0],0,w*s-W);y0=np.clip(cy*h*s-PH/2+el[1],0,h*s-PH)
      mx=(X+x0)/s;my=(Y+y0)/s
      if foto:
        d=cv2.remap(dp,mx.astype('f4'),my.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)-.45;q=(u-.5)*2
        mx=mx-d*q*26/s;my=my+d*q*10/s
      b=cv2.remap(b,mx.astype('f4'),my.astype('f4'),cv2.INTER_CUBIC if s>1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
      r=film(b,g)*VIN[...,None]
      k=1
      if 'ac' in ek: k*=min(1,(j+1)/F/.7)**1.5
      if 'kap' in ek: k*=min(1,(n-j)/F/.5)**1.3
      gr=cv2.resize(rng.normal(0,1,(PH*2//3,W*2//3)).astype('f4'),(W,PH),interpolation=cv2.INTER_LINEAR)
      l=np.clip(r.mean(2),0,1);r=r*k+(gr*(.012+.030*np.sqrt(l*(1-l)))*min(1,k+.2))[...,None]
      a[BT:H-BT]=r*255
    for s0,s1,y in alt:
      if s0-.05<=t<=s1: a=bas(a,y,min(1,(t-s0+.05)/.15)*min(1,(s1-t)/.18))
    if PV: cv2.imwrite(f'on/{i:02d}_{j:03d}.jpg',cv2.resize(np.clip(a,0,255).astype('u1'),(270,480),interpolation=cv2.INTER_AREA));continue
    p.stdin.write(np.clip(a+rng.random((1,W,1),'f4')*.5,0,255).astype('u1').tobytes())
  p.stdin.close();p.wait();return i
def logo(w):
  m=ImageOps.invert(Image.open(S+'logo.png').convert('L').crop((186,445,896,620)));m=m.resize((m.width*4,m.height*4),Image.LANCZOS).filter(ImageFilter.GaussianBlur(7)).point(lambda v:min(255,max(0,int((v-128)*6+128))))
  return np.asarray(m.resize((w,w*m.height//m.width),Image.LANCZOS),'f4')/255
if __name__=='__main__':
  os.makedirs('p',exist_ok=True)
  A=[int(x) for x in sys.argv[1:]] or sorted(range(len(C)),key=lambda i:-(C[i][0]-(C[i-1][0] if i else 0)))
  with Pool(4) as q:
    for i in q.imap_unordered(sahne,A,chunksize=1): print(i,end=' ',flush=True)
