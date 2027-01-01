import json,subprocess,numpy as np,librosa,soundfile as sf
R=24000;TP=1.0;I='ig/'
# foto: (dosya,cx,cy,zoom,hareket,gamma)
f=lambda n,cx=.5,cy=.5,z=1,h='+',g=1,fx='':((n if '/' in n else I+n)+('' if n.endswith('.jpg') else '.jpg'),cx,cy,z,h,g,fx)
v=lambda n,cx=.5,cy=.5,z=1,h='+',g=1,fx='':(n,cx,cy,z,h,g,fx)
exec(open('satir3.py').read())   # L: [(ses,t0,t1,altyazi,bosluk,[fotolar])]
t=.9;parts=[];subs=[];anc=[]
for s,a,b,y,g,fo in L:
  x,_=librosa.load(f'ses{s}.wav',sr=R);x=x[int(a*R):int(b*R)].copy();n=int(.012*R);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
  q=np.where(np.abs(x)>.012)[0];x=x[:min(len(x),q[-1]+int(.1*R))]
  x=x*(.085/np.sqrt((x[np.abs(x)>.01]**2).mean()))
  d=len(x)/R;parts.append((t,x));subs.append([round(t,2),round(t+d+min(g,.2),2),y]);anc.append((t-.06,t+d+g-.06,fo));t+=d+g
end0=t
bt=np.array(json.load(open('bt.json')))
off=bt[1];bt=bt-off;P=np.median(np.diff(bt))
snap=lambda q:float(bt[np.argmin(abs(bt-q))])
c=[];ph=[]
for a,b,fo in anc:
  for i,x in enumerate(fo): c.append(a+(b-a)*i/len(fo));ph.append(x)
c=[0]+[snap(v) for v in c[1:]]+[snap(end0)]
for i in range(1,len(c)):
  if c[i]-c[i-1]<P*1.5: c[i]=float(bt[min(np.searchsorted(bt,c[i-1]+P*1.7),len(bt)-1)])
end=c[-1];total=end+2.6
plan=[(c[i],c[i+1],ph[i]) for i in range(len(ph))]
print('foto',len(ph),'toplam',round(total,1),'sureler',[round(b-a,2) for a,b,_ in plan])
json.dump(dict(total=total,end=end,plan=plan,subs=subs),open('zaman3.json','w'),ensure_ascii=False)
vv=np.zeros(int(total*R)+R)
for a,x in parts: i=int(a*R);vv[i:i+len(x)]+=x
sf.write('vo3.wav',vv[:int(total*R)],R)
fc=(f"[0:a]highpass=f=75,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1:g=1.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aresample=48000,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo[v];"
f"[1:a]atrim={off}:{off+total},asetpts=N/SR/TB,aresample=48000,loudnorm=I=-33:TP=-8,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.4,afade=t=out:st={total-2}:d=2[m];"
"[v][m]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i','vo3.wav','-i','muz/142433.mp3','-filter_complex',fc,'-map','[o]','-t',str(total),'mix3.wav'],check=True)
