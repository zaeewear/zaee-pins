import json,subprocess,numpy as np,librosa,soundfile as sf
R=24000;TP=.95
# satir: [(dosya,t0,t1,altyazi,bosluk)], sahne kesimleri: parca indeksleri ya da (parca, oran)
L=[
([('0_1',0,.8,'2022',.35),('0_1',.95,1.85,'Ankara',1.0)],[1]),
([('1_5',0,1.0,'We were born in this city.',.45),('1_5',1.0,2.5,'We never took trends as they came.',.3),('1_5',2.5,4.1,'We ran them through our own filter.',.8)],[1,2]),
([('2_1',0,1.33,'Every piece starts with the pattern,',.12),('2_1',1.33,2.38,'then the fabric.',.45),('2_1',2.4,4.0,'Sewn in workshops across Türkiye.',1.0)],[1,2,(2,.55)]),
([('3_1',0,2.12,"If the cut, the fabric, or the fit isn't right,",.1),('3_1',2.15,3.4,"it doesn't make the collection.",.8)],[(0,.5),1]),
([('4_1',0,1.62,"One collection a year isn't for us.",.35),('4_1',1.7,4.1,'We refresh two or three times every season.',.8)],[1,(1,.5)]),
([('5_1',0,1.18,'Three stores in Ankara.',.3),('5_1',1.2,1.85,'Ulus',.45),('5_1',1.88,2.45,'Kızılay',.45),('5_1',2.5,3.4,'Güneşevler',.8)],[2,3]),
([('6_1',0,2.0,'Online orders ship from Güneşevler too.',.35),('6_1',2.05,4.35,'Most are on their way within 24 hours.',.8)],[1]),
([('7_1',0,1.38,'We started in Ankara.',.5),('7_1',1.42,2.75,'The story goes on.',.9)],[1]),
]
t=1.1;parts=[];subs=[];cuts=[];prev=0
for segs,cs in L:
  st=[]
  for f,a,b,s,g in segs:
    x,_=librosa.load(f'sesen/{f}.wav',sr=R);x=x[int(a*R):int(b*R)].copy()
    n=int(.012*R);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    sf.write('te.wav',x,R);subprocess.run(['ffmpeg','-v','error','-y','-i','te.wav','-af',f'atempo={TP}','te2.wav']);y,_=sf.read('te2.wav')
    d=len(y)/R;parts.append((t,y));st.append((t,d+g));subs.append([round(t,2),round(t+d+min(g,.25),2),s]);t+=d+g
  c=[prev]
  for k in cs:
    i,o=k if isinstance(k,tuple) else (k,0)
    c.append(round(st[i][0]+st[i][1]*o-(.08 if o==0 else 0),3))
  prev=round(t-.12,3);c.append(prev);cuts.append(c)
total=prev+3.2
v=np.zeros(int(total*R)+R)
for a,y in parts: i=int(a*R);v[i:i+len(y)]+=y
sf.write('vo_en.wav',v[:int(total*R)],R)
json.dump(dict(total=total,subs=subs,cuts=cuts),open('zaman_en.json','w'),ensure_ascii=False);print(total,cuts)
fc=(f"[0:a]highpass=f=75,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1:g=1.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aresample=48000,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo,asplit[v][k];"
f"[1:a]atrim=0:{total},asetpts=N/SR/TB,aresample=48000,loudnorm=I=-22:TP=-3,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.6,afade=t=out:st={total-2.2}:d=2.2[m];"
"[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=450[d];[v][d]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i','vo_en.wav','-i','muz/145630.mp3','-filter_complex',fc,'-map','[o]','-t',str(total),'mix_en.wav'],check=True)
