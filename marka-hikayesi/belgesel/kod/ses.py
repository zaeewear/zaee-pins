import subprocess,numpy as np,json,sys,os,soundfile as sf,re
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
S='/tmp/claude-0/s/221426258431/scratchpad/';os.chdir(S+'b1');sys.path.insert(0,'.')
R=48000;B=60/76;T=216*B;N=int(T*R);rng=np.random.default_rng(3)
def oku(f,ss=0,d=None,ch=1):
  a=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(d)] if d else [])+['-i',f,'-ac',str(ch),'-ar',str(R),'-f','f32le','-'];x=np.frombuffer(subprocess.run(a,capture_output=True).stdout,np.float32).astype(np.float64);return x.reshape(-1,ch) if ch>1 else x
bt=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=R,output='sos'),x,axis=0)
hp=lambda x,a:sosfilt(butter(2,a,'high',fs=R,output='sos'),x,axis=0)
rms=lambda x:np.sqrt((x**2).mean())+1e-9
# ---- muzik: olcu olcu yeniden kurgu ----
m=oku('mz/Broke_For_Free_At_The_Count.mp3',0,None,2);P=.178;BR=4*B
mz=np.zeros((N+R,2));xf=int(.012*R)
for fb,sb,n in[(0,0,4),(4,4,8),(12,16,8),(20,24,8),(28,36,8),(36,44,4),(40,48,4),(44,56,6),(50,72,4)]:
  a=int((P+sb*BR)*R)-xf;L=int(n*BR*R)+2*xf;x=m[max(0,a):a+L].copy()
  if a<0:x=np.concatenate([np.zeros((-a,2)),x])
  w=np.ones(len(x));w[:xf]=np.linspace(0,1,xf);w[-xf:]=np.linspace(1,0,xf);i=int(fb*BR*R)-xf
  if i<0:x=x[-i:];w=w[-i:];i=0
  if fb==0:w[:xf]=1
  mz[i:i+len(x)]+=(x*w[:,None])[:len(mz)-i]
mz=mz[:N];t=np.arange(N)/R;be=t/B
env=lambda *p:np.interp(be,[a for a,_ in p],[b for _,b in p])
mz*=env((0,.7),(15.15,.85),(15.27,0),(15.97,0),(16,1),(118,.95),(143,1.02),(159,.95),(161,.72),(174.9,.8),(175.05,0),(175.97,0),(176,1.3),(200,1.15),(212,1),(216,0))[:,None]
mz/=rms(mz[int(40*B*R):int(48*B*R)])
# ---- seslendirme ----
Z=json.load(open('sec.json'));vo=np.zeros(N);yer={}
for ad,(f,a,b,beat) in Z.items():
  x=oku(f,a,b-a);x=x*(.1/rms(x[abs(x)>.012]));n=int(.012*R);x[:n]*=np.linspace(0,1,n);n=int(.05*R);x[-n:]*=np.linspace(1,0,n)
  i=int(beat*B*R);vo[i:i+len(x)]+=x[:N-i];yer[ad]=(round(beat*B,2),round(beat*B+len(x)/R,2))
json.dump(yer,open('yer.json','w'));print(yer)
# ---- efektler ----
E=np.zeros((N,2))
def ekle(b,x,g,pan=0.,son=.03,bas=.004):
  x=x/(abs(x).max()+1e-9)*g;n=min(len(x),int(son*R));x[-n:]*=np.linspace(1,0,n);n=min(len(x),int(bas*R));x[:n]*=np.linspace(0,1,n);i=int(b*B*R);x=x[:max(0,N-i)];E[i:i+len(x),0]+=x*(1-max(0,pan));E[i:i+len(x),1]+=x*(1+min(0,pan))
def dongu(x,L,f=.25):
  n=int(f*R);o=x.copy()
  while len(o)<L:o=np.concatenate([o[:-n],o[-n:]*np.linspace(1,0,n)+x[:n]*np.linspace(0,1,n),x[n:]])
  return o[:L]
def ort(x,g,*p,pan=0):
  L=N;y=dongu(x/rms(x),L)*g*env(*p);z=np.roll(y,int(.013*R));E[:,0]+=y*(1-max(0,pan));E[:,1]+=z*(1+min(0,pan))
F=lambda n,a=0,d=None:oku(f'sfx/{n}.wav',a,d)
sehir=hp(F(394913,1,17),90);ort(sehir,.030,(0,0),(2,1),(12,.8),(15,.3),(15.3,0),(159.5,0),(161,1.1),(171,.9),(172,.3),(172.3,0),(216,0))
mak=hp(F('own_9359'),60);ort(mak,.060,(0,0),(13.45,0),(13.5,.8),(14.45,.8),(14.5,0),(53.5,0),(55.9,.35),(56,1),(63,.9),(64,.25),(70,.2),(78,.0),(216,0))
sok=hp(F('own_9434',0.3,4),90);ort(sok,.034,(0,0),(87.5,0),(88,1),(91,.8),(92.5,0),(172.95,0),(173,1),(174,0),(216,0))
ic=hp(F(260122,1,18),120);ort(ic,.020,(0,0),(91,0),(92.5,1),(110,1),(113,0),(139.5,0),(140.5,1.1),(143.5,.4),(144,0),(216,0))
kal=hp(F(421168,1,8),120);ort(kal,.026,(0,0),(31.6,0),(31.9,.9),(33.6,.5),(34,0),(117.7,0),(118,1),(122,.6),(122.6,0),(216,0))
def bum(f0=78,f1=32,d=2.2):
  q=np.arange(int(d*R))/R;f=f1+(f0-f1)*np.exp(-q*10);return np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-q*3.2/d*1.4)
def nef(d,a,b,u=3,ters=False):
  q=np.linspace(0,1,int(d*R));x=bt(rng.normal(0,1,len(q)),a,b);return x*(q**u if not ters else (1-q)**u)
for b,g in((16,.42),(56,.26),(88,.26),(112,.2),(176,.42),(200,.40)):ekle(b,bum(),g,0,.3)
for b,d in((14.2,1.35),(174.1,1.45)):ekle(b,nef(d,250,7000,3),.10)          # sessizlige yukselis
sw=[402238,402204,402203,402262,402209]
for k,(b,g) in enumerate([(19.05,.16),(23.95,.06),(27.95,.06),(39.95,.06),(51.95,.05),(69.95,.05),(74.45,.05),(85.3,.15),(92.45,.05),(96.45,.05),(104.95,.05),(125.95,.06),(135.95,.05),(151.95,.05),(157,.12),(164.9,.04)]):ekle(b,F(sw[0] if g>.1 else sw[1+k%4]),g,.25*(-1)**k)
for b,n,g in((12.5,398412,.16),(14.5,403069,.13),(174,398412,.14),(44.2,425245,.0)):
  if g:ekle(b,F(n,0,.45),g)
ekle(47.55,sosfilt(butter(2,500,'low',fs=R,output='sos'),F(389548,0,.8)),.10)                     # el objektife
ekle(60,hp(F('own_9307',0,.72),150),.085,.1);ekle(69.6,hp(F('own_9307',0,.72),150),.10,-.15)
ekle(76,F(397609),.07,.2)
for b in(64,66,68):ekle(b,bum(62,30,1.1),.24)
ekle(80.05,F(414820,1.2,3.6),.20,0,.5,.05);ekle(198,F(414820,1.2,1.5),.13,0,.3,.05);ekle(83.2,bum(90,40,.7),.16)
ekle(132.1,F(388477,2.05,.9),.09,.15);ekle(109.9,F(388479,1.1,.5),.045,-.2)
for b in(144.6,145.35,146.2,146.9):ekle(b,bt(rng.normal(0,1,int(.03*R)),900,4200)*np.exp(-np.arange(int(.03*R))/R*160),.05)
ekle(152.1,F(428569,1.25,.7),.09,-.1);ekle(153.4,F(431211,1.6,1.6),.07,.15,.3)
for k in range(24):ekle(176+k,bum(70,36,.35),.06)
sf.write('vo.wav',vo,R);sf.write('mz.wav',mz*.05,R);sf.write('fx.wav',np.clip(E,-1,1),R)
KZ=float(sys.argv[1]) if len(sys.argv)>1 else 0
fc=("[0:a]highpass=f=75,equalizer=f=180:t=q:w=1:g=2,equalizer=f=320:t=q:w=1.2:g=-1.5,equalizer=f=4200:t=q:w=1:g=2,acompressor=threshold=-22dB:ratio=3:attack=6:release=130:makeup=2,aecho=0.9:0.5:31|59:0.08|0.05,pan=stereo|c0=c0|c1=c0,volume=1.5dB,asplit=4[v][k][k2][v2];"
"[1:a]volume=3.2dB,equalizer=f=2200:t=q:w=1.4:g=-2[m];[m][k]sidechaincompress=threshold=0.02:ratio=4.5:attack=40:release=520,asplit[mk][mk2];"
f"[2:a][k2]sidechaincompress=threshold=0.02:ratio=3.5:attack=30:release=350[fx];[v][mk][fx]amix=inputs=3:normalize=0:duration=longest,volume={KZ}dB,alimiter=limit=0.84:attack=4:release=70:level=0[o];[v2]anull[v3];[mk2]anull[mk3]")
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.wav','-i','mz.wav','-i','fx.wav','-filter_complex',fc,'-map','[o]','-t',str(T),'karisik.wav','-map','[v3]','-t',str(T),'k_vo.wav','-map','[mk3]','-t',str(T),'k_mz.wav'],check=True)
print(subprocess.run("ffmpeg -hide_banner -i karisik.wav -af ebur128=peak=true -f null - 2>&1 | grep -E ' I:|Peak:|LRA:' | tail -3; for a in '12.7 24' '45 12' '66 10' '93 8' '127 9' '139 18' '158 10'; do set -- $a; ffmpeg -hide_banner -ss $1 -t $2 -i karisik.wav -af volumedetect -f null - 2>&1 | grep mean_; done",shell=True,capture_output=True,text=True,executable='/bin/bash').stdout)
