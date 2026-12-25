import os,sys,time,numpy as np,cv2,onnxruntime as ort
so=ort.SessionOptions();so.intra_op_num_threads=4;so.enable_cpu_mem_arena=False
s=ort.InferenceSession('biref.onnx',so,providers=['CPUExecutionProvider']);n=s.get_inputs()[0].name
for f in sys.argv[1:]:
    t=time.time();i=cv2.imread(f'src/{f}.webp')[:,:,::-1];h,w=i.shape[:2]
    x=cv2.resize(i,(1024,1024),interpolation=cv2.INTER_AREA).astype('f4')/255
    x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f4')
    y=s.run(None,{n:x})[-1][0,0];y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1 else y
    m=cv2.resize(y,(w,h),interpolation=cv2.INTER_CUBIC)
    m=cv2.ximgproc.guidedFilter(i,m,6,1e-4) if hasattr(cv2,'ximgproc') else m
    cv2.imwrite(f'm/{f}.png',(np.clip(m,0,1)*255).astype('u1'));print(f,round(time.time()-t),flush=True)
