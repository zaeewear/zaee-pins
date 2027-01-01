import numpy as np,json,soundfile as sf
from scipy.signal import stft
y,sr=sf.read('m2.wav');h=256;f,t,Z=stft(y,sr,nperseg=1024,noverlap=1024-h)
S=np.log1p(50*abs(Z));o=np.maximum(np.diff(S,axis=1),0).sum(0);o=np.maximum(o-np.convolve(o,np.ones(60)/60,'same'),0);tt=t[1:]
best=[]
for bpm in np.arange(105,130,.05):
  e=(o*np.exp(-2j*np.pi*tt*bpm/60)).sum();best.append((abs(e),bpm,(-np.angle(e)/(2*np.pi)*60/bpm)%(60/bpm)))
best.sort(reverse=True);print([(round(a/o.sum(),3),round(b,2),round(c,3)) for a,b,c in best[:4]])
_,b,ph=best[0];json.dump([ph+i*60/b for i in range(140)],open('bt.json','w'))
