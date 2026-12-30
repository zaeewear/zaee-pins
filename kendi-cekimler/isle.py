import sys,glob,numpy as np,cv2,onnxruntime as o
from PIL import Image,ImageOps
U=glob.glob('/root/.claude/uploads/*/')[0]
so=o.SessionOptions();so.intra_op_num_threads=2;S=o.InferenceSession('m/g.onnx',so)
def sr(a):
  h,w=a.shape[:2];T,P=256,12;out=np.zeros((h*4,w*4,3),np.float32);b=np.pad(a,((P,P+T),(P,P+T),(0,0)),'reflect')
  for y in range(0,h,T):
    for x in range(0,w,T):
      r=S.run(None,{'input':b[y:y+T+2*P,x:x+T+2*P].transpose(2,0,1)[None]})[0][0].transpose(1,2,0)[P*4:-P*4,P*4:-P*4]
      hh,ww=min(T,h-y),min(T,w-x);out[y*4:(y+hh)*4,x*4:(x+ww)*4]=r[:hh*4,:ww*4]
  return out.clip(0,1)
def dust(a,ex=()):
  g=(a.max(2)*255).astype(np.uint8);s=a.shape[1]/1000
  k=cv2.getStructuringElement(2,(int(13*s)|1,)*2);th=cv2.subtract(g,cv2.morphologyEx(g,cv2.MORPH_OPEN,k))
  big=(g>150).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(big)
  emb=np.isin(l,[i for i in range(1,n) if st[i,4]>900*s*s]).astype(np.uint8);emb=cv2.dilate(emb,np.ones((int(14*s),)*2))
  m=((th>16)&(emb==0)).astype(np.uint8)
  n,l,st,_=cv2.connectedComponentsWithStats(m);m=np.isin(l,[i for i in range(1,n) if 3<=st[i,4]<350*s*s]).astype(np.uint8)
  for x0,y0,x1,y1 in ex:
    H,W=g.shape;q=np.zeros_like(m);q[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]=1;m|=q&(th>15)
  m=cv2.dilate(m,np.ones((5,5)));r=cv2.inpaint((a*255).astype(np.uint8),m,4,cv2.INPAINT_TELEA).astype(np.float32)/255
  rng=np.random.default_rng(1);no=rng.normal(0,.008,g.shape)[...,None];return np.where(m[...,None]>0,(r+no).clip(0,1),a).astype(np.float32)
def grade(a,wb,con,cl,vig):
  mx,mn=a.max(2),a.min(2);m=(mx>np.quantile(mx,.6))&(mx<.97)&((mx-mn)<.22)
  if wb and m.sum()>5000:g=a[m].mean(0);a=a*(1+wb*(g.mean()/g-1))
  lab=cv2.cvtColor(a.clip(0,1).astype(np.float32),cv2.COLOR_RGB2LAB);L=lab[...,0]/100
  lo,hi=np.quantile(L,.003),np.quantile(L,.998);L=((L-lo*.8)/(max(hi,.8)-lo*.8)).clip(0,1)
  c=cv2.createCLAHE(1.8,(6,6)).apply((L*65535).astype(np.uint16)).astype(np.float32)/65535;L=L*(1-cl)+c*cl
  L=L*(1-con)+L*L*(3-2*L)*con
  h,w=L.shape;y,x=np.mgrid[0:h,0:w];d=np.hypot((x/w-.5)*1.1,(y/h-.5)*1.1);L*=1-vig*np.clip((d-.3)/.48,0,1)**1.6
  lab[...,0]=L.clip(0,1)*100;return cv2.cvtColor(lab,cv2.COLOR_LAB2RGB).clip(0,1)
def pro(src,box,name,rot=0,W=2000,wb=0,con=.3,cl=.3,vig=.22,mix=.7,du=None,inw=850,save=True):
  i=ImageOps.exif_transpose(Image.open(glob.glob(U+src+'*')[0] if '.png' not in src else src)).convert('RGB')
  s=1 if '.png' in src else max(i.size)/2000
  i=i.crop([round(v*s) for v in box]);i=i.rotate(rot,expand=True) if rot else i
  a=np.asarray(i).astype(np.float32)/255
  if du is not None:a=dust(a,du)
  H=round(W*a.shape[0]/a.shape[1]);b=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4).clip(0,1)
  q=cv2.resize(a,(inw,round(inw*a.shape[0]/a.shape[1])),interpolation=cv2.INTER_AREA) if a.shape[1]>inw else a
  r=cv2.resize(sr(q),(W,H),interpolation=cv2.INTER_AREA)
  sg=W/250;z=cv2.GaussianBlur(b,(0,0),sg)+mix*(r-cv2.GaussianBlur(r,(0,0),sg))+(1-mix)*(b-cv2.GaussianBlur(b,(0,0),sg))
  z=grade(z.clip(0,1),wb,con,cl,vig);z=(z+.35*(z-cv2.GaussianBlur(z,(0,0),1.3))).clip(0,1)
  out=Image.fromarray((z*255+.5).astype(np.uint8))
  if save:out.save(f'pro/{name}.jpg',quality=92,subsampling=0,optimize=True)
  print(name,a.shape[1],out.size,flush=True);return out
J=[lambda:pro('5781',(0,312,1125,2000),'01-kamuflaj',wb=.9,vig=.3),
lambda:pro('3996',(130,575,1080,2000),'03-with-zaee-kol',vig=.3,du=()),
lambda:pro('da7f',(110,190,1125,1860),'05-kapuson-motif',wb=.3,du=((.78,.12,1,.30),),con=.45),
lambda:pro('8aa2',(260,0,1460,1500),'06-ham-paca'),
lambda:pro('08b1',(0,0,2000,1500),'07-zimba-cep',rot=-90),
lambda:pro('258a',(420,440,1410,1100),'08-zimba-yakin',rot=-90),
lambda:pro('6a3c',(250,40,1250,1250),'09-zemin-kombin'),
lambda:pro('ab06',(330,690,1203,2000),'10-kot-masasi'),
lambda:pro('a2ce',(40,440,880,1700),'11-mavi-nakis'),
lambda:pro('2b5c',(0,0,2000,1125),'04a',wb=.3,du=(),con=.45,vig=.15),
lambda:pro('da7f',(240,190,1125,1860),'04b',rot=90,wb=.3,du=((0,0,.45,.35),),con=.45,vig=.15),
lambda:pro('k_e14a_390.png',(0,100,576,964),'12-makine-motif',W=1600,wb=.4,mix=.9),
lambda:pro('k_9576_90.png',(0,160,576,1024),'13-makine-godbless',W=1600,wb=.4,mix=.9),
lambda:pro('k_cc6d_30.png',(0,150,576,1014),'14-script-masa',W=1600,wb=.3,mix=.9)]
if __name__=='__main__':
  for n,j in enumerate(J):
    if n%2==int(sys.argv[1]):j()
