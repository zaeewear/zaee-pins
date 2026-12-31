import json,sys,numpy as np,onnxruntime as ort,concurrent.futures as c
from PIL import Image
from sheet import R,get
W=[('va',833,'Koyu Kahverengi',[0,1]),('vk',833,'Kiremit',[0,1]),('mb',835,'Beyaz',[0]),('ms',835,'Siyah / Beyaz',[0,1]),('me',835,'Eskitme Beyaz',[0]),('vg',831,'Gök Mavi',[0]),('vm',831,'Mürdüm',[0]),('cs',485,'Siyah / Beyaz',[0]),('cb',485,'Bej',[0,3]),('lb',542,'Beyaz',[0,1]),('lm',542,'Açık Mavi',[1]),('ka',1098,'Desen 01',[0]),('kg',1098,'Desen 04',[0]),('bg',1097,'Gümüş',[0]),('bd',1097,'Desen 03',[0]),('pt',922,'Turuncu',[0]),('py',922,'Çam Yeşili',[0]),('pa',922,'Altın Sarısı',[0]),('pr',922,'Bordo',[0]),('cn',924,'Siyah',[0]),('cp',924,'Pembe',[0]),('sb',1018,'Bordo',[0]),('sl',1018,'Lacivert',[0]),('zk',1044,'Siyah',[0])]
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
