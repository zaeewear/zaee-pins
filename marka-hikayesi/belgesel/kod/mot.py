import numpy as np,cv2,subprocess,json,os,functools
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
S='/tmp/claude-0/s/221426258431/scratchpad/';FPS=24;BPM=76.;B=60/BPM
FNT=S+'src/logo-seri/fontlar/dergi/Archivo.ttf'
ex=lambda u:1-2**(-10*max(0,min(1,u))) if u<1 else 1.   # ease-out expo
io=lambda u:(lambda v:v*v*v*(v*(6*v-15)+10))(max(0.,min(1.,u)))
_pr={}
def prob(p):
  if p not in _pr:
    j=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate:stream_side_data=rotation:format=duration','-of','json',p],capture_output=True,text=True).stdout)
    s=j['streams'][0];w,h=s['width'],s['height'];r=[d.get('rotation',0) for d in s.get('side_data_list',[]) if 'rotation' in d]
    if r and abs(int(r[0]))%180==90:w,h=h,w
    a,b=s['r_frame_rate'].split('/');_pr[p]=(w,h,float(a)/float(b),float(j['format']['duration']))
  return _pr[p]
class Kay:
  """Kaynak okuyucu: zaman haritasi + gercek perde (kare ortalama) bulanikligi"""
  M=1.10
  def __init__(s,src,pw,ph,dur):
    s.pw,s.ph,s.src,s.dur=pw,ph,src,dur;f=src['f'];s.foto=f.lower().endswith(('.jpg','.png'))
    W,H=int(round(pw*s.M)),int(round(ph*s.M));s.W,s.H=W,H;z=src.get('z',1);cx,cy=src.get('cx',.5),src.get('cy',.5)
    if s.foto:
      im=cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2RGB);h,w=im.shape[:2]
    else:w,h,s.fps,D=prob(f)
    a=pw/ph;cw,ch=(w,w/a) if w/h<a else (h*a,h)
    cw,ch=cw/z,ch/z;x=min(max(0,cx*w-cw/2),w-cw);y=min(max(0,cy*h-ch/2),h-ch);s.olcek=W/cw
    if s.foto:
      s.im=cv2.resize(im[int(y):int(y+ch),int(x):int(x+cw)],(W,H),interpolation=cv2.INTER_AREA if cw>W else cv2.INTER_CUBIC);return
    N=200;sp=src.get('sp',1);u=np.linspace(0,1,N+1)
    v=np.array([np.interp(q,[p[0] for p in sp],[p[1] for p in sp]) for q in u]) if isinstance(sp,list) else np.full(N+1,float(sp))
    tau=np.concatenate([[0],np.cumsum((v[1:]+v[:-1])/2)])*dur/N;s.u,s.tau,s.v=u,tau,v
    ss=src.get('ss',0);top=tau[-1]+.12
    if ss+top>D+.13:print('UYARI kaynak kisa',f,ss,round(top,2),round(D,2),flush=True)
    vf=f'crop={int(cw)}:{int(ch)}:{int(x)}:{int(y)},scale={W}:{H}:flags=lanczos'
    if src.get('mi'):vf+=f',trim=0:{top:.3f},setpts=PTS-STARTPTS,minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1';s.fps=60
    if src.get('hf'):vf+=',hflip'
    if 'gam' in src:vf+=f",eq=gamma={src['gam']}"
    if 'wb' in src:vf+=',colorchannelmixer=rr=%g:gg=%g:bb=%g'%src['wb']
    if s.olcek>1.25:vf+=',unsharp=5:5:0.45'
    s.p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',f,'-an','-vf',vf,'-t',f'{top:.3f}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,bufsize=W*H*3)
    s.k=-1;s.buf={}
  def _kare(s,i):
    while s.k<i:
      b=s.p.stdout.read(s.W*s.H*3)
      if len(b)<s.W*s.H*3:break
      s.k+=1;s.buf[s.k]=np.frombuffer(b,np.uint8).reshape(s.H,s.W,3)
      for q in [q for q in s.buf if q<i-1]:del s.buf[q]
    if not s.buf:return np.zeros((s.H,s.W,3),np.uint8)
    return s.buf.get(i,s.buf[max(s.buf)])
  def al(s,t):
    u=min(1,max(0,t/s.dur))
    if s.foto:g=s.im
    else:
      ta=np.interp(u,s.u,s.tau);v=np.interp(u,s.u,s.v);a=int(ta*s.fps+.001);n=max(1,int(round(v*s.fps/FPS*.6)))
      if n==1:g=s._kare(a)
      else:g=np.mean([s._kare(a+q).astype(np.float32) for q in range(min(n,10))],0).astype(np.uint8)
    d=s.src.get('dr',(1.0,1.07));z=d[0]+(d[1]-d[0])*(u if not s.src.get('yum') else io(u))
    px,py=s.src.get('pan',(0,0));c=s.M/z
    A=np.float32([[1/c*1,0,0],[0,1/c,0]]);k=z/1.0;m=(s.M-1)/2
    # cikti(x)= kaynak merkezinden z/M olcek
    q=1/(z);cx=s.W/2+px*(u-.5)*s.W*.08;cy=s.H/2+py*(u-.5)*s.H*.08
    A=np.float32([[q,0,cx-q*s.pw/2],[0,q,cy-q*s.ph/2]])
    return cv2.warpAffine(g,A,(s.pw,s.ph),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT)
  def kapat(s):
    if not s.foto:
      s.p.stdout.close();s.p.kill();s.p.wait()
@functools.lru_cache(400)
def font(sz,wg,wd):
  F=ImageFont.truetype(FNT,int(sz));F.set_variation_by_axes([wg,wd]);return F
@functools.lru_cache(300)
def yazi(txt,sz,wg=800,wd=100,tr=0):
  F=font(sz,wg,wd);xs=[];x=0
  for i,c in enumerate(txt):xs.append(x);x+=F.getlength(c)+tr*sz
  w=int(x-tr*sz+sz*.12)+2;a,dc=F.getmetrics();h=int(a+dc+sz*.08)
  I=Image.new('L',(max(2,w),h),0);d=ImageDraw.Draw(I)
  if tr==0:d.text((sz*.04,0),txt,font=F,fill=255)
  else:
    for c,xx in zip(txt,xs):d.text((xx+sz*.04,0),c,font=F,fill=255)
  return np.asarray(I,np.float32)/255
def yapis(im,al,x,y,renk,op=1.):
  H,W=im.shape[:2];x,y=int(round(x)),int(round(y));h,w=al.shape;x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
  if x1<=x0 or y1<=y0 or op<=0:return
  a=(al[y0-y:y1-y,x0-x:x1-x]*op)[...,None];im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-a)+np.float32(renk)*a
_L=np.asarray(Image.open(S+'logo.png').convert('RGBA').crop((186,445,896,620)))[...,3].astype(np.float32)/255
_lk=np.asarray(Image.open(S+'logo.png').convert('L').crop((186,445,896,620))).astype(np.float32)/255
def logo_al(w):
  w=int(w);h=int(w*_L.shape[0]/_L.shape[1]);return np.clip(cv2.resize(LOGO,(w,h),interpolation=cv2.INTER_CUBIC if w>710 else cv2.INTER_AREA),0,1)
LOGO=_L*(1-_lk)   # siyah harf, beyaz zemin
def _egri():
  x=np.linspace(0,1,256);s=x+(.5-np.cos(np.pi*x)/2-x)*.38
  r=.018+s*.975;g=.016+s*.97;b=.026+s*.945
  r=r+.018*x*(1-x)*4*x;b=b+.02*(1-x)*x*4*(1-x)
  return np.stack([np.clip(c,0,1)*255 for c in(r,g,b)],1).astype(np.float32)
EG=_egri();LUT=np.clip(EG,0,255).astype(np.uint8).reshape(1,256,3)
_rs=np.random.RandomState(5);GR=[cv2.GaussianBlur(_rs.randn(1100,1100).astype(np.float32),(0,0),.75)*9.5 for _ in range(6)]
def tane(H,W,n):
  g=GR[n%6];r=np.random.RandomState(n);g=np.tile(g,(2,2));y,x=r.randint(0,200,2);return g[y:y+H,x:x+W] if H<=2000 else None
def grade(im,renk=1.,sat=1.06,koyu=0.):
  """im uint8 -> float32; renk 0 siyah-beyaz, 1 renkli"""
  im=cv2.LUT(im,LUT);f=im.astype(np.float32);y=(f@np.float32([.3,.59,.11]))[...,None]
  if renk<1:
    bw=y*np.float32([.985,1,1.02]);bw=(bw-118)*1.10+96;c=y+(f-y)*sat;f=bw*(1-renk)+c*renk
  else:f=y+(f-y)*sat
  k0=np.clip(y[...,0]-205,0,255);k=cv2.resize(k0,(f.shape[1]//8,f.shape[0]//8),interpolation=cv2.INTER_AREA);k=cv2.resize(cv2.GaussianBlur(k,(0,0),5),(f.shape[1],f.shape[0]))
  k=np.clip(k-k0*.9,0,255)
  f+=k[...,None]*np.float32([.42,.20,.12] if renk>.5 else [.22,.22,.22])
  return f*(1-koyu) if koyu else f
