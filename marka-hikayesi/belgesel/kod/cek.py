import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mot import *
import kurgu as K
MOD=sys.argv[1];W,H=(1920,1080) if MOD=='W' else (1080,1920)
VZ=json.load(open(S+'b1/vo.json')) if os.path.exists(S+'b1/vo.json') else {}
def yol(f,tam):
  if isinstance(f,tuple):return S+'b1/kw/'+f[1]+'.mp4'
  return f
BG=np.float32([11,11,12]);KEMIK=(238,234,226);BORDO=(176,28,52)
# ---------------- yazilar ----------------
from yazilar import YW,YV
Y=YW if MOD=='W' else YV
an_=lambda t:t.get('an','l')
def yaziciz(im,b):
  for t in Y:
    if not(t['a']-.02<=b<t['b']+.55):continue
    gi=(b-t['a']);ci=(b-t['b']);sz=int(t['sz']*H) if MOD=='W' else int(t['sz']*W)
    x=t['x']*W;y=t['y']*H;wd=t.get('wd',100);wg=t.get('wg',800);tr=t.get('tr',0)
    wm=wd[1] if isinstance(wd,tuple) else wd
    if an_(t)=='l':
      tw=yazi(t['t'],sz,wg,wm,tr).shape[1];mx=W*(.975)-x
      if tw>mx:k_=mx/tw;y+=sz*(1-k_)*.9;sz=int(sz*k_)
    if isinstance(wd,tuple):wd=round(float(wd[0]+(wd[1]-wd[0])*ex(gi/t.get('wt',2.2))),1)
    an=t.get('an','l');op=t.get('op',1)
    if t.get('m')=='sil2':
      al=yazi(t['t'],sz,wg,wd,tr);o=min(1,gi/.6)*(1-min(1,max(0,ci/.4)));
      xx=x-(al.shape[1]/2 if an=='c' else al.shape[1] if an=='r' else 0)
      if t.get('gl'):yapis(im,cv2.GaussianBlur(al,(0,0),6),xx,y+1,(0,0,0),.8*max(0,o))
      yapis(im,al,xx,y,t.get('c',KEMIK),op*max(0,o));continue
    ks=t['t'].split(' ');als=[yazi(k,sz,wg,wd,tr) for k in ks];bos=sz*(.24+tr)*(.8+wd/500);tw=sum(a.shape[1]-sz*.08 for a in als)+bos*(len(ks)-1)
    xx=x-(tw/2 if an=='c' else tw if an=='r' else 0)
    for i,a in enumerate(als):
      h=a.shape[0];e=ex((gi-i*t.get('st',.12))/.9);q=io(max(0,ci-i*.05)/.45);dy=(1-e)*h-q*h
      if e>0 and abs(dy)<h:
        d=int(round(dy))
        if d>=0:sub=np.zeros_like(a);sub[d:]=a[:h-d]
        else:sub=np.zeros_like(a);sub[:h+d]=a[-d:]
        if t.get('g',1):yapis(im,cv2.GaussianBlur(sub,(0,0),sz*.07+2),xx,y+2,(0,0,0),.38*op)
        yapis(im,sub,xx,y,t.get('c',KEMIK),op)
      xx+=a.shape[1]-sz*.08+bos
def altyazi(im,t):
  if MOD!='V':return
  for a,b,tx in VZ.get('alt',[]):
    if a<=t<b:
      L=tx.split('\n');sz=46
      for i,l in enumerate(L):
        al=yazi(l,sz,650,100);x=(W-al.shape[1])/2;y=H*.795+i*58;g_=np.pad(al,40);yapis(im,np.clip(cv2.GaussianBlur(g_,(0,0),14)*1.9,0,1),x-40,y-39,(0,0,0),.62);yapis(im,np.clip(cv2.GaussianBlur(g_,(0,0),4)*1.7,0,1),x-40,y-39,(0,0,0),.75);yapis(im,al,x,y,(250,248,243),min(1,(t-a)/.12+.2))
# ---------------- sahneler ----------------
def karanlik():return np.full((H,W,3),BG,np.float32)
_dt=None
def logoyer():
  global _dt
  if _dt is None:
    d=cv2.distanceTransform((LOGO>.5).astype(np.uint8),cv2.DIST_L2,5);h,w=d.shape;d[:,:int(w*.3)]=0;d[:,int(w*.75):]=0;y,x=np.unravel_index(d.argmax(),d.shape);_dt=(x/w,y/h)
  return _dt
def logomaske(w,px=.5,py=.5,sabit=None):
  """w piksel genislikte logo; sabit=(u,v): bu logo noktasi ekranda ayni yerde kalir"""
  k=w/LOGO.shape[1];h=LOGO.shape[0]*k
  A=np.float32([[1/k,0,-(W*px-w/2)/k],[0,1/k,-(H*py-h/2)/k]])
  if sabit:
    u,v,sx,sy=sabit;A=np.float32([[1/k,0,u*LOGO.shape[1]-sx/k],[0,1/k,v*LOGO.shape[0]-sy/k]])
  L=LOGO if k>=.9 else cv2.resize(LOGO,None,fx=k*1.5,fy=k*1.5,interpolation=cv2.INTER_AREA)
  if k<.9:
    q=L.shape[1]/LOGO.shape[1];A*=q
  return np.clip(cv2.warpAffine(L,A,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP),0,1)
_web={}
def web(n,w):
  if (n,w) not in _web:
    im=cv2.cvtColor(cv2.imread(S+f'b1/web/{n}-uzun.png'),cv2.COLOR_BGR2RGB);k=w/im.shape[1];_web[(n,w)]=(cv2.resize(im,(w,int(im.shape[0]*k)),interpolation=cv2.INTER_AREA),k)
  return _web[(n,w)]
def kaydir(im,y,h):
  y=max(0,min(y,im.shape[0]-h-2));i=int(y);f=y-i;return cv2.addWeighted(im[i:i+h],1-f,im[i+1:i+1+h],f,0)
_dv=None
def duvar(u):
  global _dv
  nx,ny=(36,11) if MOD=='W' else (16,16);cw,ch=(216,384)
  if _dv is None:
    at={149,422,684,676,185,303,454,308,7,8};L=[i for i in range(711) if i not in at and os.path.exists(S+f'th/{i:03d}.jpg')];random.Random(4).shuffle(L)
    cx,cy=nx//2,ny//2;kn=[270,283,297,317,274,199,227,106,139,96,77,36,112,220,228,244,260,272,276,284,120,388,224,340,128,152,288,372,7];L=[x for x in L if x not in kn]
    BAS=[160,24,148,180,80,44,108,212,300,256,32,164,140,196,264];gor=[];M_=[]   # ayni kapak iki kez girmez
    for v_ in BAS+L:
      g_=cv2.imread(S+f'th/{v_:03d}.jpg',0)
      if g_ is None:continue
      g_=cv2.resize(g_,(9,8),interpolation=cv2.INTER_AREA);h_=(g_[:,1:]>g_[:,:-1]).ravel()
      if any((h_!=o_).sum()<=7 for o_ in gor):continue
      gor.append(h_);M_.append(v_)
    L=M_;print('duvar',len(L),'farkli kapak')
    for q_,v_ in zip([(r_,c_) for r_ in(0,-1,1) for c_ in(0,-1,1,-2,2)],BAS):
      if v_ in L:k_=L.index(v_);z_=(cy+q_[0])*nx+cx+q_[1];L[k_],L[z_]=L[z_],L[k_]
    c=np.zeros((ny*ch,nx*cw,3),np.uint8)+11
    for k in range(nx*ny):
      im=cv2.imread(S+f'th/{L[k]:03d}.jpg')
      if im is None:continue
      h,w=im.shape[:2];a=(cw-8)/(ch-8);q=(min(w,h*a),min(h,w/a));x,y=int((w-q[0])/2),int((h-q[1])/2)
      r,s_=divmod(k,nx);c[r*ch+4:(r+1)*ch-4,s_*cw+4:(s_+1)*cw-4]=cv2.cvtColor(cv2.resize(im[y:y+int(q[1]),x:x+int(q[0])],(cw-8,ch-8),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)
    py=[c]
    while py[-1].shape[1]>1400:py.append(cv2.pyrDown(py[-1]))
    _dv=(py,(cx+.5)*cw,(cy+.5)*ch)
  py,cx,cy=_dv;e=io(min(1,u/.85));k0=(H/ch)*1.02;k1=max(W/(nx*cw),H/(ny*ch))*1.02;k=np.exp(np.log(k0)*(1-e)+np.log(k1)*e)*(1-.02*u)
  k=max(k,k1/1.02);l=0
  while l<len(py)-1 and k*2**(l+1)<=1.01:l+=1
  q=2**l;hw,hh=W/2/k,H/2/k;X=min(max(cx,hw),nx*cw-hw);YY=min(max(cy,hh),ny*ch-hh)
  A=np.float32([[1/k/q,0,(X-hw)/q],[0,1/k/q,(YY-hh)/q]])
  return cv2.warpAffine(py[l],A,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
def dikbul(im,px):
  n=int(px)
  return im if n<3 else cv2.blur(im,(1,min(n,121)))
def sahne(i,cik):
  c=K.C[i];t0=int(round(c['a']*B*FPS));t1=int(round((c['a']+c['n'])*B*FPS));N=t1-t0;dur=N/FPS
  PS=c['W'] if MOD=='W' else c['V'];KY=[]
  for p in PS:
    x,y,w,h=p['r'];X0,Y0,X1,Y1=round(x*W),round(y*H),round((x+w)*W),round((y+h)*H);a,b=p.get('tt',(0,1));src=dict(p['src']);src['f']=yol(src['f'],X1-X0>.55*W)
    KY.append([p,(X0,Y0,X1,Y1),a,b,src,None])
  ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','12288',cik],stdin=subprocess.PIPE)
  for n in range(N):
    u=n/N;t=n/FPS;b=t/B;ab=(t0+n)/FPS/B
    im=np.empty((H,W,3),np.uint8);im[:]=(11,11,12)
    for q in KY:
      p,(X0,Y0,X1,Y1),a,e,src,ky=q
      if not(a<=u<e):continue
      if ky is None:
        for z in KY:
          if z[5] is not None and z[3]<=u:z[5].kapat();z[5]=None
        ky=q[5]=Kay(src,X1-X0,Y1-Y0,dur*(e-a))
      g=ky.al(t-a*dur);i_=p['i'];d=b-p['d']+.07;pw,ph=X1-X0,Y1-Y0
      if i_ in('yukari','asagi'):
        v=ex(d/.95);v2=ex((d-.05)/.95);o=(1-v)*ph;sg=1 if i_=='yukari' else -1;g=dikbul(g,(v-v2)*ph*.5);o=int(round(o))
        if o<ph:
          if sg>0:im[Y0+o:Y1,X0:X1]=g[:ph-o]
          else:im[Y0:Y1-o,X0:X1]=g[o:]
      elif i_=='kepenk':
        v=io(d/2.6);o=int((1-v)*ph);im[Y0+o if 0 else Y0:Y1,X0:X1]=g
        if o>0:
          k=np.arange(o);ser=(26+16*np.abs(((k+v*ph)%34)/17-1)).astype(np.uint8);im[Y0:Y0+o,X0:X1]=ser[:,None,None];im[max(Y0,Y0+o-5):Y0+o,X0:X1]=70
      else:im[Y0:Y1,X0:X1]=g
    duz=False
    if c.get('web'):
      n_='desk' if MOD=='W' else 'mob';wi,k=web(n_,W);v=io(u/.95);y0,y1=(222,1210) if MOD=='W' else (305,1560);im=kaydir(wi,(y0+(y1-y0)*v)*k,H).copy();duz=True
    if c.get('mob') and MOD=='W':
      X0,X1,Y0,Y1=round(.665*W),round(.935*W),round(.08*H),round(.92*H);wi,k=web('mob',X1-X0);o=int((1-ex((b-.15)/.95))*(H-Y0));g=kaydir(wi,(305+1250*io((u-.2)/.8))*k,Y1-Y0)
      if Y0+o<Y1:im[Y0+o:Y1,X0:X1]=g[:Y1-Y0-o]
    if c.get('duvar'):im=duvar(u)
    if c.get('vur'):
      z=1+.055*(1-ex(b/.55))
      if z>1.001:im=cv2.warpAffine(im,np.float32([[1/z,0,W/2*(1-1/z)],[0,1/z,H/2*(1-1/z)]]),(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
    r=c.get('renk',1)
    if 'renkac' in c:
      r=io(b/c['renkac']) if r==1 else io((b-c['renkac']*.45)/(c['renkac']*.55))
    f=im.astype(np.float32) if duz else grade(im,r)
    if duz:f=f*.94
    if not(c.get('siyah') or c.get('son')):f+=tane(H,W,t0+n)[...,None]*(.55 if duz else 1)
    if c.get('gir'):f*=io(b/c['gir'])
    if c.get('koyul'):f*=1-io((b-c['n']+c['koyul'])/c['koyul'])*.92
    if c.get('logo')=='pencere':
      w0=W*(.80 if MOD=='W' else .90);lx,ly=logoyer();w=w0*(1+.07*u);z=max(0,(b-3.1)/.9)
      hh=w*LOGO.shape[0]/LOGO.shape[1];sx,sy=W/2+(lx-.5)*w,H/2+(ly-.5)*hh;w*=np.exp(4.6*z**2.2)
      m=logomaske(w,sabit=(lx,ly,sx,sy))
      if z>.93:m=np.maximum(m,min(1,(z-.93)/.06))
      m=m*ex(b/.15+.1);f=f*m[...,None]+BG*(1-m[...,None])
    if c.get('son'):f=son(b,t0+n)
    yaziciz(f,ab);altyazi(f,(t0+n)/FPS)
    if c.get('son'):f*=1-io((b-(c['n']-2.2))/2)
    ff.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
  for q in KY:
    if q[5] is not None:q[5].kapat()
  ff.stdin.close();ff.wait()
_sk=None
def son(b,n):
  global _sk
  f=karanlik();w=W*(.40 if MOD=='W' else .74);py=.315 if MOD=='W' else .30
  if b<4:
    if _sk is None:_sk=Kay(dict(f=S+'rl/426.mp4',ss=8.0,sp=.4,z=1.1),W,H,4*B)
    im=grade(_sk.al(b*B),1);e=ex(b/1.6);ww=w*(1+2.2*(1-e));r=io((b-1.6)/2);m=logomaske(ww,py=py+(.5-py)*(1-e))[...,None];ic=im*(1-r)+np.float32(KEMIK)*r;f=f*(1-m)+ic*m
  else:
    m=logomaske(w*(1+.0025*(b-4)),py=py)[...,None];f=f*(1-m)+np.float32(KEMIK)*m
  return f
if __name__=='__main__':
  out=S+f'b1/p{MOD}/';os.makedirs(out,exist_ok=True)
  for a in sys.argv[2].split(','):
    sahne(int(a),out+f'{int(a):03d}.tmp.mp4');os.replace(out+f'{int(a):03d}.tmp.mp4',out+f'{int(a):03d}.mp4')
