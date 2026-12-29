import json,sys,numpy as np,onnxruntime as ort,concurrent.futures as c
from PIL import Image
from sheet import R,get
W=[('kz',1045,'Gri',[0,1]),('kzs',1045,'Siyah',[0]),('zn',1051,'Siyah',[0,1]),('st',1052,'Siyah',[0]),('stg',1052,'Gri',[0]),('zt',1050,'Siyah',[0]),('cr',910,'Lacivert',[0]),('crb',910,'Bordo',[0]),
('ts',863,'Siyah',[0,5]),('tsb',863,'Beyaz',[0]),('sn',757,'Siyah',[0,5]),('snb',757,'Beyaz',[0]),('sr',756,'Siyah',[0]),('srb',756,'Beyaz',[0]),('ka',743,'Pembe',[0,2]),('kal',743,'Lacivert',[1]),('dr',771,'Siyah',[0,1]),
('us',1013,'Gri',[0,4]),('uss',1013,'Siyah',[0]),('sg7',1110,'Siyah',[0]),('sg8',1110,'Beyaz',[0]),('vn',1108,'Siyah',[0]),('vnb',1108,'Beyaz',[0,1]),('kb',1062,'Füme',[0,1]),('kbs',1062,'Siyah',[0,1])]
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
