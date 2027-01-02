import json,subprocess,numpy as np
Y=json.load(open('b1/yer.json'))
def k(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-af','highpass=f=200,lowpass=f=6000','-f','f32le','-'],capture_output=True).stdout,np.float32)
v,m,e=k('b1/k_vo.wav'),k('b1/k_mz.wav'),k('b1/fx.wav');db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for n,(a,b) in Y.items():
  i,j=int(a*16000),int(b*16000);print(n,'ses %.1f muzik %.1f efekt %.1f | fark %.1f  onceki muzik %.1f'%(db(v[i:j]),db(m[i:j]),db(e[i:j]),db(v[i:j])-db(m[i:j]+e[i:j]),db(m[max(0,i-24000):i-1600])))
