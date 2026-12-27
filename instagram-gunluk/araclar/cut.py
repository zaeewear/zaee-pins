import json,numpy as np,onnxruntime as ort,concurrent.futures as c
from PIL import Image
from sheet import R,S,get
W=[('zip',1035,'Gri',[0,1,2,3]),('tri',971,'Bordo',[0,1,2,3]),('mot',1037,'Acı Kahve',[0,1,2,3]),('jean',995,'Vıntage Lacivert',[0,1,2,3]),('kum',0,'Çikolata',[0,1,2,3]),('kumb',0,'Buğday',[0,1,2,3])]
J=[]
for k,i,col,ns in W:
  v=next(v for v in R[i]['v'] if col in v['o'] and v['im'])
  J+=[(f'{k}{n}',v['im'][n]) for n in ns if n<len(v['im'])]
def dl(j): get(j[1],2560).save(f'src/{j[0]}.png')
with c.ThreadPoolExecutor(8) as p:list(p.map(dl,J))
s=ort.InferenceSession('isnet.onnx');n=s.get_inputs()[0].name
for k,_ in J:
  a=Image.open(f'src/{k}.png');x=np.asarray(a.resize((1024,1024),Image.LANCZOS),np.float32);x=(x/max(x.max(),1)-.5)
  m=s.run(None,{n:x.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min())
  m=np.clip((m-.12)/.76,0,1)
  M=Image.fromarray((m*255).astype('uint8')).resize(a.size,Image.LANCZOS);a.putalpha(M);a.save(f'cut/{k}.png');print(k,a.size,flush=True)
