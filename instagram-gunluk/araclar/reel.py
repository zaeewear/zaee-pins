import sys,subprocess,numpy as np,shutil
from PIL import Image,ImageFilter
D,out=sys.argv[1:3];FF=shutil.which('ffmpeg')
if not FF:
  import imageio_ffmpeg;FF=imageio_ffmpeg.get_ffmpeg_exe()
W,H,fps,hold,tr=1080,1920,30,2.1,.33
PA=Image.open('paper.png').convert('RGB').resize((W,H))
from PIL import ImageChops
def fr(i):
  a=Image.open(f'{D}/{i}.jpg').convert('RGB')
  m=np.asarray(a)[:60].reshape(-1,3).mean(0)*.93
  c=ImageChops.multiply(Image.new('RGB',(W,H),tuple(int(min(255,v*1.04)) for v in m)),PA)
  w,h,b=920,1150,14;x,y=(W-w)//2,250
  s=Image.new('L',(W,H),0);s.paste(95,(x-b,y-b+14,x+w+b,y+h+b+14));c.paste((40,36,30),(0,0),s.filter(ImageFilter.GaussianBlur(18)))
  c.paste((251,250,246),(x-b,y-b,x+w+b,y+h+b));c.paste(a.resize((w,h),Image.LANCZOS),(x,y));return np.asarray(c)
P=[fr(i) for i in range(1,8)]
p=subprocess.Popen([FF,'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',out],stdin=subprocess.PIPE)
for i,a in enumerate(P):
  for _ in range(int(hold*fps)): p.stdin.write(a.tobytes())
  if i<6:
    n=int(tr*fps)
    for k in range(1,n):
      t=k/n;t=1-(1-t)**3;x=int(W*t);p.stdin.write(np.ascontiguousarray(np.concatenate([a[:,x:],P[i+1][:,:x]],1)).tobytes())
p.stdin.close();p.wait()
Image.fromarray(np.concatenate([P[0],P[2],P[4]],1)).resize((1080,640)).save('t/reel.jpg')
