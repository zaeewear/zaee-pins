import sys,subprocess
from PIL import Image,ImageDraw
m,out,n=sys.argv[1],sys.argv[2],int(sys.argv[3]);ids=sys.argv[4].split(',')
w,h=(480,270) if m=='W' else (216,384);cols=(1920 if m=='W' else 1944)//w
T=[]
for i in ids:
  f=f'b1/p{m}/{int(i):03d}.mp4';N=int(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',') or 1)
  pick=[int(N*(k+.5)/n) for k in range(n)]
  b=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',"select='"+'+'.join(f'eq(n,{p})' for p in pick)+f"',scale={w}:{h},format=rgb24",'-vsync','0','-f','rawvideo','-'],capture_output=True).stdout
  for k in range(len(b)//(w*h*3)):T.append((f'{i}:{pick[k]}',Image.frombytes('RGB',(w,h),b[k*w*h*3:(k+1)*w*h*3])))
S=Image.new('RGB',(cols*w,-(-len(T)//cols)*h));d=ImageDraw.Draw(S)
for k,(l,im) in enumerate(T):S.paste(im,(k%cols*w,k//cols*h));d.text((k%cols*w+4,k//cols*h+2),l,fill='yellow',stroke_width=2,stroke_fill='black',font_size=15)
S.save(out,quality=90)
