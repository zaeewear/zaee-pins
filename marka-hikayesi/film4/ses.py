import subprocess,numpy as np,librosa,soundfile as sf
from scipy.signal import butter,sosfilt
from plan import *
R=48000;T=C[-1][0];N=int(T*R);rng=np.random.default_rng(3);tt=np.arange(N)/R
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def zarf(*p): return np.interp(tt,[a for a,_ in p],[b for _,b in p])
# seslendirme
vo=np.zeros(N)
for s,a,b,t,_ in V:
  x,_r=librosa.load(f'{S}ses4/{"a_0" if s=="a" else s}.wav',sr=24000);x=x[int(a*24000):int(b*24000)]
  q=np.where(abs(x)>.012)[0];x=x[:q[-1]+2400];x=x*(.085/np.sqrt((x[abs(x)>.01]**2).mean()))
  n=240;x[:n]*=np.linspace(0,1,n);x[-n*3:]*=np.linspace(1,0,n*3);x=librosa.resample(x,orig_sr=24000,target_sr=R);i=int(t*R);vo[i:i+len(x)]+=x;print(s,t,round(t+len(x)/R,2))
sf.write('vo.wav',vo,R)
# efektler (stereo)
E=np.zeros((N,2))
def ekle(t,x,g,pan=0):
  i=int(t*R);x=x[:N-i];E[i:i+len(x),0]+=x*g*(1-max(0,pan));E[i:i+len(x),1]+=x*g*(1+min(0,pan))
w=np.stack([bp(rng.normal(0,1,N),120,700) for _ in 'ab'],1);lf=.6+.4*np.sin(tt*.9)*np.sin(tt*.37+1)
E+=w/w.std()*(lf*zarf((0,0),(.8,.03),(7,.02),(7.6,.004),(15,.004),(18.6,.008),(29,.006),(29.6,.04),(40,.04),(41.8,.006),(42.5,.014),(54,.01),(55,.045),(59,.04),(60,.01),(T,0)))[:,None]
def vur(f0,f1,d,g=1):
  t=np.arange(int(d*R))/R;f=f1+(f0-f1)*np.exp(-t*9);return np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-t*4/d)*g
def tok(d,a,b): t=np.arange(int(d*R))/R;x=bp(rng.normal(0,1,len(t)),a,b);return x/x.std()*np.exp(-t*7/d)
# kepenk: takirti + kapanis
t=1.7
while t<6.7: ekle(t,tok(.06,500,3500),.010+.006*rng.random(),.2*rng.normal());t+=.075+.03*rng.random()
ekle(7.0,tok(.9,60,1200),.10);ekle(7.0,vur(95,34,1.9),.30)
# nakis makinesi 13 vurus/sn
for t in np.arange(7.75,15.5,1/13): ekle(t,tok(.035,900,5000),.016+.004*rng.random(),.15);ekle(t+.035,tok(.045,120,500),.020,-.15)
# at: bir iki uc
for a,b,g in((34.0,37.0,.05),(37.0,40.3,.045)):
  for t in np.arange(a,b,.62):
    for k,o in enumerate((0,.13,.27)): ekle(t+o,tok(.10,70,420),g*(1 if k<2 else .8),-.2)
# yuruyus
for t in np.arange(29.8,32.5,.68): ekle(t,tok(.16,60,300),.06)
# araba gecisi, sonra cam kapanir gibi bogulur
t=np.arange(int(4.6*R))/R;x=bp(rng.normal(0,1,len(t)),90,1400);x=x/x.std()*np.exp(-((t-2.0)/.95)**2);ekle(37.0,x,.035,-.1)
x=bp(rng.normal(0,1,len(t)),35,130);ekle(37.0,x/x.std()*np.interp(t,[0,1.5,3.4,4.6],[0,1,.8,0]),.045)
# gecis vuruslari ve yukselis
for a,g in((18.6,.22),(29.0,.26),(54.2,.34),(59.3,.30)): ekle(a,vur(80,30,2.4),g)
t=np.arange(int(2.6*R))/R
for p in(-.5,.5): x=bp(rng.normal(0,1,len(t)),300,6000);ekle(51.6,x/x.std()*(t/2.6)**3,.055,p)
sf.write('efekt.wav',np.clip(E,-1,1),R)
import sys;KZ=sys.argv[1] if len(sys.argv)>1 else "0"
fc=(f"[0:a]highpass=f=70,equalizer=f=160:t=q:w=1:g=2.5,equalizer=f=3800:t=q:w=1:g=1.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=140:makeup=2,loudnorm=I=-17:TP=-2:LRA=9,aresample={R},aecho=0.9:0.5:38|71:0.10|0.06,aformat=channel_layouts=stereo,asplit[v][k];"
f"[1:a]atrim=0.6:{T+.6},asetpts=N/SR/TB,aresample={R},aformat=channel_layouts=stereo,dynaudnorm=f=900:g=31:m=5,volume=-11dB,volume='1+0.5*between(t,54.2,59.3)+0.25*between(t,29,37)':eval=frame,afade=t=in:d=3,afade=t=out:st={T-3.2}:d=3.2[m];"
"[m][k]sidechaincompress=threshold=0.03:ratio=4:attack=60:release=600[mk];[2:a]aformat=channel_layouts=stereo[e];"
f"[v][mk][e]amix=inputs=3:normalize=0:duration=longest,volume={KZ}dB,alimiter=limit=0.82:attack=5:release=80:level=0[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.wav','-i',S+'aday/151412.mp3','-i','efekt.wav','-filter_complex',fc,'-map','[o]','-t',str(T),'karisik.wav'],check=True)
