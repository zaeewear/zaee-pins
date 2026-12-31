import onnxruntime as ort,numpy as np,cv2,json
from PIL import Image
A=json.load(open('w/aday8.json'));o=ort.SessionOptions();o.intra_op_num_threads=4;o.enable_cpu_mem_arena=False
S=ort.InferenceSession('m/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx',o);n=S.get_inputs()[0].name
for k in('u5_0','u61_0','u157_0'):
    i=np.asarray(Image.open(A[k][0]).convert('RGB'));z=cv2.resize(i,(1024,1024),interpolation=3)/255.
    m=S.run(None,{n:((z-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f')})[-1][0,0];m=1/(1+np.exp(-m)) if m.min()<-.01 or m.max()>1.01 else m
    np.save(f'd8/{k}_m.npy',m.astype('f'));print(k)
