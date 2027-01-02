import json,sys,numpy as np,onnxruntime as ort,concurrent.futures as c
from PIL import Image
from sheet import R,get
W=[('ks',1004,'Siyah',[0,1]),('kb',1004,'Beyaz',[0]),('kk',1004,'Kahverengi',[0]),('ry',1006,'Yeşil',[0,1]),('al',1007,'Lacivert',[0]),('ak',1007,'Kahverengi',[0]),('mb',6,'Bordo',[0]),('mw',6,'Beyaz',[0]),('sf',1082,'Siyah',[0])]
J=[]
for k,i,col,ns in W:
  v=next(v for v in R[i]['v'] if col in v['o'] and v['im'] and v['st']>0)
  J+=[(f'{k}{n}',v['im'][n]) for n in ns if n<len(v['im'])]
part=int(sys.argv[1]);J=J[part::3]
def dl(j): get(j[1],2560).save(f'src/{j[0]}.png')
with c.ThreadPoolExecutor(8) as p:list(p.map(dl,J))
o=ort.SessionOptions();o.intra_op_num_threads=2
s=ort.InferenceSession('isnet.onnx',o);n=s.get_inputs()[0].name
for k,_ in J:
  a=Image.open(f'src/{k}.png');x=np.asarray(a.resize((1024,1024),Image.LANCZOS),np.float32);x=(x/max(x.max(),1)-.5)
  m=s.run(None,{n:x.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min())
  m=np.clip((m-.12)/.76,0,1)
  a.putalpha(Image.fromarray((m*255).astype('uint8')).resize(a.size,Image.LANCZOS));a.save(f'cut/{k}.png',compress_level=1);print(k,end=' ',flush=True)
