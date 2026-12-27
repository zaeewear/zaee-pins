import numpy as np
from m import *
for i,(n) in enumerate(('buz','gri')):
    r,a,s=jeans(n,430); print(n,a.shape); np.savez('k/j_'+n+'.npz',r=r.astype('f2'),a=a.astype('f2'),s=s.astype('f2'))
    o=np.full(r.shape,(200,230,200),'f4'); o=r*a[...,None]+o*(1-a[...,None]); o[...,0]+=s*60
    Image.fromarray(np.clip(o,0,255).astype('u1')).crop((0,0,o.shape[1],620)).save(f'k/j{i}.png')
    for y in (180,240,300,360,420): x=np.where((a[y]>.5)&(s[y]<.3))[0]; print(y,x.min() if len(x) else 0,x.max() if len(x) else 0)
A=[Image.open(f'k/j{i}.png') for i in(0,1)]; S=Image.new('RGB',(A[0].width+A[1].width,620)); S.paste(A[0],(0,0)); S.paste(A[1],(A[0].width,0)); S.save('k/j.png')
