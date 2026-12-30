import json,sys,numpy as np,onnxruntime as ort,concurrent.futures as c
from PIL import Image
from sheet import R,get
W=[('dt',352,'Sütlü Kahve',[0,4]),('ds',352,'Siyah',[5]),('bo',300,'Siyah',[0,5]),('vi',247,'Vişne',[0]),('ak',247,'Acı Kahve',[0]),('il',1094,'Siyah',[0,1]),('mi',210,'Siyah',[0,3]),
('pk',387,'Kahverengi',[0,2]),('pb',387,'Bej',[1]),('dp',840,'Kahverengi',[0,2]),('gu',837,'Soğuk Bej',[0,1]),('wl',598,'Haki Bej',[0,5]),('kt',592,'Haki Yeşil',[0,1]),
('ct',1093,'Kamuflaj',[1,2,3]),('cc',997,'Siyah',[0,1]),('cf',997,'Füme',[1]),('cg',1066,'Gri',[0]),('kk',1109,'Kamuflaj',[0]),('kj',1109,'Haki Bej',[0]),('ky',1109,'Haki Yeşil',[0]),('kw',883,'Kamuflaj',[0,4]),('bt',1004,'Taşlı',[0])]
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
