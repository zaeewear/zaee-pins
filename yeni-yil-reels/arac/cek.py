# ad, kaynak, başlangıç, süre(sn), ayna   -> b/<ad>.npz değil: b/<ad>_rgb.mkv ve b/<ad>_a.mkv (1080x1920, 30 fps)
import subprocess,sys,os,numpy as np,onnxruntime as o,cv2
os.makedirs('b',exist_ok=True)
L=dict(a1=('08',7.9,1.12,0),a2=('16',20.,1.0,0),a3=('10',12.6,1.0,0),a4=('02',1.55,1.0,0),a5=('01',10.35,.82,0),a6=('15',1.3,.52,1),a7=('14',2.5,.7,1),a8=('04',2.35,.75,0),a9=('03',.5,.6,0),b1=('12',8.2,.68,0),b2=('11',7.25,1.15,0),b3=('09',1.75,1.0,0),b4=('05',27.5,1.0,0),b5=('06',8.35,1.0,0),b6=('13',8.5,.8,0),b7=('01',1.1,1.05,0),b8=('08',5.75,2.16,0))
H={'03','06','10'}
so=o.SessionOptions(); so.intra_op_num_threads=1; s=o.InferenceSession('m/rvm.onnx',so)
for ad in sys.argv[1:]:
    k,t,d,ay=L[ad]; on=min(t,.33); vf=('zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=.5:desat=0,zscale=t=bt709:m=bt709:r=tv,' if k in H else '')+'fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920'+(',hflip' if ay else '')
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(t-on),'-t',str(on+d+.1),'-i',f'../kar/{k}.v','-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True); V=np.frombuffer(p.stdout,np.uint8).reshape(-1,1920,1080,3)
    r=[np.zeros((1,1,1,1),np.float32)]*4; n0=round(on*30)
    wr=lambda n,pf:subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt {pf} -s 1080x1920 -r 30 -i - -c:v ffv1 b/{ad}_{n}.mkv'.split(),stdin=subprocess.PIPE)
    a,b=wr('rgb','rgb24'),wr('a','gray'); seq=[V[0]]*3+list(V)
    for i,f in enumerate(seq):
        x=f.astype(np.float32).transpose(2,0,1)[None]/255; fg,al,*r=s.run(None,dict(src=x,r1i=r[0],r2i=r[1],r3i=r[2],r4i=r[3],downsample_ratio=np.array([.3],np.float32)))
        if i>=3+n0: a.stdin.write(f.tobytes()); b.stdin.write((al[0,0].clip(0,1)*255).astype(np.uint8).tobytes())
    for q in(a,b): q.stdin.close(); q.wait()
    al=al[0,0]; kk=(f*al[...,None]+np.array([180,20,60])*(1-al[...,None])).astype(np.uint8); cv2.imwrite(f'b/{ad}.jpg',cv2.resize(np.hstack([f,kk])[...,::-1],(450,400))); print(ad,len(V)-n0,p.stderr.decode()[-150:],flush=True)
