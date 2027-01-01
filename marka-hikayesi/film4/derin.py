import numpy as np,torch,os
from PIL import Image,ImageOps
from transformers import pipeline
from plan import *
os.makedirs('d',exist_ok=True);p=pipeline('depth-estimation',model='depth-anything/Depth-Anything-V2-Small-hf')
for c in C:
  if c[1] and c[1].endswith('.jpg'):
    im=ImageOps.exif_transpose(Image.open(c[1])).convert('RGB');im.thumbnail((1200,1200));d=p(im)['predicted_depth'].squeeze().numpy().astype('f4')
    np.save('d/'+os.path.basename(c[1])+'.npy',(d-d.min())/(d.max()-d.min()));print(c[1],d.shape)
