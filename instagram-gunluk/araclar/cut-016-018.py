import json,sys,numpy as np,onnxruntime as ort,concurrent.futures as c
from PIL import Image
from sheet import R,get
W=[('nb',338,'Siyah',[0,1]),('nr',338,'Bordo',[0,1]),('jp',1085,'Siyah',[0]),('sy',842,'Bordo',[0,1]),('tb',940,'Siyah',[1]),('tw',940,'Beyaz',[1]),('tm',940,'Saks Mavi',[1]),('ak',1038,'Siyah',[0]),('af',1038,'Füme',[1]),
('ds',5,'Bordo',[0]),('dg',5,'Gece Mavi',[0]),('at',233,'Haki Yeşil',[0]),('vs',996,'Siyah',[0]),('vb',996,'Bordo',[0]),('vw',996,'Beyaz',[0]),('zs',1021,'Siyah / Beyaz',[0,1]),('zb',1021,'Bordo',[0]),('ss',1095,'Siyah',[0]),('sb',1095,'Bordo',[0]),('sl',1095,'Lacivert',[0]),
('bh',358,'Haki 02',[0]),('bk',358,'Kahverengi',[0]),('bt',358,'Kiremit',[2]),('uf',604,'Füme',[0,1]),('uv',604,'Vıntage Lacivert',[0,2]),('de',1043,'Siyah Eskitme',[0]),('dk',1043,'Kobalt Mavi',[0]),('da',1043,'Acı Kahve',[0]),('km',1077,'Kamuflaj',[0])]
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
