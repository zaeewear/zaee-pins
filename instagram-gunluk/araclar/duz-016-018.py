import numpy as np
from PIL import Image,ImageDraw
def dolu(al):
  b=Image.fromarray(((al>60)*255).astype('uint8'));b2=Image.new('L',(b.width+2,b.height+2));b2.paste(b,(1,1));ImageDraw.floodfill(b2,(0,0),128)
  return np.asarray(b2)[1:-1,1:-1]!=128
a=Image.open('cut/dg0.png');m=np.asarray(a.getchannel('A')).copy();ys=np.where((m>40).any(1))[0];t,b=ys[0],ys[-1];H=int(t+(b-t)*.845)
g=dolu(m[:H]);print('dg dolan',(g&(m[:H]<200)).sum());m[:H][g]=np.maximum(m[:H][g],255*(m[:H][g]<200)+m[:H][g]*(m[:H][g]>=200))
a.putalpha(Image.fromarray(m));a.crop((0,0,a.width,H)).save('cut/dg0k.png')
a=Image.open('cut/jp0.png');m=np.asarray(a.getchannel('A')).copy();ys=np.where((m>40).any(1))[0];t,b=ys[0],ys[-1]
r=np.where(m[int(t+(b-t)*.15)]>128)[0];print(r[0],r[-1]);m[t:int(t+(b-t)*.13),r[0]:r[-1]]=255
a.putalpha(Image.fromarray(m));a.save('cut/jp0k.png')
for k,f in (('jp0',.13),('bk0',.10),('dv0',0),('bh0',0)):
  a=Image.open(f'cut/{k}.png');m=np.asarray(a.getchannel('A')).copy();ys=np.where((m>40).any(1))[0];t,b=ys[0],ys[-1];e=int(t+(b-t)*.32)
  top=m[t:e];top[top>45]=255
  if f:
    r=np.where(m[int(t+(b-t)*.14)]>128)[0];m[t:int(t+(b-t)*f),r[0]:r[-1]]=255
  a.putalpha(Image.fromarray(m));a.save(f'cut/{k}k.png')
# dk0: soluk sağ el, aynı pozdaki de0 maskesiyle tamamlanır
a=Image.open('cut/dk0.png');m=np.asarray(a.getchannel('A')).copy();d=np.asarray(Image.open('cut/de0.png').getchannel('A').resize(a.size))
ys=np.where((m>40).any(1))[0];t,b=ys[0],ys[-1];e=int(t+(b-t)*.32)
m[:e]=np.maximum(m[:e],d[:e]);top=m[:e];top[top>45]=255
a.putalpha(Image.fromarray(m));a.save('cut/dk0k.png')
