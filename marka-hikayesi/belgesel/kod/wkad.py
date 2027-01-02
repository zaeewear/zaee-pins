# yatay kadraj onizleme: her planin bas/orta/son karesi, panel dizilimiyle
import sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor as Ex
import kurgu as K
from PIL import Image,ImageDraw
W,H=640,360;J=[]
I=[int(x) for x in sys.argv[2:]] or range(97)
for i in I:
  for n,p in enumerate(K.C[i]['W']):J.append((i,n,p))
def g(a):
  i,n,p=a;q=p['src'];f=q['f'];f='kw/'+f[1]+'.mp4' if isinstance(f,tuple) else f
  w,h=round(p['r'][2]*W)//2*2,round(p['r'][3]*H)//2*2;a_=w/h;x0,x1=p.get('tt',(0,1));dur=K.C[i]['n']*60/76*(x1-x0)
  sp=q['sp'];sp=sp if not isinstance(sp,list) else 1.3
  for j,u in enumerate((.05,.9)):
    z=q['z']*(1.01 if j==0 else 1.065);cw=f'trunc(min(iw,ih*{a_})/{z}/2)*2';ch=f'trunc(min(ih,iw/{a_})/{z}/2)*2'
    vf=f"crop='{cw}':'{ch}':'min(max(0,{q['cx']}*iw-ow/2),iw-ow)':'min(max(0,{q['cy']}*ih-oh/2),ih-oh)',scale={w}:{h}"+(f",eq=gamma={q['gam']}" if 'gam' in q else '')+(',hflip' if q.get('hf') else '')
    subprocess.run(['ffmpeg','-v','error','-y','-threads','1']+([] if f.endswith('jpg') else ['-ss',f'{q["ss"]+dur*sp*u:.2f}'])+['-i',f,'-frames:v','1','-vf',vf,f'on/w{i}_{n}_{j}.jpg'])
with Ex(6) as e:list(e.map(g,J))
I=[i for i in I if K.C[i]['W']];S=Image.new('RGB',(4*W*3//4,((len(I)*2+3)//4)*H*3//4));d=ImageDraw.Draw(S)
for k,i in enumerate(I):
  for j in(0,1):
    F=Image.new('RGB',(W,H))
    for n,p in enumerate(K.C[i]['W']):
      if 'tt' in p and (p['tt'][0]>0)!=(j==1):continue
      try:F.paste(Image.open(f'on/w{i}_{n}_{j}.jpg'),(round(p['r'][0]*W),0))
      except Exception as x:print('yok',i,n,x)
    z=k*2+j;F=F.resize((480,270));S.paste(F,(z%4*480,z//4*270));d.text((z%4*480+4,z//4*270+3),str(i),fill='yellow',stroke_width=3,stroke_fill='black',font_size=24)
S.save(sys.argv[1],quality=86)
