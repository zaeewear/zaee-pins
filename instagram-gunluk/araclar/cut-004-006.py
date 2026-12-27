import json,sys,numpy as np,onnxruntime as ort,concurrent.futures as c
from PIL import Image
from sheet import R,get
W=[('sg',1003,'Mavi',[0,1,2]),('sl',1040,'Kahverengi',[0]),('slm',1040,'Mavi',[0]),('slf',1040,'Füme',[0]),('yp',1041,'Pembe',[0,1]),('im',1096,'Bordo',[0,1]),('fa',153,'Siyah / Beyaz',[1]),
('ak',1077,'Siyah Eskitme',[0]),('akh',1077,'Haki Yeşil',[0]),('yi',1036,'Eskitme Mavi',[0,2,3]),('ba',1061,'Koyu Mavi',[0,1]),('wl',1074,'Mavi',[0,1]),('kd',1107,'Siyah',[0,1]),
('sc',1031,'Siyah / Beyaz',[0]),('br',1050,'Siyah',[0]),('zs',1058,'Siyah',[0]),('scg',961,'Gri',[0,1]),('scm',961,'Mürdüm',[0,1]),('bz',1045,'Koyu Kırmızı',[0]),('bs',1005,'Lacivert',[0,1]),('da',1103,'Siyah Eskitme',[0,1,2])]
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
