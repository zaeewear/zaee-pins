import sys,numpy as np,onnxruntime as ort
from PIL import Image
s=ort.InferenceSession(sys.argv[1]); 
for n in sys.argv[2:]:
    im=Image.open(n+'_3840.webp').convert('RGB'); a=np.asarray(im.resize((1024,1024),3),np.float32)/255-0.5
    m=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None].astype('f')})[0][0,0]; m=(m-m.min())/(m.max()-m.min())
    al=Image.fromarray((m*255).astype('u1')).resize(im.size,3); im.putalpha(al); im.save(n+'.png')
    bg=Image.new('RGBA',im.size,(120,200,120,255)); bg.alpha_composite(im); bg.thumbnail((900,1200)); bg.convert('RGB').save(n+'_p.jpg'); print(n,im.size)
