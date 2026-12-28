import sys,json,io,subprocess,time,os
import numpy as np
from PIL import Image
S=sys.argv[1]; G={x[0]:x for x in json.load(open(S+'/site/g.json'))}
sel=sys.argv[2].split(',')
from rembg import new_session,remove
ses=new_session('birefnet-portrait')
from pymatting import estimate_foreground_ml
for k in sel:
    i,c=map(int,k.split('-')); t=time.time()
    u=G[i][3][c].replace('/1080/','/3840/')
    b=subprocess.run(['curl','-s','-m','60',u],capture_output=True).stdout
    im=Image.open(io.BytesIO(b)).convert('RGB')
    if im.height>2400: im=im.resize((round(im.width*2400/im.height),2400),Image.LANCZOS)
    im.save(f'{S}/src/{k}.png',compress_level=1)
    a=np.asarray(remove(im,session=ses,only_mask=True)).astype(float)/255
    f=estimate_foreground_ml(np.asarray(im)/255.,a)
    o=np.asarray(im)/255.; m=(a>.97)[...,None]; f=np.where(m,o,f)
    Image.fromarray((np.dstack([f,a]).clip(0,1)*255+.5).astype('uint8')).save(f'{S}/cut/{k}.png',compress_level=1)
    print(k,im.size,round(time.time()-t,1),flush=True)
