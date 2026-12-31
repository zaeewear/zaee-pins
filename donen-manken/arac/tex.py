from PIL import Image,ImageFilter
import numpy as np
def save(a,n): Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(n); print(n,a.shape)
im=Image.open('p/SG.webp').convert('L');k=1059/700
b=[int(v*k) for v in(185,345,512,560)]
c=im.crop(b); 
c=c.resize((c.width*4,c.height*4),Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))
a=np.asarray(c)/255.; a=np.clip((a-.45)/.1,0,1)
ys,xs=np.where(a>.5); a=a[ys.min()-8:ys.max()+8,xs.min()-8:xs.max()+8]; save(a,'t_zaee.png')
k2=[v*1059/700 for v in (xs.min()/4/1,)]; print('zaee box px', b[0]+xs.min()/4,b[1]+ys.min()/4,b[0]+xs.max()/4,b[1]+ys.max()/4)
im=Image.open('p/BP.webp').convert('L');k=996/700
b=[int(v*k) for v in(295,200,475,835)]
c=im.crop(b);c=c.resize((c.width*3,c.height*3),Image.LANCZOS)
a=np.asarray(c)/255.; a=np.clip((a-.36)/.3,0,1)
save(a,'t_diff.png')
i=Image.open('src/logo.webp').convert('L'); save(1-np.asarray(i)/255.,'t_logo.png')
S=Image.new('L',(1500,1000),90)
for n,x in(('t_zaee.png',0),('t_diff.png',900)):
    q=Image.open(n);q.thumbnail((880 if x==0 else 580,980));S.paste(q,(x,0))
S.save('t.png')
